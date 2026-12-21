# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F-20\_certificate\_template.docx

[Open the file](inputs/F-20_certificate_template.docx) · Word document, 37 KB

#### Certificate of Conformance

Walworth Film Services LLC, 1840 Scranton Road, Cleveland, OH 44113 Form F-20 rev B

| **Certificate no.** |     | **Date**             |     |
|---------------------|-----|----------------------|-----|
| **Customer**        |     | **Customer PO**      |     |
| **Our lot**         |     | **Run no.**          |     |
| **Quantity**        |     | **Wafer numbers**    |     |
| **Film / recipe**   |     | **Target thickness** |     |

| **Property**                                   | **Requirement** | **Result** | **Basis (gauge reading or R)** | **Meets** |
|------------------------------------------------|-----------------|------------|--------------------------------|-----------|
| Wafer mean thickness, lot average (Å)          |                 |            |                                |           |
| Lowest wafer (Å)                               |                 |            |                                |           |
| Highest wafer (Å)                              |                 |            |                                |           |
| Within-wafer non-uniformity, worst monitor (%) |                 |            |                                |           |
| Index at 632.8 nm                              |                 |            |                                |           |
| Stress (MPa)                                   |                 |            |                                |           |
| Particle adders, 0.3 µm and up                 |                 |            |                                |           |

Remarks:

The wafers listed were processed and inspected to our procedure QP-07 and meet the requirements above except as stated under Remarks.

Signed \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Cynthia Weber, Owner

## QP-07\_Tube3\_records\_revC.docx

[Open the file](inputs/QP-07_Tube3_records_revC.docx) · Word document, 38 KB

#### QP-07 Tube 3 records and inspection

Rev C, 01/12/2026. Approved: C. Weber. Applies to every Tube 3 run, product or not.

##### 1. What gets recorded

Each run has a run card (F-12), a line in the run log, gauge readings for three monitors, and an index reading. LSN-835 runs also get a stress reading. Lots are tracked by W number from receipt to shipment, and every wafer received has to be accounted for: shipped, held, scrapped or returned.

##### 2. Boat and monitors

Product sits in slots 6 to 27 and 29 to 50. Slots 1 to 4 and 52 to 54 are permanent baffles. Monitors go in slot 5 (L, door end), slot 28 (C) and slot 51 (S, pump end).

Product wafers are not measured directly. A wafer’s mean thickness is taken by straight line between the two nearest monitors, by slot. A lot may be split: wafers that meet the requirement can go without the ones that do not.

##### 3. Thickness gauge

The reflectometer reads nine sites per monitor, 42 mm out. It fits thickness to the fringe pattern with the film’s index held at the value in the film file. The file is picked by the operator.

| **Film file** | **Index held at (632.8 nm)** | **Use for**                              |
|---------------|------------------------------|------------------------------------------|
| OXIDE_TH      | 1.46                         | Daily check wafer, thermal oxide         |
| NITRIDE_STD   | 2.00                         | STO-800                                  |
| NITRIDE_LSN   | 2.19                         | LSN-835                                  |
| NITRIDE_OX    | 2.00 on 1.46                 | Nitride on 500 Å oxide, Tube 2 jobs only |

Fits below 0.950 goodness are repeated and the repeat is used. The daily check must be within 1.0 % on both steps before any product reading.

##### 4. Non-uniformity and rate

Within-wafer non-uniformity is (max - min) / (2 x mean) from the nine sites. Run thickness is the average of the L, C and S means. Rate is run thickness over deposition time. The next run of the same recipe is timed from the last good rate.

##### 5. Index and stress

Index is read on the C monitor at 632.8 nm. The same wafer carries stress on LSN-835: bow before and after, one 80 mm scan on the same line. The bow program uses the wafer and film thickness keyed in.

##### 6. Cumulative film

Cumulative film is everything that has gone down in the tube since the last clean: product, coat and check runs, and the part of an aborted run that ran. Clean is due at 20.0 µm. No product run starts if it would finish above 20.0 µm. After a clean the tube gets a 5,000 Å LSN coat and a check run before product. A clean takes two days from cool-down to released.

##### 7. Corrections

Nothing on a card, log or gauge export is overwritten or deleted. A corrected value goes beside the original with the reason, initials and date. A value that was worked out afterward from the raw readings, not read off the gauge, is marked R (recalculated). Readings that were never taken are entered “not taken”.

##### 8. Certificates

One certificate per lot or part lot, on F-20, next number from the certificate register. The wafer numbers covered are listed. R values are allowed if they are marked and C. Weber agrees before signing. A replaced certificate keeps its number with a letter (C-26-101A) and says what changed.

Monitors are kept 90 days.

## T3\_report\_2026-03.docx

[Open the file](inputs/T3_report_2026-03.docx) · Word document, 86 KB

#### Tube 3 report, March 2026

To: Cynthia Weber From: Lucas Santos April 1, 2026

20 runs, 051 to 070. 19 product, 1 coat. All product lots shipped. Tube was cleaned March 10 to 12 after run 055. Cumulative film since the clean is 8.75 µm at close of March.

Stress all under 250 MPa. Index normal all month.

| **Run** | **Date** | **Recipe** | **Cust** | **Target Å** | **Min** | **Thickness Å** | **% off** | **Å/min** | **Index** | **Stress** | **Cum µm** |
|---------|----------|------------|----------|--------------|---------|-----------------|-----------|-----------|-----------|------------|------------|
| 051     | 3/3      | LSN-835    | LMC      | 5000         | 111.1   | 5029            | +0.6      | 45.3      | 2.188     | 187        | 15.62      |
| 052     | 3/4      | LSN-835    | KEW      | 10000        | 222.2   | 9949            | -0.5      | 44.8      | 2.193     | 188        | 16.62      |
| 053     | 3/5      | STO-800    | MPH      | 1500         | 55.6    | 1506            | +0.4      | 27.1      | 2.003     | \-         | 16.77      |
| 054     | 3/6      | LSN-835    | AMO      | 2000         | 44.4    | 1974            | -1.3      | 44.5      | 2.190     | 191        | 16.97      |
| 055     | 3/9      | LSN-835    | LMC      | 5000         | 111.1   | 5044            | +0.9      | 45.4      | 2.189     | 190        | 17.47      |
| 056     | 3/13     | LSN-835    | coat     | 5000         | 111.1   | 4990            | -0.2      | 44.9      | 2.193     | \-         | 0.50       |
| 057     | 3/13     | LSN-835    | AMO      | 2000         | 44.4    | 2020            | +1.0      | 45.5      | 2.191     | 190        | 0.70       |
| 058     | 3/16     | LSN-835    | KEW      | 10000        | 222.2   | 10039           | +0.4      | 45.2      | 2.193     | 187        | 1.70       |
| 059     | 3/17     | STO-800    | WRC      | 1000         | 37.0    | 990             | -1.0      | 26.8      | 2.001     | \-         | 1.80       |
| 060     | 3/17     | LSN-835    | LMC      | 5000         | 111.1   | 4935            | -1.3      | 44.4      | 2.189     | 196        | 2.30       |
| 061     | 3/18     | LSN-835    | KEW      | 10000        | 222.2   | 10019           | +0.2      | 45.1      | 2.190     | 192        | 3.30       |
| 062     | 3/19     | STO-800    | MPH      | 1500         | 55.6    | 1519            | +1.3      | 27.3      | 2.007     | \-         | 3.45       |
| 063     | 3/20     | LSN-835    | LMC      | 5000         | 111.1   | 4985            | -0.3      | 44.9      | 2.189     | 197        | 3.95       |
| 064     | 3/23     | LSN-835    | KEW      | 10000        | 222.2   | 10079           | +0.8      | 45.4      | 2.189     | 188        | 4.96       |
| 065     | 3/24     | LSN-835    | LMC      | 5000         | 111.1   | 4950            | -1.0      | 44.6      | 2.188     | 183        | 5.45       |
| 066     | 3/25     | LSN-835    | FIT      | 3000         | 66.7    | 3017            | +0.6      | 45.2      | 2.189     | 193        | 5.75       |
| 067     | 3/26     | LSN-835    | KEW      | 10000        | 222.2   | 9939            | -0.6      | 44.7      | 2.190     | 191        | 6.75       |
| 068     | 3/27     | LSN-835    | LMC      | 5000         | 111.1   | 5069            | +1.4      | 45.6      | 2.190     | 190        | 7.26       |
| 069     | 3/30     | LSN-835    | KEW      | 10000        | 222.2   | 10009           | +0.1      | 45.0      | 2.189     | 192        | 8.26       |
| 070     | 3/31     | LSN-835    | LMC      | 5000         | 111.1   | 4960            | -0.8      | 44.6      | 2.188     | 190        | 8.75       |

##### Control chart

(picture)

Centre line is the average. Limits are from the average nine-site range on the monitors (average 2.04 % x A2 of 0.337 for n = 9) = ±0.69 %. 10 of 20 points are outside. All lots were in customer tolerance. Not sure what to do about the outside points, will keep an eye on it.

## T3\_run\_cards\_2026-04.pdf

[Open the file](inputs/T3_run_cards_2026-04.pdf) · PDF, 118 KB

```
--- page 1 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-071
Date
04/01/2026
Operator
LS
Recipe
LSN-835
Target
5000 Å
Dep time set
111.1 min
Ran
111.1 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1181
LMC
LM-20877
25
25
1-25
14-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-01
LS
C (centre)
28
21-02
LS
S (pump)
51
21-03
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/01 05:40
LS
C monitor pre-bow
04/01 05:49
LS
Monitor pre-count (L)
04/01 06:00
LS
Boat in
04/01 06:20
LS
Deposition start
04/01 07:42
LS
Deposition end
04/01 09:33
LS
Boat out
04/01 10:33
LS
Monitor post-count (L)
04/01 10:41
LS
Thickness L, C, S (reflectometer)
04/01 10:46
LS
Index, C monitor (ellipsometer)
04/01 11:15
LS
C monitor backside nitride strip (CF4 etcher)
04/01 11:37
LS
C monitor post-bow
04/01 12:14
LS
Product visual, back in box
04/01 12:08
LS
Remarks
Boat 2. No issues.
Monitors to retain box after last reading, 90 days.
Card 1 of 29

--- page 2 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-072
Date
04/01/2026
Operator
LS
Recipe
STO-800
Target
1500 Å
Dep time set
55.6 min
Ran
55.6 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1182
MPH
4500-3318
40
40
1-40
8-27, 29-48
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-04
LS
C (centre)
28
21-05
LS
S (pump)
51
21-06
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/01 13:13
LS
Monitor pre-count (L)
04/01 13:22
LS
Boat in
04/01 13:40
LS
Deposition start
04/01 15:16
LS
Deposition end
04/01 16:11
LS
Boat out
04/01 17:11
LS
Monitor post-count (L)
04/01 17:19
LS
Thickness L, C, S (reflectometer)
04/01 17:30
LS
Index, C monitor (ellipsometer)
04/01 17:55
LS
Product visual, back in box
04/01 18:46
LS
Remarks
Monitors to retain box after last reading, 90 days.
Card 2 of 29

--- page 3 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-073
Date
04/02/2026
Operator
LS
Recipe
LSN-835
Target
2000 Å
Dep time set
44.4 min
Ran
44.4 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1183
AMO
AMO-1162
20
20
1-20
18-27, 29-38
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-07
LS
C (centre)
28
21-08
LS
S (pump)
51
21-09
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/02 05:55
LS
C monitor pre-bow
04/02 06:04
LS
Monitor pre-count (L)
04/02 06:14
LS
Boat in
04/02 06:30
LS
Deposition start
04/02 07:57
LS
Deposition end
04/02 08:41
LS
Boat out
04/02 09:49
LS
Monitor post-count (L)
04/02 09:57
LS
Thickness L, C, S (reflectometer)
04/02 10:05
LS
Index, C monitor (ellipsometer)
04/02 10:29
LS
C monitor backside nitride strip (CF4 etcher)
04/02 10:49
LS
C monitor post-bow
04/02 11:33
LS
Product visual, back in box
04/02 11:24
LS
Remarks
Monitors to retain box after last reading, 90 days.
Card 3 of 29

--- page 4 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-074
Date
04/02/2026
Operator
LS
Recipe
STO-800
Target
1000 Å
Dep time set
37.0 min
Ran
37.0 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1184
WRC
R26-041
25
25
1-25
14-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-10
LS
C (centre)
28
21-11
LS
S (pump)
51
21-12
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/02 12:21
LS
Monitor pre-count (L)
04/02 12:30
LS
Boat in
04/02 12:50
LS
Deposition start
04/02 14:21
LS
Deposition end
04/02 14:58
LS
Boat out
04/02 15:58
LS
Monitor post-count (L)
04/02 16:06
LS
Thickness L, C, S (reflectometer)
04/02 16:11
LS
Index, C monitor (ellipsometer)
04/02 16:36
LS
Product visual, back in box
04/02 17:33
LS
Remarks
Monitors to retain box after last reading, 90 days.
Card 4 of 29

--- page 5 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-075
Date
04/06/2026
Operator
LS
Recipe
LSN-835
Target
10000 Å
Dep time set
222.2 min
Ran
222.2 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1185
KEW
KE7719
22
22
1-22
17-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-13
LS
C (centre)
28
21-14
LS
S (pump)
51
21-15
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/06 05:16
LS
C monitor pre-bow
04/06 05:25
LS
Monitor pre-count (L)
04/06 05:54
LS
Boat in
04/06 06:15
LS
Deposition start
04/06 07:50
LS
Deposition end
04/06 11:32
LS
Boat out
04/06 12:34
LS
Monitor post-count (L)
04/06 12:42
LS
Thickness L, C, S (reflectometer)
04/06 12:50
LS
Index, C monitor (ellipsometer)
04/06 13:15
LS
C monitor backside nitride strip (CF4 etcher)
04/06 13:37
LS
C monitor post-bow
04/06 14:17
LS
Product visual, back in box
04/06 14:09
LS
Remarks
Monitors to retain box after last reading, 90 days.
Card 5 of 29

--- page 6 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-076
Date
04/07/2026
Operator
LS
Recipe
LSN-835
Target
5000 Å
Dep time set
111.1 min
Ran
37.0 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1186
LMC
LM-20877
25
25
1-25
14-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-16
LS
C (centre)
28
21-17
LS
S (pump)
51
21-18
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/07 05:54
LS
C monitor pre-bow
04/07 06:03
LS
Monitor pre-count (L)
04/07 06:25
LS
Boat in
04/07 06:40
LS
Deposition start
04/07 08:02
LS
Deposition end
04/07 08:39
LS
abort
Boat out
04/07 09:41
LS
Monitor post-count (L)
04/07 09:49
LS
Thickness L, C, S (reflectometer)
04/07 10:01
LS
Index, C monitor (ellipsometer)
04/07 10:26
LS
C monitor backside nitride strip (CF4 etcher)
04/07 10:40
LS
C monitor post-bow
04/07 11:10
LS
Product visual, back in box
04/07 11:16
LS
Remarks
ABORT at 37.0 min, power dip. N2 purge, boat out 45 min later.
Wafer 17 cracked on unload, scrapped. 24 left.
Wafers OK to look at. RR says controls clean.
Monitors to retain box after last reading, 90 days.
Card 6 of 29

--- page 7 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-077
Date
04/08/2026
Operator
LS
Recipe
LSN-835
Target
5000 Å
Dep time set
74.1 min
Ran
74.1 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1186
LMC
LM-20877
25
24
1-25
14-27, 29-30, 32-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-19
LS
C (centre)
28
21-20
LS
S (pump)
51
21-21
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/08 05:50
LS
C monitor pre-bow
04/08 05:59
LS
Monitor pre-count (L)
04/08 06:07
LS
Boat in
04/08 06:30
LS
Deposition start
04/08 07:54
LS
Deposition end
04/08 09:08
LS
Boat out
04/08 10:19
LS
Monitor post-count (L)
04/08 10:27
LS
Thickness L, C, S (reflectometer)
04/08 10:43
LS
Index, C monitor (ellipsometer)
04/08 11:07
LS
C monitor backside nitride strip (CF4 etcher)
04/08 11:27
LS
C monitor post-bow
04/08 11:56
LS
Product visual, back in box
04/08 11:54
LS
Remarks
Same wafers as 076, recleaned. Dummy in wafer 17 slot (slot 31).
New monitors so these read the second deposit only.
Monitors to retain box after last reading, 90 days.
Card 7 of 29

--- page 8 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-078
Date
04/09/2026
Operator
LS
Recipe
LSN-835
Target
3000 Å
Dep time set
66.7 min
Ran
66.7 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1187
FIT
FI-MF-0093
12
12
1-12
22-27, 29-34
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
21-22
LS
C (centre)
28
21-23
LS
S (pump)
51
21-24
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/09 05:49
LS
C monitor pre-bow
04/09 05:58
LS
Monitor pre-count (L)
04/09 06:14
LS
Boat in
04/09 06:30
LS
Deposition start
04/09 08:02
LS
Deposition end
04/09 09:08
LS
Boat out
04/09 10:12
LS
Monitor post-count (L)
04/09 10:20
LS
Thickness L, C, S (reflectometer)
04/09 10:31
LS
Index, C monitor (ellipsometer)
04/09 11:00
LS
C monitor backside nitride strip (CF4 etcher)
04/09 11:23
LS
C monitor post-bow
04/09 11:54
LS
Product visual, back in box
04/09 11:47
LS
Remarks
Monitors to retain box after last reading, 90 days.
Card 8 of 29

--- page 9 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-079
Date
04/10/2026
Operator
LS
Recipe
STO-800
Target
1500 Å
Dep time set
55.6 min
Ran
55.6 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1188
MPH
4500-3318
40
39
1-40
8-27, 29-40, 42-48
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-01
LS
C (centre)
28
22-02
LS
S (pump)
51
22-03
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/10 06:17
LS
Monitor pre-count (L)
04/10 06:26
LS
Boat in
04/10 06:45
LS
Deposition start
04/10 08:20
LS
Deposition end
04/10 09:15
LS
Boat out
04/10 10:17
LS
Monitor post-count (L)
04/10 10:25
LS
Thickness L, C, S (reflectometer)
04/10 10:41
LS
Index, C monitor (ellipsometer)
04/10 11:06
LS
Product visual, back in box
04/10 11:52
LS
Remarks
C monitor lost vacuum on gauge chuck half way, read again (-R).
Wafer 33 chipped when received, sent back to customer. Dummy in its slot.
Monitors to retain box after last reading, 90 days.
Card 9 of 29

--- page 10 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-080
Date
04/13/2026
Operator
KV
Recipe
STO-800
Target
1000 Å
Dep time set
37.0 min
Ran
37.0 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1189
WRC
R26-041
25
25
1-25
14-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-04
KV
C (centre)
28
22-05
KV
S (pump)
51
22-06
KV
Steps
Step
Done
By
Note
RCA clean, spin dry
04/13 07:02
KV
Monitor pre-count (L)
04/13 07:11
KV
Boat in
04/13 07:30
KV
Deposition start
04/13 09:04
KV
Deposition end
04/13 09:41
KV
Boat out
04/13 10:51
KV
Monitor post-count (L)
04/13 10:59
KV
Thickness L, C, S (reflectometer)
04/13 11:14
KV
Index, C monitor (ellipsometer)
04/13 11:40
KV
Product visual, back in box
04/13 12:26
KV
Remarks
KV first run on own, LS signed off loading.
Wafer 4 broke at rinser. 24 out.
Monitors to retain box after last reading, 90 days.
Card 10 of 29

--- page 11 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-081
Date
04/13/2026
Operator
KV
Recipe
LSN-835
Target
5000 Å
Dep time set
111.1 min
Ran
111.1 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1190
LMC
LM-20891
25
25
1-25
14-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-07
KV
C (centre)
28
22-08
KV
S (pump)
51
22-09
KV
Steps
Step
Done
By
Note
RCA clean, spin dry
04/13 13:22
KV
C monitor pre-bow
04/13 13:31
KV
Monitor pre-count (L)
04/13 13:46
KV
Boat in
04/13 14:10
KV
Deposition start
04/13 15:42
KV
Deposition end
04/13 17:33
KV
Boat out
04/13 18:44
KV
Monitor post-count (L)
04/13 18:52
KV
Thickness L, C, S (reflectometer)
04/13 18:57
KV
Index, C monitor (ellipsometer)
04/13 19:21
KV
C monitor backside nitride strip (CF4 etcher)
04/13 19:42
KV
C monitor post-bow
04/13 20:26
KV
Product visual, back in box
04/13 20:19
KV
Remarks
Reads way over. Held for Cynthia.
Monitors to retain box after last reading, 90 days.
Card 11 of 29

--- page 12 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-082
Date
04/14/2026
Operator
KV
Recipe
LSN-835
Target
5000 Å
Dep time set
101.4 min
Ran
101.4 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1191
LMC
LM-20891
25
25
1-25
14-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-10
KV
C (centre)
28
22-11
KV
S (pump)
51
22-12
KV
Steps
Step
Done
By
Note
RCA clean, spin dry
04/14 13:09
KV
C monitor pre-bow
04/14 13:18
KV
Monitor pre-count (L)
04/14 13:47
KV
Boat in
04/14 14:05
KV
Deposition start
04/14 15:33
KV
Deposition end
04/14 17:14
KV
Boat out
04/14 18:21
KV
Monitor post-count (L)
04/14 18:29
KV
Thickness L, C, S (reflectometer)
04/14 18:38
KV
Index, C monitor (ellipsometer)
04/14 19:04
KV
C monitor backside nitride strip (CF4 etcher)
04/14 19:16
KV
C monitor post-bow
04/14 19:55
KV
Product visual, back in box
04/14 19:56
KV
Remarks
Cut time, reads good now.
Monitors to retain box after last reading, 90 days.
Card 12 of 29

--- page 13 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-083
Date
04/15/2026
Operator
LS
Recipe
LSN-835
Target
10000 Å
Dep time set
220.7 min
Ran
220.7 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1192
KEW
KE7719
22
22
1-22
17-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-13
LS
C (centre)
28
22-14
LS
S (pump)
51
22-15
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/15 05:09
LS
C monitor pre-bow
04/15 05:18
LS
Monitor pre-count (L)
04/15 05:29
LS
Boat in
04/15 05:50
LS
Deposition start
04/15 07:17
LS
Deposition end
04/15 10:57
LS
Boat out
04/15 12:01
LS
Monitor post-count (L)
04/15 12:09
LS
Thickness L, C, S (reflectometer)
04/15 12:13
LS
Index, C monitor (ellipsometer)
04/15 12:41
LS
C monitor backside nitride strip (CF4 etcher)
04/15 14:32
KV
C monitor post-bow
04/15 12:55
LS
Product visual, back in box
04/15 13:36
LS
Remarks
Bow read right after index, RR was using the etcher.
Monitors to retain box after last reading, 90 days.
Card 13 of 29

--- page 14 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-084
Date
04/15/2026
Operator
KV
Recipe
LSN-835
Target
10000 Å
Dep time set
202.8 min
Ran
202.8 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1193
KEW
KE7719
22
22
1-22
17-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-16
KV
C (centre)
28
22-17
KV
S (pump)
51
22-18
KV
Steps
Step
Done
By
Note
RCA clean, spin dry
04/15 13:05
KV
C monitor pre-bow
04/15 13:14
KV
Monitor pre-count (L)
04/15 13:41
KV
Boat in
04/15 14:00
KV
Deposition start
04/15 15:25
KV
Deposition end
04/15 18:47
KV
Boat out
04/15 19:59
KV
Monitor post-count (L)
04/15 20:07
KV
Thickness L, C, S (reflectometer)
04/15 20:15
KV
Index, C monitor (ellipsometer)
04/15 20:37
KV
C monitor backside nitride strip (CF4 etcher)
04/15 21:01
KV
C monitor post-bow
04/15 21:38
KV
Product visual, back in box
04/15 21:34
KV
Remarks
Monitors to retain box after last reading, 90 days.
Card 14 of 29

--- page 15 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-085
Date
04/16/2026
Operator
LS
Recipe
LSN-835
Target
5000 Å
Dep time set
101.4 min
Ran
101.4 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1194
LMC
LM-20891
25
25
1-25
14-27, 29-39
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-19
LS
C (centre)
28
22-20
LS
S (pump)
51
22-21
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/16 05:56
LS
C monitor pre-bow
04/16 06:05
LS
Monitor pre-count (L)
04/16 06:10
LS
Boat in
04/16 06:30
LS
Deposition start
04/16 08:00
LS
Deposition end
04/16 09:41
LS
Boat out
04/16 10:44
LS
Monitor post-count (L)
04/16 10:52
LS
Thickness L, C, S (reflectometer)
04/16 10:56
LS
Index, C monitor (ellipsometer)
04/16 11:25
LS
C monitor backside nitride strip (CF4 etcher)
04/16 11:41
LS
C monitor post-bow
04/16 12:19
LS
Product visual, back in box
04/16 12:19
LS
Remarks
Thin. Told RR, wants centre TC looked at.
Monitors to retain box after last reading, 90 days.
Card 15 of 29

--- page 16 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-086
Date
04/17/2026
Operator
LS
Recipe
LSN-835
Target
2000 Å
Dep time set
46.0 min
Ran
46.0 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1195
AMO
AMO-1170
22
22
1-22
6-27
W-1196
FIT
FI-MF-0093
10
10
1-10
29-38
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
22-22
LS
C (centre)
28
22-23
LS
S (pump)
51
22-24
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/17 05:46
LS
C monitor pre-bow
04/17 05:55
LS
Monitor pre-count (L)
04/17 06:00
LS
Boat in
04/17 06:20
LS
Deposition start
04/17 07:52
LS
Deposition end
04/17 08:38
LS
Boat out
04/17 09:40
LS
Monitor post-count (L)
04/17 09:48
LS
Thickness L, C, S (reflectometer)
04/17 10:01
LS
Index, C monitor (ellipsometer)
04/17 10:30
LS
C monitor backside nitride strip (CF4 etcher)
04/17 10:50
LS
C monitor post-bow
04/17 11:27
LS
Product visual, back in box
04/17 11:15
LS
Remarks
Two lots in boat. AMO door half, FIT pump half.
Monitors to retain box after last reading, 90 days.
Card 16 of 29

--- page 17 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-087
Date
04/17/2026
Operator
KV
Recipe
LSN-835
Target
2000 Å
Dep time set
40.6 min
Ran
40.6 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1197
AMO
AMO-1170
20
20
1-20
18-27, 29-38
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
23-01
KV
C (centre)
28
23-02
KV
S (pump)
51
23-03
KV
Steps
Step
Done
By
Note
RCA clean, spin dry
04/17 13:08
KV
C monitor pre-bow
04/17 13:17
KV
Monitor pre-count (L)
04/17 13:35
KV
Boat in
04/17 13:50
KV
Deposition start
04/17 15:23
KV
Deposition end
04/17 16:03
KV
Boat out
04/17 17:08
KV
Monitor post-count (L)
04/17 17:16
KV
Thickness L, C, S (reflectometer)
04/17 17:25
KV
Index, C monitor (ellipsometer)
04/17 17:55
KV
C monitor backside nitride strip (CF4 etcher)
04/17 18:10
KV
C monitor post-bow
04/17 18:44
KV
Product visual, back in box
04/17 18:43
KV
Remarks
First of the new box of monitors.
Monitors to retain box after last reading, 90 days.
Card 17 of 29

--- page 18 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-088
Date
04/20/2026
Operator
KV
Recipe
LSN-835
Target
3000 Å
Dep time set
60.9 min
Ran
60.9 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1198
FIT
FI-MF-0097
12
12
1-12
6-17
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
23-04
KV
C (centre)
28
23-05
KV
S (pump)
51
23-06
KV
Steps
Step
Done
By
Note
RCA clean, spin dry
04/20 06:24
KV
C monitor pre-bow
04/20 06:33
KV
Monitor pre-count (L)
04/20 06:58
KV
Boat in
04/20 07:15
KV
Deposition start
04/20 08:39
KV
Deposition end
04/20 09:39
KV
Boat out
04/20 10:41
KV
Monitor post-count (L)
04/20 10:49
KV
Thickness L, C, S (reflectometer)
04/20 11:03
KV
Index, C monitor (ellipsometer)
04/20 11:32
KV
C monitor backside nitride strip (CF4 etcher)
04/20 11:43
KV
C monitor post-bow
04/20 12:23
KV
Product visual, back in box
04/20 12:16
KV
Remarks
Monitors to retain box after last reading, 90 days.
Card 18 of 29

--- page 19 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-089
Date
04/20/2026
Operator
KV
Recipe
LSN-835
Target
2000 Å
Dep time set
44.4 min
Ran
44.4 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1199
AMO
AMO-1170
20
20
1-20
18-27, 29-38
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
23-07
KV
C (centre)
28
23-08
KV
S (pump)
51
23-09
KV
Steps
Step
Done
By
Note
RCA clean, spin dry
04/20 13:21
KV
C monitor pre-bow
04/20 13:30
KV
Monitor pre-count (L)
04/20 13:38
KV
Boat in
04/20 14:00
KV
Deposition start
04/20 15:26
KV
Deposition end
04/20 16:10
KV
Boat out
04/20 17:09
KV
Monitor post-count (L)
04/20 17:17
KV
Thickness L, C, S (reflectometer)
04/20 17:29
KV
Index, C monitor (ellipsometer)
04/20 17:55
KV
C monitor backside nitride strip (CF4 etcher)
04/20 18:18
KV
C monitor post-bow
04/20 18:57
KV
Product visual, back in box
04/20 18:44
KV
Remarks
Wafer 11 dropped at unload, scrapped. 19 left.
Monitors to retain box after last reading, 90 days.
Card 19 of 29

--- page 20 of 29 ---
WALWORTH FILM SERVICES
Tube 3 LPCVD nitride run card   Form F-12 rev D
T3-26-090
Date
04/21/2026
Operator
LS
Recipe
STO-800
Target
1500 Å
Dep time set
55.6 min
Ran
55.6 min
Load
Lot
Cust
PO
Recd
Loaded
Wafers
Boat slots (wafer 1 nearest door)
W-1200
MPH
4500-3342
40
40
1-40
8-27, 29-48
Monitors loaded
Position
Boat slot
Scribe
Loaded by
L (door)
5
23-10
LS
C (centre)
28
23-11
LS
S (pump)
51
23-12
LS
Steps
Step
Done
By
Note
RCA clean, spin dry
04/21 06:03
LS

… (the rest is in the original file)
```

## T3\_run\_log\_2026-04.xlsx

[Open the file](inputs/T3_run_log_2026-04.xlsx) · Excel workbook, 12 KB

**Sheet: Run log**

| Tube 3 run log   April 2026   (cum film carried in from March: 8.75 µm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | Op | Recipe | Target (Å) | Lots | Zone L (°C) | Zone C (°C) | Zone S (°C) | Press (mTorr) | DCS set (sccm) | NH3 set (sccm) | NH3 read (sccm) | Throttle (%) | Dep time (min) | Mon L (Å) |
| T3-26-071 | 2026-04-01 | LS | LSN-835 | 5000 | W-1181 | 835.2 | 835 | 835.1 | 200 | 100 | 25 | 25 | 42 | 111.1 | 5130 |
| T3-26-072 | 2026-04-01 | LS | STO-800 | 1500 | W-1182 | 799.7 | 800.1 | 800.3 | 250 | 25 | 75 | 75 | 36 | 55.6 | 1535 |
| T3-26-073 | 2026-04-02 | LS | LSN-835 | 2000 | W-1183 | 834.8 | 834.9 | 834.9 | 200 | 100 | 25 | 24.9 | 41.5 | 44.4 | 2018 |
| T3-26-074 | 2026-04-02 | LS | STO-800 | 1000 | W-1184 | 800.1 | 800.2 | 799.9 | 250 | 25 | 75 | 75 | 36 | 37 | 1011 |
| T3-26-075 | 2026-04-06 | LS | LSN-835 | 10000 | W-1185 | 834.8 | 835.3 | 835.1 | 200 | 100 | 25 | 25 | 42 | 222.2 | 10289 |
| T3-26-076 | 2026-04-07 | LS | LSN-835 | 5000 | W-1186 | 835 | 835.3 | 835 | 200 | 100 | 25 | 25 | 42 | 37 | 1701 |
| T3-26-077 | 2026-04-08 | LS | LSN-835 | 5000 | W-1186 | 834.7 | 835 | 835.3 | 200 | 100 | 25 | 25 | 42.5 | 74.1 | 3397 |
| T3-26-078 | 2026-04-09 | LS | LSN-835 | 3000 | W-1187 | 835.3 | 835.2 | 835.2 | 200 | 100 | 25 | 25 | 41.5 | 66.7 | 3104 |
| T3-26-079 | 2026-04-10 | LS | STO-800 | 1500 | W-1188 | 800.3 | 799.9 | 800.2 | 250 | 25 | 75 | 75 | 36 | 55.6 | 1526 |
| T3-26-080 | 2026-04-13 | KV | STO-800 | 1000 | W-1189 | 799.9 | 800.2 | 800 | 250 | 25 | 75 | 75 | 36 | 37 | 1026 |
| T3-26-081 | 2026-04-13 | KV | LSN-835 | 5000 | W-1190 | 834.8 | 834.8 | 835.2 | 200 | 100 | 25 | 25.1 | 42 | 111.1 | 5584 |
| T3-26-082 | 2026-04-14 | KV | LSN-835 | 5000 | W-1191 | 835 | 835.2 | 835.1 | 200 | 100 | 25 | 25 | 42.5 | 101.4 | 5063 |
| T3-26-083 | 2026-04-15 | LS | LSN-835 | 10000 | W-1192 | 835.3 | 835.1 | 835.1 | 200 | 100 | 25 | 24.9 | 42.5 | 220.7 | 10192 |
| T3-26-084 | 2026-04-15 | KV | LSN-835 | 10000 | W-1193 | 834.9 | 835.1 | 835 | 200 | 100 | 25 | 25.1 | 41.5 | 202.8 | 10188 |
| T3-26-085 | 2026-04-16 | LS | LSN-835 | 5000 | W-1194 | 835.2 | 835.3 | 834.7 | 200 | 100 | 25 | 24.9 | 42 | 101.4 | 4644 |
| T3-26-086 | 2026-04-17 | LS | LSN-835 | 2000 | W-1195; W-1196 | 835 | 835.2 | 835.1 | 200 | 100 | 25 | 25 | 42 | 46 | 2016 |
| T3-26-087 | 2026-04-17 | KV | LSN-835 | 2000 | W-1197 | 835.1 | 835 | 835.3 | 200 | 100 | 25 | 25 | 42 | 40.6 | 2050 |
| T3-26-088 | 2026-04-20 | KV | LSN-835 | 3000 | W-1198 | 834.7 | 835 | 834.9 | 200 | 100 | 25 | 25.1 | 42 | 60.9 | 3030 |
| T3-26-089 | 2026-04-20 | KV | LSN-835 | 2000 | W-1199 | 835 | 835 | 834.7 | 200 | 100 | 25 | 24.9 | 41.5 | 44.4 | 2239 |
| T3-26-090 | 2026-04-21 | LS | STO-800 | 1500 | W-1200 | 799.9 | 800.2 | 799.7 | 250 | 25 | 75 | 75 | 36.5 | 55.6 | 1530 |
| T3-26-091 | 2026-04-22 | RR | LSN-835 | 2000 | none (dummies) | 835.3 | 835 | 835 | 200 | 100 | 25 | 25.1 | 40 | 44.4 | 2129 |
| T3-26-092 | 2026-04-23 | LS | LSN-835 | 10000 | W-1201 | 835.3 | 835 | 835 | 200 | 100 | 25 | 25 | 40 | 221 | 10566 |
| T3-26-093 | 2026-04-24 | LS | LSN-835 | 5000 | W-1202 | 835.1 | 834.9 | 835 | 200 | 100 | 25 | 25 | 39.5 | 106.7 | 5137 |
| T3-26-094 | 2026-04-24 | KV | LSN-835 | 3000 | W-1203 | 835.3 | 835.2 | 835.2 | 200 | 100 | 25 | 25 | 40 | 60.9 | 3179 |
| T3-26-095 | 2026-04-27 | LS | STO-800 | 1000 | W-1204 | 800 | 800.1 | 800.1 | 250 | 25 | 75 | 75.1 | 29.5 | 37 | 1028 |
| T3-26-096 | 2026-04-27 | KV | LSN-835 | 2000 | W-1205 | 835.1 | 835.3 | 835.2 | 200 | 100 | 25 | 25.1 | 39.5 | 43.5 | 2279 |
| T3-26-097 | 2026-04-28 | LS | STO-800 | 1500 | W-1206 | 800.2 | 799.9 | 800 | 250 | 25 | 75 | 75.1 | 30 | 55.6 | 1535 |
| T3-26-098 | 2026-04-29 | RR | LSN-835 | 5000 | none (dummies) | 834.9 | 835 | 835.3 | 200 | 100 | 25 | 24.9 | 40 | 110 | 5289 |
| T3-26-099 | 2026-04-30 | LS | LSN-835 | 2000 | W-1207 | 835.2 | 835 | 834.7 | 200 | 100 | 25 | 25 | 40 | 42.3 | 2008 |

… (more columns in the original file)

**Sheet: Maintenance**

| Tube 3 maintenance notes, April 2026 |   |   |
|---|---|---|
| Date | By | Note |
| 2026-04-02 | RR | Pump 3 oil change, 41 hrs early. Base 8 mTorr, leak rate 1.1 mTorr/min |
| 2026-04-07 | RR | Contactor on boiler tripped, building dip about 2 s. UPS held controls, gas box interlocked shut. Run 076 down |
| 2026-04-10 | RR | Quarterly profile TC, 835 setpoint: L 835.3 / C 835.0 / S 834.8. OK |
| 2026-04-17 | RR | LS asked me to look at centre TC (run 085 thin). Profiled again at 835: L 835.2 / C 835.1 / S 834.9. Nothing found. Left alone |
| 2026-04-22 | RR | NH3 MFC zero wandering, would not hold. Pulled S/N 2217-A (100 sccm, NH3) and sent to Parma Flow for repair, back about 5/15. Fitted spare off the shelf, S/N 0934, tag reads 100 SCCM N2, cal 11/2025. Zero good, leak check good. Recipe setpoints not changed. Check run 091 in tolerance |
| 2026-04-23 | RR | DCS cylinder swap, new lot AG-60417. Purged x10 |
| 2026-04-28 | RR | New quartz baffles, door end. Coat run on 4/29 (098) |

**Sheet: May bookings**

| Tube 3 bookings, May 2026 (as of 4/30) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Date | Customer | PO | Recipe | Target (Å) | Wafers | Note |
| 2026-05-05 | KEW | KE7744 | LSN-835 | 10000 | 22 | Wafers here |
| 2026-05-06 | AMO | AMO-1181 | LSN-835 | 2000 | 20 | Wafers here |
| 2026-05-07 | LMC | LM-20913 | LSN-835 | 5000 | 25 | Due in 5/4 |
| 2026-05-08 | MPH | 4500-3360 | STO-800 | 1500 | 40 | Due in 5/6 |
| 2026-05-12 | WRC | R26-058 | STO-800 | 1000 | 25 |   |
| 2026-05-13 | FIT | FI-MF-0101 | LSN-835 | 3000 | 12 |   |

## certificate\_register\_2026.xlsx

[Open the file](inputs/certificate_register_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Issued Apr**

| Certificates issued, Tube 3, April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cert no. | Lot | Cust | PO | Run | Qty shipped | Target (Å) | Mean (Å) | Min wafer (Å) | Max wafer (Å) | Index n | Stress (MPa) | Adders | Ship date | Signed |
| C-26-119 | W-1181 | LMC | LM-20877 | 071 | 25 | 5000 | 5032 | 4978 | 5088 | 2.191 | 192 | 7 | 2026-04-06 | CW |
| C-26-120 | W-1182 | MPH | 4500-3318 | 072 | 40 | 1500 | 1508 | 1482 | 1532 | 2.002 | n/a | 5 | 2026-04-06 | CW |
| C-26-121 | W-1183 | AMO | AMO-1162 | 073 | 20 | 2000 | 1978 | 1960 | 1996 | 2.188 | 189 | 7 | 2026-04-08 | CW |
| C-26-122 | W-1184 | WRC | R26-041 | 074 | 25 | 1000 | 993 | 984 | 1004 | 2.001 | n/a | 5 | 2026-04-08 | CW |
| C-26-123 | W-1185 | KEW | KE7719 | 075 | 22 | 10000 | 10096 | 10001 | 10189 | 2.192 | 193 | 5 | 2026-04-10 | CW |
| C-26-124 | W-1186 | LMC | LM-20877 | 076 + 077 | 24 | 5000 | 5003 | 4947 | 5058 | 2.19 | 188 | 6 | 2026-04-14 | CW |
| C-26-125 | W-1187 | FIT | FI-MF-0093 | 078 | 12 | 3000 | 3045 | 3029 | 3061 | 2.193 | 195 | 10 | 2026-04-14 | CW |
| C-26-126 | W-1188 | MPH | 4500-3318 | 079 | 39 | 1500 | 1496 | 1471 | 1522 | 2 | n/a | 10 | 2026-04-15 | CW |
| C-26-127 | W-1189 | WRC | R26-041 | 080 | 24 | 1000 | 1009 | 999 | 1019 | 2.003 | n/a | 13 | 2026-04-17 | CW |
| C-26-128 | W-1191 | LMC | LM-20891 | 082 | 25 | 5000 | 4966 | 4911 | 5022 | 2.188 | 173 | 9 | 2026-04-17 | CW |
| C-26-129 | W-1193 | KEW | KE7719 | 084 | 22 | 10000 | 9987 | 9888 | 10084 | 2.189 | 168 | 13 | 2026-04-20 | CW |
| C-26-130 | W-1197 | AMO | AMO-1170 | 087 | 20 | 2000 | 2011 | 1994 | 2028 | 2.192 | 189 | 11 | 2026-04-21 | CW |
| C-26-131 | W-1198 | FIT | FI-MF-0097 | 088 | 12 | 3000 | 3013 | 2999 | 3027 | 2.187 | 192 | 15 | 2026-04-23 | CW |
| C-26-132 | W-1200 | MPH | 4500-3342 | 090 | 40 | 1500 | 1502 | 1477 | 1527 | 2.001 | n/a | 14 | 2026-04-24 | CW |

**Sheet: No cert yet**

| Lots in the building with no certificate, 4/30/26. Next certificate number C-26-133 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Lot | Cust | PO | Run | Qty on hand | Log status | Where |
| W-1190 | LMC | LM-20891 | 081 | 25 | HOLD, thickness | Dry box 1 |
| W-1192 | KEW | KE7719 | 083 | 22 | Passed, waiting for cert | Dry box 1 |
| W-1194 | LMC | LM-20891 | 085 | 25 | HOLD, thickness | Dry box 1 |
| W-1195 | AMO | AMO-1170 | 086 | 22 | Passed, waiting for cert | Dry box 1 |
| W-1196 | FIT | FI-MF-0093 | 086 | 10 | Passed, waiting for cert | Dry box 1 |
| W-1199 | AMO | AMO-1170 | 089 | 19 | HOLD, thickness | Dry box 2 |
| W-1201 | KEW | KE7744 | 092 | 22 | Passed, waiting for cert | Dry box 2 |
| W-1202 | LMC | LM-20891 | 093 | 25 | Passed, waiting for cert | Dry box 2 |
| W-1203 | FIT | FI-MF-0097 | 094 | 12 | Passed, waiting for cert | Dry box 2 |
| W-1204 | WRC | R26-052 | 095 | 24 | Passed, waiting for cert | Dry box 2 |
| W-1205 | AMO | AMO-1170 | 096 | 20 | HOLD, thickness | Dry box 3 |
| W-1206 | MPH | 4500-3342 | 097 | 40 | Passed, waiting for cert | Dry box 3 |
| W-1207 | FIT | FI-MF-0101 | 099 | 8 | Passed, waiting for cert | Dry box 3 |

## customer\_requirements\_CR-3\_revH.pdf

[Open the file](inputs/customer_requirements_CR-3_revH.pdf) · PDF, 35 KB

```
Customer requirements, Tube 3 nitride
Sheet CR-3, rev H, 02/17/2026. Kept by C. Weber. Limits apply to every wafer in the lot unless the customer has agreed
otherwise in writing. Thickness is wafer mean. Within-wafer non-uniformity, (max - min) / (2 x mean), is 4 % maximum for
everyone.
LMC Lorain Microsensor Co., Lorain, OH
Recipe
LSN-835
Thickness
±5 % of target
Stress
120 to 250 MPa tensile
Index at 632.8 nm
Report
Particle adders, 0.3 µm and up
50
Contact
Marisol Fields, Quality
Pressure sensor diaphragms. Ship in their boxes, 25s. Certificate by email and in the box.
AMO Akron Membrane Optics, Akron, OH
Recipe
LSN-835
Thickness
±4 % of target
Stress
100 to 200 MPa tensile
Index at 632.8 nm
2.15 to 2.23
Particle adders, 0.3 µm and up
30
Contact
Alejandra Sanchez, Process
Free-standing windows. No wafer with a cracked edge. Will take part lots if the wafer numbers are on the certificate.
KEW Keystone Emitter Works, Erie, PA
Recipe
LSN-835
Thickness
±7 % of target
Stress
250 MPa tensile maximum
Index at 632.8 nm
Not specified, report
Particle adders, 0.3 µm and up
60
Contact
Stephen Johnston, Operations
Heater membranes. Lots of 22. UPS Ground, 1 day.
FIT Firelands Institute Microfabrication Core, Sandusky, OH
Recipe
LSN-835
Thickness
±10 % of target
Stress
300 MPa tensile maximum
Index at 632.8 nm
Not specified, report
Particle adders, 0.3 µm and up
Report
Contact
Astrid Mason, Facility Manager
Research grade, several users per lot. Values get used in student process models, so numbers matter more than limits.
MPH Mahoning Photonics, Youngstown, OH
Recipe
STO-800
Thickness
±5 % of target
Stress
Not measured
Index at 632.8 nm
1.98 to 2.03
Particle adders, 0.3 µm and up
40
Contact
Receiving
Mask nitride. 40 per run.
WRC Wickliffe Radiation Components, Wickliffe, OH
Recipe
STO-800
Thickness
±5 % of target
Stress
Not measured
Index at 632.8 nm
1.98 to 2.03
Particle adders, 0.3 µm and up
40
Contact
Receiving
Diode passivation. Pick-up by their driver, Tuesdays and Fridays.
```

## fwd\_open\_lots\_2026-04-30.eml

[Open the file](inputs/fwd_open_lots_2026-04-30.eml) · email, 2 KB

```
From: Cynthia Weber <cweber@walworthfilm.com>
To: Isabella Bryant <ibryant@walworthfilm.com>
Date: Thu, 30 Apr 2026 17:22:41 -0400
Subject: Fwd: open lots, three customers

Isabella,

Customer mail on the open lots, all in one place.

Cynthia

---------- Forwarded message ----------
From: Marisol Fields <mfields@lorainmicrosensor.com>
Date: Wed, Apr 29, 2026 at 10:06 AM
Subject: LM-20891 balance

Hi Cynthia,

We have received W-1191 against LM-20891 and it is in stock, not started yet.
We are still waiting on 1190, 1194 and 1202.

You mentioned 1190 came out at about 5,475. We talked about it here and can
live with it one time. Put the actual thickness on the certificate and write
"accepted by LMC, M. Fields 4/29" in the remarks and go ahead and ship.

We plan to start the next diaphragm build on May 11 and need at least 50 good
wafers in hand by then.

Marisol

---------- Forwarded message ----------
From: Stephen Johnston <s.johnston@keystoneemitter.com>
Date: Tue, Apr 28, 2026 at 2:51 PM
Subject: KE7719 / KE7744

Cynthia,

1193 arrived fine, thanks. We put one wafer through the SEM as we do with every
lot and got 0.91 micron at the centre. Your cert has 0.999. Our scale bar has
not been checked since last fall so I am putting it down to that and have asked
for a calibration. The lot goes into the membrane etch on Friday May 8. No
action on your side.

When can I expect 1192 and 1201? I can use either one. I need 22 wafers here by
the 8th.

Stephen Johnston

---------- Forwarded message ----------
From: Alejandra Sanchez <asanchez@akronmembrane.com>
Date: Thu, Apr 30, 2026 at 9:15 AM
Subject: AMO-1170

Cynthia,

Checking on AMO-1170. We have 1197. Lucas told our driver 1195 is done and 1199
and 1205 are on hold for thickness. 1197 is scheduled for KOH on Thursday the
7th. If 1195 can come down with the Monday driver that keeps the line going.

Part lots are fine as always, just list the wafers.

Alejandra Sanchez
```

## metrology\_log\_2026-04.xlsx

[Open the file](inputs/metrology_log_2026-04.xlsx) · Excel workbook, 13 KB

**Sheet: Index**

| Single-wavelength ellipsometer, 632.8 nm, 70 deg. Centre (C) monitor, 5-point mean. Index only (thickness order not resolved) |   |   |   |   |   |
|---|---|---|---|---|---|
| Date/time | Run | Scribe | Op | Index n | Spread (max-min) |
| 2026-04-01 11:15 | T3-26-071 | 21-02 | LS | 2.191 | 0.005 |
| 2026-04-01 17:55 | T3-26-072 | 21-05 | LS | 2.002 | 0.005 |
| 2026-04-02 10:29 | T3-26-073 | 21-08 | LS | 2.188 | 0.005 |
| 2026-04-02 16:36 | T3-26-074 | 21-11 | LS | 2.001 | 0.007 |
| 2026-04-06 13:15 | T3-26-075 | 21-14 | LS | 2.192 | 0.008 |
| 2026-04-07 10:26 | T3-26-076 | 21-17 | LS | 2.189 | 0.005 |
| 2026-04-08 11:07 | T3-26-077 | 21-20 | LS | 2.19 | 0.004 |
| 2026-04-09 11:00 | T3-26-078 | 21-23 | LS | 2.193 | 0.003 |
| 2026-04-10 11:06 | T3-26-079 | 22-02 | LS | 2 | 0.004 |
| 2026-04-13 11:40 | T3-26-080 | 22-05 | KV | 2.003 | 0.006 |
| 2026-04-13 19:21 | T3-26-081 | 22-08 | KV | 2.19 | 0.008 |
| 2026-04-14 19:04 | T3-26-082 | 22-11 | KV | 2.188 | 0.008 |
| 2026-04-15 12:41 | T3-26-083 | 22-14 | LS | 2.191 | 0.005 |
| 2026-04-15 20:37 | T3-26-084 | 22-17 | KV | 2.189 | 0.007 |
| 2026-04-16 11:25 | T3-26-085 | 22-20 | LS | 2.19 | 0.008 |
| 2026-04-17 10:30 | T3-26-086 | 22-23 | LS | 2.19 | 0.008 |
| 2026-04-17 17:55 | T3-26-087 | 23-02 | KV | 2.192 | 0.005 |
| 2026-04-20 11:32 | T3-26-088 | 23-05 | KV | 2.187 | 0.005 |
| 2026-04-20 17:55 | T3-26-089 | 23-08 | KV | 2.19 | 0.007 |
| 2026-04-21 10:45 | T3-26-090 | 23-11 | LS | 2.001 | 0.004 |
| 2026-04-22 17:39 | T3-26-091 | 23-14 | RR | 2.268 | 0.007 |
| 2026-04-23 12:54 | T3-26-092 | 23-17 | LS | 2.271 | 0.006 |
| 2026-04-24 11:37 | T3-26-093 | 23-20 | LS | 2.269 | 0.003 |
| 2026-04-24 17:56 | T3-26-094 | 23-23 | KV | 2.272 | 0.005 |
| 2026-04-27 10:15 | T3-26-095 | 24-02 | LS | 2.013 | 0.004 |
| 2026-04-27 17:48 | T3-26-096 | 24-05 | KV | 2.27 | 0.008 |
| 2026-04-28 10:36 | T3-26-097 | 24-08 | LS | 2.012 | 0.006 |
| 2026-04-29 12:18 | T3-26-098 | 24-11 | RR | 2.269 | 0.006 |
| 2026-04-30 10:19 | T3-26-099 | 24-14 | LS | 2.27 | 0.005 |

**Sheet: Stress**

| Stylus bow tool, 80 mm scan, C monitor. Stress by Stoney, (100) Si biaxial modulus 180.5 GPa. Wafer and film thickness keyed in by operator. + = tensile |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Run | Scribe | Op | Pre-bow time | Pre-bow (µm) | Post-bow time | Post-bow (µm) | Change (µm) | Wafer thk keyed (µm) | Film thk keyed (Å) | Stress (MPa) |
| T3-26-071 | 21-02 | LS | 2026-04-01 05:49 | -0.18 | 2026-04-01 12:14 | 9.11 | 9.29 | 525 | 5024 | 192 |
| T3-26-073 | 21-08 | LS | 2026-04-02 06:04 | -3.39 | 2026-04-02 11:33 | 0.21 | 3.6 | 525 | 1978 | 189 |
| T3-26-075 | 21-14 | LS | 2026-04-06 05:25 | -1.37 | 2026-04-06 14:17 | 17.43 | 18.8 | 525 | 10097 | 193 |
| T3-26-076 | 21-17 | LS | 2026-04-07 06:03 | -1.62 | 2026-04-07 11:10 | 1.41 | 3.03 | 525 | 1668 | 188 |
| T3-26-077 | 21-20 | LS | 2026-04-08 05:59 | -4.52 | 2026-04-08 11:56 | 1.52 | 6.04 | 525 | 3327 | 188 |
| T3-26-078 | 21-23 | LS | 2026-04-09 05:58 | 4.6 | 2026-04-09 11:54 | 10.33 | 5.73 | 525 | 3046 | 195 |
| T3-26-081 | 22-08 | KV | 2026-04-13 13:31 | -4.41 | 2026-04-13 20:26 | 4.72 | 9.13 | 525 | 5474 | 173 |
| T3-26-082 | 22-11 | KV | 2026-04-14 13:18 | 4.69 | 2026-04-14 19:55 | 12.99 | 8.3 | 525 | 4959 | 173 |
| T3-26-083 | 22-14 | LS | 2026-04-15 05:18 | -2.36 | 2026-04-15 12:55 | -2.14 | 0.22 | 525 | 10002 | 2 |
| T3-26-084 | 22-17 | KV | 2026-04-15 13:14 | 5.02 | 2026-04-15 21:38 | 21.19 | 16.17 | 525 | 9988 | 168 |
| T3-26-085 | 22-20 | LS | 2026-04-16 06:05 | -0.89 | 2026-04-16 12:19 | 7.46 | 8.35 | 525 | 4553 | 190 |
| T3-26-086 | 22-23 | LS | 2026-04-17 05:55 | 1.84 | 2026-04-17 11:27 | 5.59 | 3.75 | 525 | 2058 | 189 |
| T3-26-087 | 23-02 | KV | 2026-04-17 13:17 | 1.63 | 2026-04-17 18:44 | 5.3 | 3.67 | 525 | 2011 | 189 |
| T3-26-088 | 23-05 | KV | 2026-04-20 06:33 | 6.9 | 2026-04-20 12:23 | 12.41 | 5.51 | 525 | 2970 | 192 |
| T3-26-089 | 23-08 | KV | 2026-04-20 13:30 | 13.43 | 2026-04-20 18:57 | 17.53 | 4.1 | 525 | 2193 | 194 |
| T3-26-091 | 23-14 | RR | 2026-04-22 12:47 | -7.5 | 2026-04-22 18:32 | -5.64 | 1.86 | 525 | 2088 | 92 |
| T3-26-092 | 23-17 | LS | 2026-04-23 05:25 | 14.48 | 2026-04-23 13:39 | 23.48 | 9 | 525 | 10359 | 90 |
| T3-26-093 | 23-20 | LS | 2026-04-24 05:39 | 10.29 | 2026-04-24 12:30 | 14.83 | 4.54 | 525 | 5041 | 93 |
| T3-26-094 | 23-23 | KV | 2026-04-24 12:57 | 5.2 | 2026-04-24 19:03 | 7.65 | 2.45 | 525 | 3113 | 82 |
| T3-26-096 | 24-05 | KV | 2026-04-27 12:58 | 9.05 | 2026-04-27 18:42 | 10.85 | 1.8 | 525 | 2237 | 83 |
| T3-26-098 | 24-11 | RR | 2026-04-29 06:16 | 0.02 | 2026-04-29 13:22 | 4.67 | 4.65 | 525 | 5186 | 93 |
| T3-26-099 | 24-14 | LS | 2026-04-30 05:39 | 7.3 | 2026-04-30 11:27 | 9.08 | 1.78 | 525 | 1969 | 94 |

**Sheet: Particles**

| Surface scanner, L monitor, 0.3 µm and up, 5 mm edge exclusion. Counts per wafer |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Run | Scribe | Op | Pre time | Pre count | Post time | Post count |
| T3-26-071 | 21-01 | LS | 2026-04-01 06:00 | 13 | 2026-04-01 10:41 | 20 |
| T3-26-072 | 21-04 | LS | 2026-04-01 13:22 | 8 | 2026-04-01 17:19 | 13 |
| T3-26-073 | 21-07 | LS | 2026-04-02 06:14 | 9 | 2026-04-02 09:57 | 16 |
| T3-26-074 | 21-10 | LS | 2026-04-02 12:30 | 13 | 2026-04-02 16:06 | 18 |
| T3-26-075 | 21-13 | LS | 2026-04-06 05:54 | 14 | 2026-04-06 12:42 | 19 |
| T3-26-076 | 21-16 | LS | 2026-04-07 06:25 | 9 | 2026-04-07 09:49 | 15 |
| T3-26-077 | 21-19 | LS | 2026-04-08 06:07 | 4 | 2026-04-08 10:27 | 10 |
| T3-26-078 | 21-22 | LS | 2026-04-09 06:14 | 4 | 2026-04-09 10:20 | 14 |
| T3-26-079 | 22-01 | LS | 2026-04-10 06:26 | 6 | 2026-04-10 10:25 | 16 |
| T3-26-080 | 22-04 | KV | 2026-04-13 07:11 | 4 | 2026-04-13 10:59 | 17 |
| T3-26-081 | 22-07 | KV | 2026-04-13 13:46 | 10 | 2026-04-13 18:52 | 22 |
| T3-26-082 | 22-10 | KV | 2026-04-14 13:47 | 6 | 2026-04-14 18:29 | 15 |
| T3-26-083 | 22-13 | LS | 2026-04-15 05:29 | 9 | 2026-04-15 12:09 | 23 |
| T3-26-084 | 22-16 | KV | 2026-04-15 13:41 | 12 | 2026-04-15 20:07 | 25 |
| T3-26-085 | 22-19 | LS | 2026-04-16 06:10 | 7 | 2026-04-16 10:52 | 21 |
| T3-26-086 | 22-22 | LS | 2026-04-17 06:00 | 14 | 2026-04-17 09:48 | 28 |
| T3-26-087 | 23-01 | KV | 2026-04-17 13:35 | 34 | 2026-04-17 17:16 | 45 |
| T3-26-088 | 23-04 | KV | 2026-04-20 06:58 | 4 | 2026-04-20 10:49 | 19 |
| T3-26-089 | 23-07 | KV | 2026-04-20 13:38 | 7 | 2026-04-20 17:17 | 21 |
| T3-26-090 | 23-10 | LS | 2026-04-21 06:12 | 6 | 2026-04-21 10:10 | 20 |
| T3-26-091 | 23-13 | RR | 2026-04-22 13:01 | 12 | 2026-04-22 17:00 | 28 |
| T3-26-092 | 23-16 | LS | 2026-04-23 05:40 | 7 | 2026-04-23 12:24 | 22 |
| T3-26-093 | 23-19 | LS | 2026-04-24 06:04 | 10 | 2026-04-24 10:59 | 27 |
| T3-26-094 | 23-22 | KV | 2026-04-24 13:18 | 9 | 2026-04-24 17:17 | 23 |
| T3-26-095 | 24-01 | LS | 2026-04-27 06:15 | 14 | 2026-04-27 09:48 | 30 |
| T3-26-096 | 24-04 | KV | 2026-04-27 13:12 | 10 | 2026-04-27 17:06 | 29 |
| T3-26-097 | 24-07 | LS | 2026-04-28 06:13 | 14 | 2026-04-28 09:59 | 32 |
| T3-26-098 | 24-10 | RR | 2026-04-29 06:40 | 4 | 2026-04-29 11:33 | 19 |
| T3-26-099 | 24-13 | LS | 2026-04-30 06:00 | 14 | 2026-04-30 09:44 | 31 |

**Sheet: Daily check**

| Reflectometer daily check, oxide step wafer S/N OX-114, certified 996.8 Å and 4984 Å. Accept within 1.0 % |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Date | Op | Film file | Step 1 (Å) | Step 2 (Å) | GOF | Result |
| 2026-04-01 | LS | OXIDE\_TH | 997.2 | 4983.7 | 0.997 | OK |
| 2026-04-02 | LS | OXIDE\_TH | 995.8 | 4993.5 | 0.998 | OK |
| 2026-04-06 | LS | OXIDE\_TH | 996.2 | 4982.8 | 0.999 | OK |
| 2026-04-07 | LS | OXIDE\_TH | 997.2 | 4989.7 | 0.997 | OK |
| 2026-04-08 | LS | OXIDE\_TH | 994.9 | 4984.8 | 0.998 | OK |
| 2026-04-09 | LS | OXIDE\_TH | 998.5 | 4982.7 | 0.998 | OK |
| 2026-04-10 | LS | OXIDE\_TH | 996.2 | 4982.5 | 0.998 | OK |
| 2026-04-13 | KV | OXIDE\_TH | 997.3 | 4986.1 | 0.998 | OK |
| 2026-04-14 | KV | OXIDE\_TH | 996.8 | 4987.8 | 0.998 | OK |
| 2026-04-15 | LS | OXIDE\_TH | 997.2 | 4988.7 | 0.998 | OK |
| 2026-04-16 | LS | OXIDE\_TH | 997 | 4988.1 | 0.998 | OK |
| 2026-04-17 | LS | OXIDE\_TH | 997.6 | 4988.7 | 0.997 | OK |
| 2026-04-20 | KV | OXIDE\_TH | 995.9 | 4976.9 | 0.998 | OK |
| 2026-04-21 | LS | OXIDE\_TH | 996.6 | 4982.7 | 0.998 | OK |
| 2026-04-22 | RR | OXIDE\_TH | 996.8 | 4986.4 | 0.997 | OK |
| 2026-04-23 | LS | OXIDE\_TH | 997 | 4987.5 | 0.999 | OK |
| 2026-04-24 | LS | OXIDE\_TH | 995.2 | 4987.8 | 0.998 | OK |
| 2026-04-27 | LS | OXIDE\_TH | 997.6 | 4978.9 | 0.998 | OK |
| 2026-04-28 | LS | OXIDE\_TH | 999.8 | 4989 | 0.998 | OK |
| 2026-04-29 | RR | OXIDE\_TH | 995.9 | 4988.6 | 0.998 | OK |
| 2026-04-30 | LS | OXIDE\_TH | 994.9 | 4980.9 | 0.998 | OK |

## monitor\_wafer\_receiving.xlsx

[Open the file](inputs/monitor_wafer_receiving.xlsx) · Excel workbook, 7 KB

**Sheet: Boxes**

| Monitor wafer receiving, 100 mm p-type (100) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Box | Received | Supplier | Grade | Our PO | Qty | Resistivity (ohm-cm) | Purchase limit, thickness (µm) | Incoming result | Cost each |
| 20 | 2026-02-09 | Summit Silicon | Prime test, new | PO-2611 | 25 | 1-20 | 500-550 | Accept | 14.5 |
| 21 | 2026-03-16 | Summit Silicon | Prime test, new | PO-2619 | 25 | 1-20 | 500-550 | Accept | 14.5 |
| 22 | 2026-03-16 | Summit Silicon | Prime test, new | PO-2619 | 25 | 1-20 | 500-550 | Accept | 14.5 |
| 23 | 2026-04-08 | Great Lakes Reclaim | Reclaim, stripped and repolished | PO-2627 | 25 | 1-20 | 475-550 | Accept | 6.25 |
| 24 | 2026-04-08 | Great Lakes Reclaim | Reclaim, stripped and repolished | PO-2627 | 25 | 1-20 | 475-550 | Accept | 6.25 |

**Sheet: Thickness**

| Incoming centre thickness, capacitance gauge (µm). Wafer no. = second part of scribe (box-wafer) |   |   |   |   |   |
|---|---|---|---|---|---|
| Wafer no. | Box 20 | Box 21 | Box 22 | Box 23 | Box 24 |
| 1 | 528.1 | 527.3 | 525.1 | 508.7 | 502.4 |
| 2 | 524.9 | 524.1 | 527.4 | 498.5 | 496.8 |
| 3 | 526.8 | 519.3 | 525.8 | 506.6 | 498.3 |
| 4 | 526.9 | 527.8 | 526.7 | 502.9 | 497.7 |
| 5 | 527.7 | 522.3 | 527.8 | 498.9 | 494.9 |
| 6 | 527.5 | 526.4 | 526.3 | 501.8 | 498.9 |
| 7 | 524.8 | 524.9 | 523.4 | 502.6 | 505.8 |
| 8 | 527.2 | 524.5 | 524.7 | 496.9 | 499.4 |
| 9 | 529.2 | 527.2 | 524.1 | 504.1 | 499.9 |
| 10 | 528.2 | 526 | 523.7 | 500.4 | 496.5 |
| 11 | 523.4 | 521.4 | 528.1 | 502.9 | 499.1 |
| 12 | 523.5 | 524.4 | 526.9 | 503.6 | 494.1 |
| 13 | 524 | 526.2 | 527 | 501.4 | 497.2 |
| 14 | 525.6 | 526.1 | 526.1 | 503.7 | 494.4 |
| 15 | 525.3 | 523.9 | 524.3 | 504.8 | 499.9 |
| 16 | 523.6 | 526.1 | 526.9 | 501 | 495.6 |
| 17 | 526.7 | 523 | 528.3 | 503.7 | 493.5 |
| 18 | 526.8 | 525.4 | 524.9 | 502.9 | 496.6 |
| 19 | 524.3 | 522.8 | 526.9 | 508.1 | 498.2 |
| 20 | 526.4 | 527.5 | 526.3 | 503.9 | 498.3 |
| 21 | 526.8 | 528.7 | 524.8 | 504.1 | 501.3 |
| 22 | 524.2 | 523.5 | 523.9 | 498.6 | 495 |
| 23 | 523.2 | 524.7 | 524.1 | 503 | 501.7 |
| 24 | 524.4 | 524.8 | 527.8 | 507.3 | 501.1 |
| 25 | 525.2 | 527.3 | 527.9 | 506.5 | 496.2 |

## reflectometer\_T3\_2026-04.csv

[Open the file](inputs/reflectometer_T3_2026-04.csv) · CSV table, 58 KB

| timestamp | operator | sample\_id | scribe | film\_file | site | x\_mm | y\_mm | thickness\_A | gof |
|---|---|---|---|---|---|---|---|---|---|
| 2026-04-01 10:46:06 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 1 | 0 | 0 | 5139.4 | 0.994 |
| 2026-04-01 10:46:14 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 2 | 20 | 0 | 5151.2 | 0.995 |
| 2026-04-01 10:46:22 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 3 | 0 | 20 | 5149.2 | 0.996 |
| 2026-04-01 10:46:30 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 4 | -20 | 0 | 5150.6 | 0.996 |
| 2026-04-01 10:46:36 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 5 | 0 | -20 | 5152.9 | 0.996 |
| 2026-04-01 10:46:41 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 6 | 42 | 0 | 5103.7 | 0.998 |
| 2026-04-01 10:46:49 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 7 | 0 | 42 | 5111.4 | 0.995 |
| 2026-04-01 10:46:56 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 8 | -42 | 0 | 5096.5 | 0.993 |
| 2026-04-01 10:47:04 | LS | T3-26-071-L | 21-01 | NITRIDE\_LSN | 9 | 0 | -42 | 5110.7 | 0.994 |
| 2026-04-01 10:48:32 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 1 | 0 | 0 | 5028.2 | 0.995 |
| 2026-04-01 10:48:39 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 2 | 20 | 0 | 5051.1 | 0.998 |
| 2026-04-01 10:48:47 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 3 | 0 | 20 | 5043.0 | 0.997 |
| 2026-04-01 10:48:53 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 4 | -20 | 0 | 5045.3 | 0.994 |
| 2026-04-01 10:49:01 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 5 | 0 | -20 | 5040.7 | 0.997 |
| 2026-04-01 10:49:09 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 6 | 42 | 0 | 5000.8 | 0.996 |
| 2026-04-01 10:49:16 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 7 | 0 | 42 | 4998.2 | 0.993 |
| 2026-04-01 10:49:21 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 8 | -42 | 0 | 4999.5 | 0.998 |
| 2026-04-01 10:49:29 | LS | T3-26-071-C | 21-02 | NITRIDE\_LSN | 9 | 0 | -42 | 5009.4 | 0.995 |
| 2026-04-01 10:50:43 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 1 | 0 | 0 | 4932.8 | 0.994 |
| 2026-04-01 10:50:49 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 2 | 20 | 0 | 4952.6 | 0.997 |
| 2026-04-01 10:50:55 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 3 | 0 | 20 | 4958.6 | 0.998 |
| 2026-04-01 10:51:02 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 4 | -20 | 0 | 4957.2 | 0.993 |
| 2026-04-01 10:51:09 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 5 | 0 | -20 | 4954.3 | 0.996 |
| 2026-04-01 10:51:17 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 6 | 42 | 0 | 4894.9 | 0.996 |
| 2026-04-01 10:51:22 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 7 | 0 | 42 | 4900.6 | 0.996 |
| 2026-04-01 10:51:28 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 8 | -42 | 0 | 4900.7 | 0.995 |
| 2026-04-01 10:51:35 | LS | T3-26-071-S | 21-03 | NITRIDE\_LSN | 9 | 0 | -42 | 4905.2 | 0.997 |
| 2026-04-01 17:30:36 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 1 | 0 | 0 | 1537.1 | 0.997 |
| 2026-04-01 17:30:43 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 2 | 20 | 0 | 1543.9 | 0.994 |
| 2026-04-01 17:30:48 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 3 | 0 | 20 | 1543.0 | 0.999 |
| 2026-04-01 17:30:56 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 4 | -20 | 0 | 1544.4 | 0.997 |
| 2026-04-01 17:31:02 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 5 | 0 | -20 | 1543.3 | 0.997 |
| 2026-04-01 17:31:07 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 6 | 42 | 0 | 1524.3 | 0.994 |
| 2026-04-01 17:31:12 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 7 | 0 | 42 | 1528.2 | 0.997 |
| 2026-04-01 17:31:19 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 8 | -42 | 0 | 1526.9 | 0.995 |
| 2026-04-01 17:31:25 | LS | T3-26-072-L | 21-04 | NITRIDE\_STD | 9 | 0 | -42 | 1527.6 | 0.995 |
| 2026-04-01 17:32:24 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 1 | 0 | 0 | 1511.2 | 0.994 |
| 2026-04-01 17:32:29 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 2 | 20 | 0 | 1516.8 | 0.996 |
| 2026-04-01 17:32:36 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 3 | 0 | 20 | 1515.6 | 0.996 |
| 2026-04-01 17:32:43 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 4 | -20 | 0 | 1518.8 | 0.994 |
| 2026-04-01 17:32:51 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 5 | 0 | -20 | 1514.7 | 0.996 |
| 2026-04-01 17:32:57 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 6 | 42 | 0 | 1497.5 | 0.995 |
| 2026-04-01 17:33:02 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 7 | 0 | 42 | 1502.0 | 0.999 |
| 2026-04-01 17:33:08 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 8 | -42 | 0 | 1497.8 | 0.998 |
| 2026-04-01 17:33:15 | LS | T3-26-072-C | 21-05 | NITRIDE\_STD | 9 | 0 | -42 | 1500.0 | 0.995 |
| 2026-04-01 17:34:47 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 1 | 0 | 0 | 1479.5 | 0.993 |
| 2026-04-01 17:34:54 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 2 | 20 | 0 | 1486.7 | 0.998 |
| 2026-04-01 17:34:59 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 3 | 0 | 20 | 1484.4 | 0.995 |
| 2026-04-01 17:35:07 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 4 | -20 | 0 | 1487.5 | 0.999 |
| 2026-04-01 17:35:15 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 5 | 0 | -20 | 1486.3 | 0.995 |
| 2026-04-01 17:35:23 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 6 | 42 | 0 | 1467.8 | 0.997 |
| 2026-04-01 17:35:28 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 7 | 0 | 42 | 1470.4 | 0.994 |
| 2026-04-01 17:35:35 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 8 | -42 | 0 | 1468.1 | 0.994 |
| 2026-04-01 17:35:40 | LS | T3-26-072-S | 21-06 | NITRIDE\_STD | 9 | 0 | -42 | 1472.3 | 0.996 |
| 2026-04-02 10:05:24 | LS | T3-26-073-L | 21-07 | NITRIDE\_LSN | 1 | 0 | 0 | 2019.9 | 0.994 |
| 2026-04-02 10:05:31 | LS | T3-26-073-L | 21-07 | NITRIDE\_LSN | 2 | 20 | 0 | 2026.9 | 0.998 |
| 2026-04-02 10:05:36 | LS | T3-26-073-L | 21-07 | NITRIDE\_LSN | 3 | 0 | 20 | 2026.0 | 0.995 |
| 2026-04-02 10:05:41 | LS | T3-26-073-L | 21-07 | NITRIDE\_LSN | 4 | -20 | 0 | 2028.2 | 0.996 |
| 2026-04-02 10:05:49 | LS | T3-26-073-L | 21-07 | NITRIDE\_LSN | 5 | 0 | -20 | 2026.0 | 0.994 |

… (733 more rows in the original file)
