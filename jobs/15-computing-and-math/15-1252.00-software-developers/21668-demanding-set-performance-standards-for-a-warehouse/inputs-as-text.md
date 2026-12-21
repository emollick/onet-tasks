# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-02-05\_Lewis\_what\_the\_floor\_needs.eml

[Open the file](inputs/2026-02-05_Lewis_what_the_floor_needs.eml) · email, 2 KB

```
From: Keoni Lewis <klewis@loyalhannadrug.com>
To: Yuki Vandenberg <yvandenberg@loyalhannadrug.com>
Cc: Christina Matthews <cmatthews@loyalhannadrug.com>, Pedro Sanders <psanders@loyalhannadrug.com>, Virginia Alexander <valexander@loyalhannadrug.com>
Date: Thu, 05 Feb 2026 16:42:00 -0500
Subject: RE: what the floor needs from Switchback in May

Yuki,

You asked for numbers. Here they are.

Size it on the busiest night in Pedro's book plus Laurel Summit's peak night, both landing on the same Monday. Don't put growth on top. We reissue every January.

First tote is at tunnel 1 at 21:00. The last one has to be past tunnel 1 by 01:10 or it doesn't make the 01:30 trucks. On 5 January we ran to 01:27 and two trucks left without full loads.

Plan on 90% of windows filled with fresh totes over the night while the belts are moving. That is what we really get. It already has the loop totes and the catch-up after stops in it, so don't take them off again.

Keep 12 minutes of the night for jams, pull cords and drive faults. We use it on a busy night. That's mine. It doesn't include anything Switchback causes.

No more than 5 totes in 1,000 go round the loop on any night, whatever the reason. Past that the night shift is pulling people off packing to babysit it.

First wave has to be on the handhelds by 20:55, or tunnel 1 has nothing in front of it at 21:00. Pickers will go from 85 to 96 on a peak night in May. The labor standard is 8.6 seconds a line, and 1.2 of that is waiting on Switchback. A line is three scans: bin, item, tote. They're paid on that standard, so if it runs over on average I hear about it by the end of the week.

Line speed is 480. We bought the drives for it, it gets us done with time in hand, and the November load test came in under 60 ms, so I don't see a reason to go slower.

Keoni


On Wed, Feb 4, 2026 at 8:17 AM Yuki Vandenberg wrote:
> Keoni, I'm redoing PS-009 for the May changes. What does the floor
> need? Volumes, finish time, how many totes can go round the loop,
> picker numbers, line speed.
```

## 2026-02-09\_Fowler\_reply\_timer\_and\_speed.eml

[Open the file](inputs/2026-02-09_Fowler_reply_timer_and_speed.eml) · email, 1 KB

```
From: Josiah Fowler <jfowler@brodheadconveyor.com>
To: Yuki Vandenberg <yvandenberg@loyalhannadrug.com>
Cc: Virginia Alexander <valexander@loyalhannadrug.com>, Keoni Lewis <klewis@loyalhannadrug.com>
Date: Mon, 09 Feb 2026 10:26:00 -0500
Subject: 2417 - open items 14 and 15, reply timer and speed

Yuki,

Two items I need from Loyalhanna by Friday, February 27: the speed preset and the reply timer. After that the PLC program is frozen for factory acceptance on March 17, and a change costs us a fresh validation.

Keoni tells me 480. At 480 with your 24 in. design tote, Tunnel 3 is the tight one and comes out at 236 ms, so I have 235 penciled in for the timer. If you're happy with that, just confirm.

If you want more room at Tunnel 3, we can set it 2 ft further upstream. It isn't hung yet, so it's a bracket change: $31,400, five weeks from your order, and it would still make the April 11 install. That puts Tunnel 3 above 400 ms at 480. Price is good through the end of February.

Regards,
Josiah Fowler
Project Engineer
Brodhead Conveyor & Controls, Inc.
Ambridge, PA
```

## BCC-2417-FS-01\_r4\_controls\_spec.pdf

[Open the file](inputs/BCC-2417-FS-01_r4_controls_spec.pdf) · PDF, 14 KB

```
--- page 1 of 6 ---
BCC-2417-FS-01  rev 4  30 Jan 2026
Page 1
Brodhead Conveyor & Controls, Inc.
Ambridge, Pennsylvania
Controls Functional Specification
Line 2 modification: Tunnel 3, second strapper, line speed increase
Document
BCC-2417-FS-01
Customer
Loyalhanna Drug Company, Neville Island distribution center, Pittsburgh, PA
Revision
4, issued 30 January 2026
Prepared by
Josiah Fowler, project engineer
Customer review
Virginia Alexander, controls engineer
Read with
Drawing BCC-2417-M101 rev 3
Rev
Date
Change
1
12 Sep 2025
First issue for quotation
2
31 Oct 2025
Tunnel 3 and strapper 2 added; pusher selected for D3
3
19 Dec 2025
Unassigned-tote handling rewritten after site meeting; loop stop added
4
30 Jan 2026
Speed presets validated; guarantees agreed; section 12 updated

--- page 2 of 6 ---
BCC-2417-FS-01  rev 4  30 Jan 2026
Page 2
1 Scope
1.1  This specification covers the controls for Line 2 after the 2026 modification. The line runs from the release
gate, past four scan tunnels, to the fourteen shipping lanes and the recirculation loop. It does not cover Line 1,
the pick modules or the returns line.
1.2  The line controller (the PLC) tracks totes and fires diverts. It does not decide where a tote goes. At each
tunnel it asks Switchback, the customer's routing software, and acts on the answer.
1.3  The modification adds Tunnel 3 and divert D3 ahead of the new second strapper. Tunnels 1, 2 and 4 and
their diverts stay on their present supports, which are welded to the mezzanine steel and are not part of this
contract.
2 Path of a tote
2.1  Every tote passes all four tunnels in order. Totes diverted at D1 (check-weigh rejects), D2 (audit and
controlled-substance cage) and D3 (strapper 2) come back to the main line before the next tunnel.
Tunnel
Question asked
Divert
If the answer is yes
T1
Weight and contents agree?
D1 first divert after T1
No: to check bench and back
T2
Audit or cage tote?
D2
To audit or cage, then back
T3 (new)
Which strapper?
D3
To strapper 2, then merge
T4
Which shipping lane?
D4, first of fourteen
Lane S01 to S14
2.2  A tote that gets no answer at any one tunnel is marked unassigned. No further requests are made for it on
that trip. It runs to the end of the line, goes round the loop and starts again at T1 as if new.
2.3  No-reads are handled the same way, except that no request is sent at all.
3 Totes and cartons
3.1  The design tote is the customer's standard blue tote, 24 in. long by 16 in. wide by 12 in. high. Items travel
lengthwise.
3.2  The line will carry any lidded tote or carton up to 32 in. long, 18 in. wide, 16 in. high and 50 lb. Tracking
does not depend on item length.
3.3  Labels may be on either long side or on the trailing end. The scanner therefore holds its read open until the
whole item has gone by.
4 Line speed and release
4.1  The whole of Line 2, from release gate to last lane, runs at one speed. There are four validated presets:
350, 400, 440 and 480 ft/min. The line runs at 350 today. Divert timing has been proven at each preset.
Intermediate speeds would need re-timing and a fresh validation and are not offered for May.
4.2  Totes are released into tracking windows 6 ft long, one item to a window. Window length does not change
with speed or with item length.
4.3  The release gate fills a window whenever an item is waiting. After a stop of any length the queue upstream
is released into every window until it clears.
4.4  Speed is held closed-loop. Any speed error is inside the tracking figure in 6.2.

--- page 3 of 6 ---
BCC-2417-FS-01  rev 4  30 Jan 2026
Page 3
5 Tunnels and diverts
5.1  Each tunnel has a photo-eye (PE) on its downstream face. PE and divert stations are on drawing
BCC-2417-M101. Divert stations are given to the upstream edge of the divert.
5.2  A divert must be fully at its set position before the leading edge of the item reaches the upstream edge of
the divert. The PLC issues the fire command in the same task cycle in which it takes in the answer.
Divert
Type
Command to fully set,
maximum
Return,
maximum
D1
Pneumatic pusher, 30 in.
380 ms
420 ms
D2
Pop-up wheel transfer
250 ms
250 ms
D3
Pneumatic pusher, 36 in.
380 ms
440 ms
D4 and lanes S02 to S14
Swing arm, electric
420 ms
420 ms
5.3  Times in the table are at 80 psi plant air and 50 lb load, and already include solenoid and drive response.
5.4  Diverts are interlocked so that a return stroke cannot overlap the next window at any preset.
6 Tracking
6.1  Items are tracked by encoder from the PE. The scan record closes, and the request to Switchback is built,
when the trailing edge of the item clears the PE.
6.2  Tracked position is good to plus or minus 3 in. at every preset.
6.3  Tracking is re-zeroed at each PE, so errors do not build up along the line.
7 Exchange with Switchback
7.1  The PLC holds one persistent TCP connection to the Switchback service address. Telegram formats are in
Appendix A.
7.2  The communications task runs every 20 ms. A request built between cycles leaves on the next cycle. An
answer that lands between cycles is taken in on the next cycle.
7.3  For each exchange the PLC stamps the moment the request leaves its Ethernet port and the moment the
answer arrives at the port. Both stamps are from the PLC clock and are kept in the exchange history for 45
days.
7.4  The reply timer starts when the request leaves the port. If it runs out, the exchange is closed with code 7,
the tote is marked unassigned and a later answer is thrown away. There is no second request.
7.5  The reply timer is a single value for the whole line. It is 450 ms today. The value for the modified line is to
be supplied by the customer (see section 12).
7.6  The PLC does not check position again when an answer comes in. Any answer inside the reply timer fires
the divert. If the timer is set longer than a tunnel can stand, the divert will stroke into the side of the item. This is
a jam and may be an injury hazard at D1 and D3.
7.7  If five requests in a row get no answer the PLC declares a communications fault and stops the line.

--- page 4 of 6 ---
BCC-2417-FS-01  rev 4  30 Jan 2026
Page 4
8 Recirculation loop
8.1  Unassigned items, no-reads, side-slips and items for a full lane go round the loop. The loop belt runs at its
own fixed speed. A trip takes about four minutes whatever the line speed.
8.2  The loop holds 24 items. When the twenty-fourth enters, the loop merge locks and Line 2 stops (code
LOOP FULL) until the loop is cleared by hand.
8.3  Items coming off the loop take the next empty window at T1.
9 Stops and restarts
Stop
Cause
Restart
JAM
Jam photo-eye or side-slip
Clear, reset at panel
ESTOP
Pull cord or button
Reset at the device, then panel
DRIVE
VFD or photo-eye fault
Reset at panel
LOOP FULL
24 items in the loop
Clear by hand, walk-down, reset
COMMS
Five unanswered requests in a row
Service answering, then walk-down and reset
9.1  After a LOOP FULL or COMMS stop the line must be walked before it is restarted. Allow 2 min 30 s from
the moment the cause is cleared to belts running.
9.2  The PLC tests the Switchback connection once a second during a COMMS stop and lights the panel when
it answers.
10 Guarantees
10.1  Brodhead guarantees that no-reads, side-slips and full lanes taken together will send not more than 3
totes in every 1,000 round the loop, counted per tote over a full night, at any validated preset.
10.2  Brodhead guarantees mechanical availability of 99.5 percent over the 20-night acceptance period, jams
caused by damaged totes excepted.
10.3  Brodhead gives no guarantee for totes sent round the loop because Switchback did not answer in time.
11 Factory and site tests
Event
Date
Place
Reply timer and speed preset frozen
Fri 27 Feb 2026
-
Factory acceptance, PLC against simulator
Tue 17 Mar 2026
Ambridge
Tunnel 3 and strapper 2 set in place
Sat 11 Apr 2026
Neville Island
Site acceptance, Switchback connected
Fri 24 to Sun 26 Apr 2026
Neville Island
First production night
Mon 4 May 2026
Neville Island
11.1  During site acceptance the customer may run Line 2 empty or with test totes for up to 12 hours a day.
Brodhead's simulator can play the PLC side of the exchange at any rate and on any of the four tunnels from a
cabinet on the controls network.

--- page 5 of 6 ---
BCC-2417-FS-01  rev 4  30 Jan 2026
Page 5
12 Open items
No.
Item
With
Due
7
Strapper 2 air drop size
Brodhead
Closed
11
Lane S09 full-lane sensor position
V. Alexander
20 Feb
14
Line speed preset for May
Loyalhanna
27 Feb
15
Reply timer for modified line
Loyalhanna
27 Feb
16
Spare encoder for T3
Brodhead
13 Mar

--- page 6 of 6 ---
BCC-2417-FS-01  rev 4  30 Jan 2026
Page 6
Appendix A Telegrams
Fixed-length ASCII, 64 bytes, STX/ETX framed. One request, one answer.
Field
Bytes
Request
Answer
Sequence
6
000001 to 999999, rolls over
Copied from request
Tote
9
LD and seven digits, or carton number
Copied from request
Tunnel
2
T1 to T4
Copied from request
Answer
4
Blank
PASS, REJ, AUD, CAGE, STR2, S01 to
S14
Code
1
0
0 good; 3 tote not known; 7 set by PLC
when the timer runs out
Spare
42
Blank
Blank
Appendix B Panel settings, Line 2
Tag
Setting
Today
From 4 May 2026
LN2_SPD
Line speed preset, ft/min
350
Open item 14
LN2_RTMR
Reply timer, ms
450
Open item 15
LN2_WIN
Window length, ft
6.0
6.0
LN2_CFLT
Unanswered requests to COMMS stop
5
5
LN2_LPMAX
Loop capacity, items
24
24
LN2_CYC
Communications task cycle, ms
20
20
LN2_TOL
Tracking tolerance, in.
3
3
End of specification.
```

## BCC-2417-M101\_r3\_line2\_layout.pdf

[Open the file](inputs/BCC-2417-M101_r3_line2_layout.pdf) · PDF, 5 KB

```
RELEASE
GATE 0.00
>>
>>
>>
T1
T2
T3
T4
PE-T1   STA 14.00
PE-T2   STA 61.40
PE-T3   STA 104.00
PE-T4   STA 171.25
D1  PUSHER   STA 23.25
D2  POP-UP   STA 68.05
D3  PUSHER   STA 111.50
D4 / S01  SWING ARM   STA 179.25
S01
S02
S03
S04
S05
S06
S07
S08
S09
S10
S11
S12
S13
S14
SHIPPING LANES S01 TO S14, 5.00 FT CENTERS
CHECK BENCH
RETURNS STA 48.00
AUDIT / CAGE
RETURNS STA 95.50
STRAPPER 2 (NEW)
MERGES STA 150.00
STRAPPER 1
RECIRCULATION LOOP   24 ITEMS   FIXED SPEED   RETURNS TO LINE 2 AHEAD OF T1
NOTES
1. STATIONS ARE IN DECIMAL FEET ALONG THE BELT FROM THE RELEASE GATE.
2. PE STATIONS ARE TO THE BEAM. DIVERT STATIONS ARE TO THE UPSTREAM EDGE OF THE DIVERT.
3. STATIONS CHECKED ON SITE BY TAPE 14 JAN 2026 (J. FOWLER, V. ALEXANDER), EXCEPT T3 AND D3, WHICH ARE AS DESIGNED.
4. T1, T2, T4 AND THEIR DIVERTS ARE EXISTING AND STAY WHERE THEY ARE. T3, D3 AND STRAPPER 2 ARE NEW.
5. LINE 2 IS DRAWN TO SCALE ALONG THE BELT ONLY. DO NOT SCALE; USE STATIONS.
6. LINE SPEED AND DIVERT TIMES: SEE BCC-2417-FS-01.
BRODHEAD CONVEYOR & CONTROLS, INC.
AMBRIDGE, PA
LOYALHANNA DRUG COMPANY - NEVILLE ISLAND DC
LINE 2 LAYOUT, AS MODIFIED 2026
DWG BCC-2417-M101     REV 3     SHEET 1 OF 1
DRAWN JF     CHECKED VA     DATE 22 JAN 2026
LINE 2 - PLAN
RELEASE GATE TO LANE S14, WITH SCAN TUNNELS, DIVERTS AND RECIRCULATION LOOP
REVISIONS
1   31 OCT 2025   T3, D3, STRAPPER 2 ADDED
2   19 DEC 2025   LOOP RETURN MOVED AHEAD OF T1
3   22 JAN 2026   STATIONS CORRECTED TO SITE TAPE
```

## LD-2026-014\_Schedule\_B\_service\_levels.docx

[Open the file](inputs/LD-2026-014_Schedule_B_service_levels.docx) · Word document, 38 KB

to Supply Agreement LD-2026-014 between Loyalhanna Drug Company ("Distributor") and Laurel Summit Health Alliance ("Customer"), effective 4 May 2026.

##### B1 Ordering

B1.1 Customer sends orders as ANSI X12 850 purchase orders to Distributor's electronic mailbox. An order is received when the mailbox time-stamps it.

B1.2 Distributor returns an X12 855 purchase order acknowledgment, stating for each line the quantity that will ship, within ten (10) minutes of receipt. Distributor will meet this for at least 99% of Customer's orders in each calendar month.

B1.3 The order cut-off is 8:30 p.m. Eastern, Sunday to Thursday. Orders received by the cut-off ship the same night. Customer expects about one third of its orders to arrive in the last twenty minutes before the cut-off.

B1.4 Schedule II orders are placed through a separate channel and are outside this Schedule.

##### B2 Availability of ordering

B2.1 The Ordering Service is available in any minute in which an order placed in the mailbox would be received, checked and acknowledged under B1.2. Distributor will keep the Ordering Service available for at least 99.5% of the minutes in each calendar month.

B2.2 Scheduled maintenance does not count against B2.1 if Customer has five (5) business days' notice and the work is done between 4:00 a.m. and 8:00 a.m. Eastern.

B2.3 An outage in a service that Distributor buys from others counts as an outage of the Ordering Service.

##### B3 Volume

B3.1 Customer's forecast for a peak night, normally a Monday, is 2,240 items, of which about 900 are Cold-Chain Shippers and the balance standard totes. Distributor will plan capacity for the peak-night forecast in addition to its existing business.

B3.2 Customer will give sixty (60) days' notice of any increase above 10%.

##### B4 Cold-Chain Shippers

B4.1 Refrigerated lines are packed by Distributor in the Customer's qualified shipper, part LS-28Q, outside dimensions 28 in. long, 16 in. wide, 15 in. high, loaded weight not over 38 lb.

B4.2 The shipper is qualified as a closed unit. It will not be over-packed, re-packed or placed inside another tote.

B4.3 Cold-Chain Shippers travel and are sorted with the rest of the same order, so that a site's order arrives on one truck. Distributor will not hold them back for a separate run.

##### B5 Delivery

B5.1 First delivery at each Customer site is by 6:00 a.m. The first truck for Customer's sites leaves Neville Island at 1:30 a.m.

B5.2 An order line that misses its truck is a late line. Distributor will keep late lines below 0.3% in each calendar month.

##### B6 Service credits

B6.1 For each calendar month in which B1.2, B2.1 or B5.2 is missed, Distributor credits 2% of that month's distribution fee for each level missed, to a limit of 5%.

B6.2 Three months of missed levels in any six is a material breach.

##### B7 Reporting

B7.1 Distributor reports results by the tenth business day of the next month, from its own system records, and keeps the records for two years.

[TABLE]

## PS-009\_revB\_Switchback\_performance\_standard.docx

[Open the file](inputs/PS-009_revB_Switchback_performance_standard.docx) · Word document, 38 KB

| **Revision** | **B**                                                                                |
|--------------|--------------------------------------------------------------------------------------|
| Issued       | 14 June 2021                                                                         |
| System       | Switchback 2 (tote routing, pick confirm, wave planning, order acknowledgment)       |
| Written by   | Yuki Vandenberg, Software                                                            |
| Approved by  | Christina Matthews, VP Information Technology; Keoni Lewis, Director of Distribution |

#### 1 What needs deciding

Nothing open at this revision.

#### 2 Purpose and reach

This standard sets the performance Switchback is held to in production at Neville Island. A release that does not meet it does not go live. An incident that breaks it is reviewed within five working days. It covers Line 2 and the pick modules. It does not cover the ERP, the returns line or the customer portal.

#### 3 Operating conditions

Line 2 at 350 ft/min with three scan tunnels. Standard totes. Sunday to Thursday nights. Design volume 3,000 totes an hour.

#### 4 Requirements

| **ID** | **Requirement**       | **Limit**                                 | **Measured at**       | **Owner**      |
|--------|-----------------------|-------------------------------------------|-----------------------|----------------|
| SW-1   | Divert reply time     | Average 100 ms or less, by calendar month | Switchback ops board  | Software       |
| SW-2   | Handheld pick confirm | Acceptable to users                       | Night shift feedback  | Software       |
| SW-3   | Wave planning         | Complete before the shift starts          | Planner log           | Software       |
| SW-4   | Order acknowledgment  | Same evening                              | EDI log               | Software       |
| SW-5   | Throughput            | 3,000 totes an hour                       | Nightly volume report | Software       |
| SW-6   | Availability          | 99.9% by calendar month                   | Ops board uptime      | Infrastructure |

#### 5 Basis for each limit

SW-1 was set from the average seen in the 2021 trial (61 ms) with room added. SW-5 was the busiest hour of 2020 rounded up. SW-6 matches the figure used for the ERP. Others were agreed in review.

#### 6 How each requirement is proved

Load test on stage before each major release. Ops board figures are reviewed monthly by Software and Infrastructure.

#### 7 Revision history

| **Rev** | **Date**    | **By**        | **Change**                               |
|---------|-------------|---------------|------------------------------------------|
| A       | 3 Feb 2020  | Y. Vandenberg | First issue, Switchback 1                |
| B       | 14 Jun 2021 | Y. Vandenberg | Switchback 2; order acknowledgment added |

## dashboard\_divert\_2026-01-05.csv

[Open the file](inputs/dashboard_divert_2026-01-05.csv) · CSV table, 2 KB

| # Switchback ops board - panel "Divert reply time" |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # source: svc\_out minus svc\_in | all tunnels | 5-minute buckets |   |   |   |   |
| # exported 2026-02-06 09:14 EST |   |   |   |   |   |   |
| bucket\_start | replies | avg\_ms | p50\_ms | p95\_ms | p99\_ms | max\_ms |
| 2026-01-05 21:00 | 715 | 22.3 | 22 | 28 | 30 | 33 |
| 2026-01-05 21:05 | 771 | 22.2 | 22 | 28 | 29 | 31 |
| 2026-01-05 21:10 | 751 | 22.2 | 22 | 27 | 30 | 36 |
| 2026-01-05 21:15 | 802 | 22.3 | 22 | 28 | 31 | 39 |
| 2026-01-05 21:20 | 790 | 22.3 | 22 | 27 | 30 | 37 |
| 2026-01-05 21:25 | 752 | 22.3 | 22 | 28 | 30 | 34 |
| 2026-01-05 21:30 | 767 | 22.4 | 22 | 28 | 31 | 36 |
| 2026-01-05 21:35 | 795 | 22.3 | 22 | 27 | 31 | 34 |
| 2026-01-05 21:40 | 774 | 22.4 | 22 | 27 | 30 | 35 |
| 2026-01-05 21:45 | 533 | 22.3 | 22 | 28 | 30 | 33 |
| 2026-01-05 21:50 | 566 | 22.3 | 22 | 28 | 30 | 33 |
| 2026-01-05 21:55 | 766 | 22.2 | 22 | 28 | 29 | 36 |
| 2026-01-05 22:00 | 787 | 22.3 | 22 | 28 | 30 | 35 |
| 2026-01-05 22:05 | 787 | 22.3 | 22 | 28 | 30 | 32 |
| 2026-01-05 22:10 | 775 | 22.3 | 22 | 28 | 30 | 34 |
| 2026-01-05 22:15 | 753 | 22.3 | 22 | 28 | 30 | 32 |
| 2026-01-05 22:20 | 782 | 22.2 | 22 | 28 | 30 | 32 |
| 2026-01-05 22:25 | 795 | 22.4 | 22 | 28 | 31 | 33 |
| 2026-01-05 22:30 | 351 | 34.0 | 34 | 46 | 53 | 56 |
| 2026-01-05 22:35 | 772 | 22.4 | 22 | 28 | 31 | 35 |
| 2026-01-05 22:40 | 834 | 22.3 | 22 | 27 | 30 | 32 |
| 2026-01-05 22:45 | 765 | 22.1 | 22 | 27 | 29 | 32 |
| 2026-01-05 22:50 | 763 | 22.1 | 22 | 28 | 30 | 35 |
| 2026-01-05 22:55 | 793 | 22.4 | 22 | 28 | 31 | 34 |
| 2026-01-05 23:00 | 771 | 22.0 | 22 | 27 | 29 | 31 |
| 2026-01-05 23:05 | 760 | 22.3 | 22 | 28 | 30 | 34 |
| 2026-01-05 23:10 | 769 | 22.3 | 22 | 28 | 30 | 34 |
| 2026-01-05 23:15 | 784 | 22.3 | 22 | 28 | 30 | 37 |
| 2026-01-05 23:20 | 748 | 22.3 | 22 | 28 | 31 | 35 |
| 2026-01-05 23:25 | 781 | 22.3 | 22 | 28 | 30 | 31 |
| 2026-01-05 23:30 | 798 | 22.0 | 22 | 27 | 29 | 33 |
| 2026-01-05 23:35 | 763 | 22.3 | 22 | 27 | 29 | 32 |
| 2026-01-05 23:40 | 194 | 22.1 | 22 | 27 | 29 | 31 |
| 2026-01-05 23:45 | 703 | 22.2 | 22 | 28 | 30 | 34 |
| 2026-01-05 23:50 | 791 | 22.2 | 22 | 27 | 29 | 34 |
| 2026-01-05 23:55 | 767 | 22.2 | 22 | 27 | 29 | 32 |
| 2026-01-06 00:00 | 310 | 33.9 | 34 | 48 | 52 | 65 |
| 2026-01-06 00:05 | 863 | 22.3 | 22 | 27 | 31 | 38 |
| 2026-01-06 00:10 | 793 | 22.4 | 22 | 28 | 30 | 32 |
| 2026-01-06 00:15 | 761 | 22.1 | 22 | 27 | 29 | 38 |
| 2026-01-06 00:20 | 762 | 22.3 | 22 | 28 | 30 | 35 |
| 2026-01-06 00:25 | 579 | 22.3 | 22 | 27 | 30 | 35 |
| 2026-01-06 00:30 | 394 | 22.1 | 22 | 27 | 29 | 32 |
| 2026-01-06 00:35 | 771 | 22.4 | 22 | 28 | 30 | 33 |
| 2026-01-06 00:40 | 758 | 22.3 | 22 | 27 | 31 | 35 |
| 2026-01-06 00:45 | 756 | 22.4 | 22 | 28 | 30 | 32 |
| 2026-01-06 00:50 | 779 | 22.4 | 22 | 28 | 31 | 36 |
| 2026-01-06 00:55 | 780 | 22.3 | 22 | 28 | 32 | 35 |
| 2026-01-06 01:00 | 783 | 22.2 | 22 | 28 | 30 | 33 |
| 2026-01-06 01:05 | 777 | 22.5 | 22 | 28 | 30 | 34 |
| 2026-01-06 01:10 | 770 | 22.3 | 22 | 28 | 30 | 35 |
| 2026-01-06 01:15 | 773 | 22.1 | 22 | 27 | 30 | 32 |
| 2026-01-06 01:20 | 798 | 22.3 | 22 | 27 | 29 | 32 |
| 2026-01-06 01:25 | 374 | 22.3 | 22 | 27 | 30 | 35 |
| 2026-01-06 01:30 | 1 | 19.0 | 19 | 19 | 19 | 19 |

## divert\_exchange\_2026-01-05.csv

[Open the file](inputs/divert_exchange_2026-01-05.csv) · CSV table, 2.9 MB

| seq | tote | tunnel | plc\_tx | svc\_in | svc\_out | plc\_rx | answer | exch |
|---|---|---|---|---|---|---|---|---|
| 1 | LD4471008 | T1 | 20:59:59.967 | 21:00:01.255 | 21:00:01.277 | 20:59:59.999 | PASS | 0 |
| 2 | LD4471009 | T1 | 21:00:02.079 | 21:00:03.367 | 21:00:03.386 | 21:00:02.107 | PASS | 0 |
| 3 | LD4471010 | T1 | 21:00:04.132 | 21:00:05.421 | 21:00:05.444 | 21:00:04.167 | PASS | 0 |
| 4 | LD4471011 | T1 | 21:00:05.164 | 21:00:06.452 | 21:00:06.475 | 21:00:05.197 | PASS | 0 |
| 5 | LD4471013 | T1 | 21:00:07.192 | 21:00:08.480 | 21:00:08.503 | 21:00:07.225 | PASS | 0 |
| 6 | LD4471008 | T2 | 21:00:08.121 | 21:00:09.412 | 21:00:09.437 | 21:00:08.161 | CAGE | 0 |
| 7 | LD4471014 | T1 | 21:00:08.241 | 21:00:09.530 | 21:00:09.549 | 21:00:08.271 | PASS | 0 |
| 8 | LD4471015 | T1 | 21:00:09.222 | 21:00:10.511 | 21:00:10.535 | 21:00:09.258 | PASS | 0 |
| 9 | LD4471009 | T2 | 21:00:10.207 | 21:00:11.496 | 21:00:11.521 | 21:00:10.245 | PASS | 0 |
| 10 | LD4471016 | T1 | 21:00:10.313 | 21:00:11.603 | 21:00:11.625 | 21:00:10.349 | PASS | 0 |
| 11 | LD4471010 | T2 | 21:00:12.219 | 21:00:13.510 | 21:00:13.535 | 21:00:12.256 | CAGE | 0 |
| 12 | LD4471017 | T1 | 21:00:12.365 | 21:00:13.654 | 21:00:13.679 | 21:00:12.401 | PASS | 0 |
| 13 | LD4471011 | T2 | 21:00:13.251 | 21:00:14.542 | 21:00:14.563 | 21:00:13.285 | PASS | 0 |
| 14 | LD4471019 | T1 | 21:00:13.380 | 21:00:14.668 | 21:00:14.690 | 21:00:13.412 | PASS | 0 |
| 15 | LD4471020 | T1 | 21:00:14.386 | 21:00:15.675 | 21:00:15.694 | 21:00:14.414 | PASS | 0 |
| 16 | LD4471013 | T2 | 21:00:15.333 | 21:00:16.623 | 21:00:16.641 | 21:00:15.362 | PASS | 0 |
| 17 | LD4471021 | T1 | 21:00:15.449 | 21:00:16.738 | 21:00:16.754 | 21:00:15.475 | PASS | 0 |
| 18 | LD4471014 | T2 | 21:00:16.362 | 21:00:17.652 | 21:00:17.673 | 21:00:16.395 | PASS | 0 |
| 19 | LD4471022 | T1 | 21:00:16.424 | 21:00:17.715 | 21:00:17.736 | 21:00:16.458 | PASS | 0 |
| 20 | LD4471015 | T2 | 21:00:17.365 | 21:00:18.657 | 21:00:18.680 | 21:00:17.404 | PASS | 0 |
| 21 | LD4471016 | T2 | 21:00:18.396 | 21:00:19.686 | 21:00:19.706 | 21:00:18.427 | PASS | 0 |
| 22 | LD4471024 | T1 | 21:00:18.531 | 21:00:19.822 | 21:00:19.842 | 21:00:18.565 | PASS | 0 |
| 23 | LD4471025 | T1 | 21:00:19.570 | 21:00:20.860 | 21:00:20.886 | 21:00:19.606 | PASS | 0 |
| 24 | LD4471017 | T2 | 21:00:20.518 | 21:00:21.808 | 21:00:21.826 | 21:00:20.549 | PASS | 0 |
| 25 | LD4471026 | T1 | 21:00:20.577 | 21:00:21.868 | 21:00:21.890 | 21:00:20.610 | PASS | 0 |
| 26 | LD4471019 | T2 | 21:00:21.479 | 21:00:22.770 | 21:00:22.792 | 21:00:21.514 | PASS | 0 |
| 27 | LD4471027 | T1 | 21:00:21.572 | 21:00:22.863 | 21:00:22.885 | 21:00:21.607 | PASS | 0 |
| 28 | LD4471020 | T2 | 21:00:22.508 | 21:00:23.797 | 21:00:23.820 | 21:00:22.540 | PASS | 0 |
| 29 | LD4471030 | T1 | 21:00:22.641 | 21:00:23.932 | 21:00:23.953 | 21:00:22.674 | PASS | 0 |
| 30 | LD4471021 | T2 | 21:00:23.585 | 21:00:24.875 | 21:00:24.896 | 21:00:23.618 | PASS | 0 |
| 31 | LD4471031 | T1 | 21:00:23.658 | 21:00:24.949 | 21:00:24.967 | 21:00:23.688 | PASS | 0 |
| 32 | LD4471022 | T2 | 21:00:24.554 | 21:00:25.841 | 21:00:25.861 | 21:00:24.581 | PASS | 0 |
| 33 | LD4471034 | T1 | 21:00:24.687 | 21:00:25.977 | 21:00:26.000 | 21:00:24.724 | PASS | 0 |
| 34 | LD4471024 | T2 | 21:00:26.651 | 21:00:27.939 | 21:00:27.955 | 21:00:26.675 | PASS | 0 |
| 35 | LD4471037 | T1 | 21:00:26.746 | 21:00:28.035 | 21:00:28.059 | 21:00:26.780 | PASS | 0 |
| 36 | LD4471008 | T4 | 21:00:26.934 | 21:00:28.223 | 21:00:28.246 | 21:00:26.967 | S03 | 0 |
| 37 | LD4471025 | T2 | 21:00:27.686 | 21:00:28.975 | 21:00:28.995 | 21:00:27.718 | PASS | 0 |
| 38 | LD4471026 | T2 | 21:00:28.681 | 21:00:29.970 | 21:00:29.993 | 21:00:28.715 | PASS | 0 |
| 39 | LD4471009 | T4 | 21:00:29.031 | 21:00:30.320 | 21:00:30.341 | 21:00:29.063 | S13 | 0 |
| 40 | LD4471027 | T2 | 21:00:29.772 | 21:00:31.062 | 21:00:31.084 | 21:00:29.804 | PASS | 0 |
| 41 | LD4471040 | T1 | 21:00:29.844 | 21:00:31.137 | 21:00:31.162 | 21:00:29.885 | PASS | 0 |
| 42 | LD4471030 | T2 | 21:00:30.753 | 21:00:32.043 | 21:00:32.063 | 21:00:30.784 | PASS | 0 |
| 43 | LD4471010 | T4 | 21:00:31.082 | 21:00:32.372 | 21:00:32.392 | 21:00:31.114 | S07 | 0 |
| 44 | LD4471031 | T2 | 21:00:31.769 | 21:00:33.057 | 21:00:33.079 | 21:00:31.800 | PASS | 0 |
| 45 | LD4471043 | T1 | 21:00:31.913 | 21:00:33.202 | 21:00:33.233 | 21:00:31.956 | PASS | 0 |
| 46 | LD4471011 | T4 | 21:00:32.124 | 21:00:33.413 | 21:00:33.434 | 21:00:32.155 | S01 | 0 |
| 47 | LD4471034 | T2 | 21:00:32.827 | 21:00:34.116 | 21:00:34.132 | 21:00:32.854 | PASS | 0 |
| 48 | LD4471046 | T1 | 21:00:32.937 | 21:00:34.226 | 21:00:34.250 | 21:00:32.970 | PASS | 0 |
| 49 | LD4471048 | T1 | 21:00:33.966 | 21:00:35.256 | 21:00:35.285 | 21:00:34.008 | PASS | 0 |
| 50 | LD4471013 | T4 | 21:00:34.129 | 21:00:35.421 | 21:00:35.444 | 21:00:34.165 | S14 | 0 |
| 51 | LD4471037 | T2 | 21:00:34.867 | 21:00:36.158 | 21:00:36.180 | 21:00:34.902 | PASS | 0 |
| 52 | LD4471050 | T1 | 21:00:34.991 | 21:00:36.281 | 21:00:36.301 | 21:00:35.021 | PASS | 0 |
| 53 | LD4471014 | T4 | 21:00:35.171 | 21:00:36.459 | 21:00:36.481 | 21:00:35.204 | S12 | 0 |
| 54 | LD4471015 | T4 | 21:00:36.208 | 21:00:37.498 | 21:00:37.518 | 21:00:36.242 | S04 | 0 |
| 55 | LD4471053 | T1 | 21:00:37.007 | 21:00:38.298 | 21:00:38.322 | 21:00:37.047 | PASS | 0 |
| 56 | LD4471016 | T4 | 21:00:37.253 | 21:00:38.544 | 21:00:38.573 | 21:00:37.296 | S11 | 0 |
| 57 | LD4471040 | T2 | 21:00:37.945 | 21:00:39.234 | 21:00:39.261 | 21:00:37.984 | PASS | 0 |
| 58 | LD4471055 | T1 | 21:00:38.090 | 21:00:39.380 | 21:00:39.398 | 21:00:38.119 | PASS | 0 |
| 59 | LD4471058 | T1 | 21:00:39.076 | 21:00:40.366 | 21:00:40.387 | 21:00:39.109 | PASS | 0 |

… (38,891 more rows in the original file)

## divert\_load.js

[Open the file](inputs/divert_load.js) · JavaScript code, 1 KB

```
// divert_load.js - Switchback divert reply load test
// run 2025-11-18 14:05 EST  |  stage, node A  |  wave planner off  |  k6 run on node A itself
//   k6 run --summary-export=loadtest_summary_2025-11-18.json divert_load.js
import http from 'k6/http';
import { check, sleep } from 'k6';
import { Trend } from 'k6/metrics';

const divert = new Trend('divert_ms', true);
const URL = 'http://127.0.0.1:8085/shim/divert';   // HTTP front on the telegram handler
const TUNNELS = ['T1', 'T2', 'T4'];

export const options = {
  scenarios: {
    divert: { executor: 'constant-vus', vus: 6, duration: '30m' },
  },
  thresholds: { divert_ms: ['p(99.95)<200'] },
  summaryTrendStats: ['avg', 'min', 'med', 'max', 'p(95)', 'p(99)', 'p(99.95)'],
};

export default function () {
  const body = JSON.stringify({
    tote: `LD${4000000 + Math.floor(Math.random() * 400000)}`,
    tunnel: TUNNELS[__ITER % 3],
  });
  const res = http.post(URL, body, {
    headers: { 'Content-Type': 'application/json' },
    timeout: '500ms',
  });
  const ok = check(res, { 'status is 200': (r) => r.status === 200 });
  if (ok) divert.add(res.timings.duration);   // failed calls have no useful time
  sleep(1);
}
```

## line2\_nights\_nov-jan.xlsx

[Open the file](inputs/line2_nights_nov-jan.xlsx) · Excel workbook, 22 KB

**Sheet: Nightly totes**

| Line 2 - fresh totes past tunnel 1 by clock hour, Sunday to Thursday nights |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Night of | Day | 21:00 | 22:00 | 23:00 | 00:00 | 01:00 | Total | Last tote in | First wave on handhelds |
| 2025-11-02 | Sun | 3058 | 2795 | 3052 | 2357 |   | 11262 | 00:45 | 20:49 |
| 2025-11-03 | Mon | 2891 | 2880 | 3079 | 2617 |   | 11467 | 00:49 | 20:49 |
| 2025-11-04 | Tue | 3073 | 3156 | 3157 | 1162 |   | 10548 | 00:22 | 20:48 |
| 2025-11-05 | Wed | 2961 | 2992 | 3173 | 658 |   | 9784 | 00:11 | 20:48 |
| 2025-11-06 | Thu | 3165 | 2803 | 2955 | 1238 |   | 10161 | 00:23 | 20:48 |
| 2025-11-09 | Sun | 3073 | 3026 | 3095 | 1705 |   | 10899 | 00:35 | 20:48 |
| 2025-11-10 | Mon | 3065 | 3115 | 2871 | 1670 |   | 10721 | 00:32 | 20:49 |
| 2025-11-11 | Tue | 2759 | 3162 | 2898 | 834 |   | 9653 | 00:16 | 20:47 |
| 2025-11-12 | Wed | 3190 | 3190 | 2843 | 891 |   | 10114 | 00:16 | 20:48 |
| 2025-11-13 | Thu | 3003 | 3093 | 2928 | 350 |   | 9374 | 00:06 | 20:47 |
| 2025-11-16 | Sun | 3173 | 3002 | 2728 | 2388 |   | 11291 | 00:43 | 20:50 |
| 2025-11-17 | Mon | 2831 | 3194 | 2888 | 2366 |   | 11279 | 00:45 | 20:49 |
| 2025-11-18 | Tue | 2952 | 3112 | 2882 | 1889 |   | 10835 | 00:36 | 20:49 |
| 2025-11-19 | Wed | 3024 | 2688 | 2882 | 1828 |   | 10422 | 00:34 | 20:48 |
| 2025-11-20 | Thu | 3049 | 2878 | 3029 | 1680 |   | 10636 | 00:32 | 20:48 |
| 2025-11-23 | Sun | 3044 | 2903 | 3032 | 1470 |   | 10449 | 00:27 | 20:49 |
| 2025-11-24 | Mon | 3030 | 2975 | 3187 | 2285 |   | 11477 | 00:42 | 20:49 |
| 2025-11-25 | Tue | 3158 | 2795 | 3080 | 1348 |   | 10381 | 00:25 | 20:49 |
| 2025-11-26 | Wed | 2938 | 3088 | 2866 | 1336 |   | 10228 | 00:25 | 20:48 |
| 2025-11-30 | Sun | 3059 | 2997 | 2973 | 2089 |   | 11118 | 00:40 | 20:49 |
| 2025-12-01 | Mon | 2857 | 2832 | 3116 | 2826 | 984 | 12615 | 01:19 | 20:50 |
| 2025-12-02 | Tue | 2977 | 3098 | 3039 | 1616 |   | 10730 | 00:32 | 20:49 |
| 2025-12-03 | Wed | 2665 | 2931 | 3085 | 414 |   | 9095 | 00:08 | 20:48 |
| 2025-12-04 | Thu | 2984 | 3052 | 2805 | 1496 |   | 10337 | 00:29 | 20:48 |
| 2025-12-07 | Sun | 3147 | 3181 | 3093 | 2604 |   | 12025 | 00:53 | 20:49 |
| 2025-12-08 | Mon | 2996 | 2995 | 3164 | 2385 |   | 11540 | 00:46 | 20:50 |
| 2025-12-09 | Tue | 2673 | 3070 | 2984 | 1952 |   | 10679 | 00:36 | 20:48 |
| 2025-12-10 | Wed | 2930 | 3077 | 2732 | 731 |   | 9470 | 00:14 | 20:47 |
| 2025-12-11 | Thu | 3063 | 2735 | 3069 | 1619 |   | 10486 | 00:30 | 20:48 |
| 2025-12-14 | Sun | 2892 | 3210 | 3203 | 1774 |   | 11079 | 00:33 | 20:48 |
| 2025-12-15 | Mon | 3062 | 3014 | 3089 | 2282 |   | 11447 | 00:51 | 20:49 |
| 2025-12-16 | Tue | 3189 | 2532 | 3130 | 1009 |   | 9860 | 00:18 | 20:48 |
| 2025-12-17 | Wed | 3133 | 3135 | 2695 | 1467 |   | 10430 | 00:28 | 20:48 |
| 2025-12-18 | Thu | 3104 | 2823 | 3124 | 974 |   | 10025 | 00:18 | 20:48 |
| 2025-12-21 | Sun | 3034 | 2611 | 3188 | 2613 |   | 11446 | 00:52 | 20:49 |
| 2025-12-22 | Mon | 3107 | 2639 | 3102 | 2386 |   | 11234 | 00:45 | 20:49 |
| 2025-12-23 | Tue | 3080 | 3107 | 3176 | 999 |   | 10362 | 00:19 | 20:48 |
| 2025-12-28 | Sun | 3018 | 3032 | 2978 | 3037 | 111 | 12176 | 01:02 | 20:50 |
| 2025-12-29 | Mon | 2951 | 3100 | 2929 | 2358 |   | 11338 | 00:47 | 20:49 |
| 2025-12-30 | Tue | 3095 | 3099 | 2886 | 915 |   | 9995 | 00:20 | 20:48 |
| 2026-01-04 | Sun | 3195 | 2833 | 3104 | 3018 | 136 | 12286 | 01:03 | 20:50 |
| 2026-01-05 | Mon | 2936 | 2966 | 2874 | 2753 | 1411 | 12940 | 01:27 | 20:51 |
| 2026-01-06 | Tue | 2802 | 3012 | 2972 | 728 |   | 9514 | 00:13 | 20:48 |
| 2026-01-07 | Wed | 2640 | 3103 | 3091 | 2234 |   | 11068 | 00:45 | 20:49 |
| 2026-01-08 | Thu | 2714 | 2905 | 3072 | 1912 |   | 10603 | 00:37 | 20:49 |
| 2026-01-11 | Sun | 3123 | 2848 | 3160 | 1320 |   | 10451 | 00:24 | 20:49 |
| 2026-01-12 | Mon | 3144 | 2966 | 2942 | 2779 |   | 11831 | 00:55 | 20:49 |
| 2026-01-13 | Tue | 3168 | 2977 | 2930 | 1312 |   | 10387 | 00:22 | 20:48 |
| 2026-01-14 | Wed | 3047 | 2871 | 2894 | 632 |   | 9444 | 00:11 | 20:48 |
| 2026-01-15 | Thu | 2930 | 2938 | 2845 | 1077 |   | 9790 | 00:20 | 20:48 |
| 2026-01-18 | Sun | 2788 | 3223 | 2988 | 1642 |   | 10641 | 00:31 | 20:49 |
| 2026-01-19 | Mon | 3073 | 2839 | 3073 | 2646 |   | 11631 | 00:55 | 20:49 |
| 2026-01-20 | Tue | 3168 | 3030 | 3053 | 362 |   | 9613 | 00:05 | 20:47 |
| 2026-01-21 | Wed | 3152 | 2835 | 2800 | 815 |   | 9602 | 00:16 | 20:48 |
| 2026-01-22 | Thu | 3116 | 2982 | 2982 | 612 |   | 9692 | 00:12 | 20:48 |
| 2026-01-25 | Sun | 3174 | 3020 | 3167 | 1757 |   | 11118 | 00:36 | 20:49 |
| 2026-01-26 | Mon | 2863 | 3072 | 3223 | 2660 |   | 11818 | 00:49 | 20:50 |
| 2026-01-27 | Tue | 2853 | 3178 | 2958 | 538 |   | 9527 | 00:11 | 20:47 |

… (2 more rows in the original file)

**Sheet: Stops**

| Line 2 stops, from the night shift log (P. Sanders) |   |   |   |   |
|---|---|---|---|---|
| Night of | Stopped at | Minutes | Code | Note |
| 2025-11-02 | 22:16 | 2 | JAM | strap tail under belt |
| 2025-11-02 | 22:24 | 3.5 | JAM | strap tail under belt |
| 2025-11-02 | 23:52 | 1.3 | JAM | strap tail under belt |
| 2025-11-03 | 21:46 | 3.4 | ESTOP | pull cord, lane 6 |
| 2025-11-03 | 22:21 | 2.2 | JAM | strap tail under belt |
| 2025-11-03 | 22:33 | 2.6 | LOOP FULL | loop full, cleared by hand |
| 2025-11-04 | 21:27 | 2.4 | ESTOP | pull cord, bumped by cart |
| 2025-11-04 | 22:33 | 1.5 | JAM | label flag caught on guide |
| 2025-11-04 | 23:04 | 1.3 | DRIVE | VFD fault, reset |
| 2025-11-05 | 21:52 | 3.4 | JAM | lid open, D4 |
| 2025-11-05 | 22:59 | 3.8 | ESTOP | pull cord, lane 6 |
| 2025-11-06 | 22:04 | 3.8 | JAM | tote skewed at D2 |
| 2025-11-06 | 22:47 | 3.2 | JAM | lid open, D4 |
| 2025-11-06 | 23:37 | 1.1 | JAM | lid open, D4 |
| 2025-11-06 | 23:59 | 3.5 | ESTOP | pull cord, strapper side |
| 2025-11-09 | 22:33 | 1.2 | JAM | strap tail under belt |
| 2025-11-09 | 00:19 | 3.7 | DRIVE | VFD fault, reset |
| 2025-11-10 | 23:19 | 1.2 | JAM | strap tail under belt |
| 2025-11-10 | 23:29 | 2.7 | JAM | label flag caught on guide |
| 2025-11-10 | 00:19 | 1.2 | JAM | tote skewed at D2 |
| 2025-11-11 | 21:35 | 4.2 | JAM | strap tail under belt |
| 2025-11-11 | 21:55 | 3.5 | ESTOP | pull cord, lane 6 |
| 2025-11-11 | 23:24 | 3.7 | ESTOP | pull cord, bumped by cart |
| 2025-11-11 | 23:58 | 1.4 | JAM | strap tail under belt |
| 2025-11-12 | 23:21 | 3 | JAM | strap tail under belt |
| 2025-11-12 | 23:28 | 1.4 | JAM | tote on its side before T2 |
| 2025-11-12 | 23:40 | 2.2 | DRIVE | photo-eye blocked, cleaned |
| 2025-11-13 | 21:30 | 3.7 | JAM | strap tail under belt |
| 2025-11-13 | 22:02 | 1.7 | JAM | label flag caught on guide |
| 2025-11-13 | 23:02 | 2.8 | JAM | lid open, D4 |
| 2025-11-13 | 23:48 | 2.5 | DRIVE | photo-eye blocked, cleaned |
| 2025-11-16 | 22:42 | 3.1 | ESTOP | pull cord, lane 6 |
| 2025-11-16 | 23:08 | 2.9 | JAM | strap tail under belt |
| 2025-11-16 | 23:13 | 3.4 | JAM | tote on its side before T2 |
| 2025-11-16 | 23:25 | 2.3 | ESTOP | pull cord, lane 6 |
| 2025-11-17 | 21:14 | 3.3 | JAM | two totes bridged at merge |
| 2025-11-17 | 21:51 | 2.6 | JAM | lid open, D4 |
| 2025-11-17 | 23:42 | 4 | DRIVE | photo-eye blocked, cleaned |
| 2025-11-17 | 23:47 | 1.5 | JAM | lid open, D4 |
| 2025-11-18 | 21:28 | 2.7 | JAM | label flag caught on guide |
| 2025-11-18 | 23:48 | 1.3 | DRIVE | VFD fault, reset |
| 2025-11-18 | 23:49 | 3 | JAM | two totes bridged at merge |
| 2025-11-18 | 00:16 | 1.3 | DRIVE | VFD fault, reset |
| 2025-11-19 | 22:28 | 2.2 | JAM | tote on its side before T2 |
| 2025-11-19 | 22:32 | 2.3 | DRIVE | photo-eye blocked, cleaned |
| 2025-11-19 | 22:38 | 3.4 | ESTOP | pull cord, lane 6 |
| 2025-11-19 | 23:32 | 3.1 | DRIVE | VFD fault, reset |
| 2025-11-20 | 22:23 | 3.3 | JAM | strap tail under belt |
| 2025-11-20 | 00:05 | 1 | JAM | two totes bridged at merge |
| 2025-11-23 | 22:27 | 1 | DRIVE | VFD fault, reset |
| 2025-11-23 | 22:33 | 2 | JAM | two totes bridged at merge |
| 2025-11-24 | 21:19 | 3.9 | DRIVE | VFD fault, reset |
| 2025-11-24 | 22:33 | 2.7 | LOOP FULL | loop full - 2 men to clear |
| 2025-11-24 | 22:39 | 1.3 | JAM | tote on its side before T2 |
| 2025-11-25 | 22:07 | 3.5 | DRIVE | VFD fault, reset |
| 2025-11-25 | 22:16 | 3.4 | JAM | tote on its side before T2 |
| 2025-11-25 | 23:08 | 2 | JAM | tote skewed at D2 |
| 2025-11-25 | 00:03 | 2.1 | JAM | two totes bridged at merge |

… (134 more rows in the original file)

**Sheet: Round the loop**

| Totes sent round the loop, by cause |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Night of | Totes | No-read | Side-slip | Lane full | No answer from Switchback | All causes | Per 1,000 |
| 2025-11-02 | 11262 | 19 | 6 | 5 | 9 | 39 | 3.463 |
| 2025-11-03 | 11467 | 17 | 6 | 5 | 26 | 54 | 4.7092 |
| 2025-11-04 | 10548 | 17 | 6 | 5 | 11 | 39 | 3.6974 |
| 2025-11-05 | 9784 | 16 | 5 | 4 | 13 | 38 | 3.8839 |
| 2025-11-06 | 10161 | 13 | 4 | 4 | 14 | 35 | 3.4445 |
| 2025-11-09 | 10899 | 15 | 5 | 4 | 7 | 31 | 2.8443 |
| 2025-11-10 | 10721 | 16 | 5 | 5 | 7 | 33 | 3.0781 |
| 2025-11-11 | 9653 | 17 | 5 | 5 | 12 | 39 | 4.0402 |
| 2025-11-12 | 10114 | 17 | 5 | 5 | 15 | 42 | 4.1527 |
| 2025-11-13 | 9374 | 17 | 6 | 5 | 6 | 34 | 3.6271 |
| 2025-11-16 | 11291 | 17 | 6 | 5 | 10 | 38 | 3.3655 |
| 2025-11-17 | 11279 | 19 | 6 | 5 | 13 | 43 | 3.8124 |
| 2025-11-18 | 10835 | 16 | 5 | 5 | 12 | 38 | 3.5072 |
| 2025-11-19 | 10422 | 16 | 5 | 4 | 17 | 42 | 4.0299 |
| 2025-11-20 | 10636 | 11 | 4 | 3 | 7 | 25 | 2.3505 |
| 2025-11-23 | 10449 | 16 | 5 | 5 | 10 | 36 | 3.4453 |
| 2025-11-24 | 11477 | 18 | 6 | 5 | 23 | 52 | 4.5308 |
| 2025-11-25 | 10381 | 12 | 4 | 3 | 9 | 28 | 2.6972 |
| 2025-11-26 | 10228 | 17 | 6 | 5 | 7 | 35 | 3.422 |
| 2025-11-30 | 11118 | 17 | 5 | 5 | 18 | 45 | 4.0475 |
| 2025-12-01 | 12615 | 17 | 6 | 5 | 46 | 74 | 5.866 |
| 2025-12-02 | 10730 | 15 | 5 | 4 | 8 | 32 | 2.9823 |
| 2025-12-03 | 9095 | 14 | 4 | 4 | 14 | 36 | 3.9582 |
| 2025-12-04 | 10337 | 18 | 6 | 5 | 8 | 37 | 3.5794 |
| 2025-12-07 | 12025 | 19 | 6 | 6 | 24 | 55 | 4.5738 |
| 2025-12-08 | 11540 | 17 | 5 | 5 | 10 | 37 | 3.2062 |
| 2025-12-09 | 10679 | 17 | 5 | 5 | 14 | 41 | 3.8393 |
| 2025-12-10 | 9470 | 12 | 4 | 4 | 8 | 28 | 2.9567 |
| 2025-12-11 | 10486 | 18 | 6 | 5 | 15 | 44 | 4.1961 |
| 2025-12-14 | 11079 | 16 | 5 | 5 | 13 | 39 | 3.5202 |
| 2025-12-15 | 11447 | 16 | 5 | 5 | 22 | 48 | 4.1932 |
| 2025-12-16 | 9860 | 16 | 5 | 5 | 9 | 35 | 3.5497 |
| 2025-12-17 | 10430 | 16 | 5 | 4 | 9 | 34 | 3.2598 |
| 2025-12-18 | 10025 | 15 | 5 | 4 | 9 | 33 | 3.2918 |
| 2025-12-21 | 11446 | 16 | 5 | 5 | 37 | 63 | 5.5041 |
| 2025-12-22 | 11234 | 16 | 5 | 5 | 8 | 34 | 3.0265 |
| 2025-12-23 | 10362 | 16 | 5 | 5 | 7 | 33 | 3.1847 |
| 2025-12-28 | 12176 | 20 | 6 | 6 | 43 | 75 | 6.1597 |
| 2025-12-29 | 11338 | 14 | 5 | 4 | 25 | 48 | 4.2336 |
| 2025-12-30 | 9995 | 15 | 5 | 4 | 9 | 33 | 3.3017 |
| 2026-01-04 | 12286 | 21 | 7 | 6 | 32 | 66 | 5.372 |
| 2026-01-05 | 12940 | 21 | 7 | 6 | 48 | 82 | 6.3369 |
| 2026-01-06 | 9514 | 13 | 4 | 4 | 14 | 35 | 3.6788 |
| 2026-01-07 | 11068 | 16 | 5 | 4 | 16 | 41 | 3.7044 |
| 2026-01-08 | 10603 | 14 | 5 | 4 | 14 | 37 | 3.4896 |
| 2026-01-11 | 10451 | 13 | 4 | 4 | 9 | 30 | 2.8705 |
| 2026-01-12 | 11831 | 18 | 6 | 5 | 15 | 44 | 3.719 |
| 2026-01-13 | 10387 | 16 | 5 | 5 | 11 | 37 | 3.5621 |
| 2026-01-14 | 9444 | 14 | 4 | 4 | 14 | 36 | 3.8119 |
| 2026-01-15 | 9790 | 17 | 5 | 5 | 14 | 41 | 4.1879 |
| 2026-01-18 | 10641 | 14 | 4 | 4 | 14 | 36 | 3.3831 |
| 2026-01-19 | 11631 | 19 | 6 | 6 | 30 | 61 | 5.2446 |
| 2026-01-20 | 9613 | 16 | 5 | 4 | 10 | 35 | 3.6409 |
| 2026-01-21 | 9602 | 12 | 4 | 3 | 11 | 30 | 3.1243 |
| 2026-01-22 | 9692 | 12 | 4 | 4 | 15 | 35 | 3.6112 |
| 2026-01-25 | 11118 | 15 | 5 | 4 | 12 | 36 | 3.238 |
| 2026-01-26 | 11818 | 16 | 5 | 4 | 10 | 35 | 2.9616 |
| 2026-01-27 | 9527 | 16 | 5 | 5 | 7 | 33 | 3.4638 |

… (2 more rows in the original file)

## loadtest\_summary\_2025-11-18.json

[Open the file](inputs/loadtest_summary_2025-11-18.json) · JSON data, 1 KB

```
{
  "root_group": {
    "name": "",
    "path": "",
    "checks": [
      {
        "name": "status is 200",
        "passes": 10517,
        "fails": 31
      }
    ]
  },
  "options": {
    "summaryTrendStats": [
      "avg",
      "min",
      "med",
      "max",
      "p(95)",
      "p(99)",
      "p(99.95)"
    ],
    "noColor": true
  },
  "state": {
    "isStdOutTTY": false,
    "testRunDurationMs": 1801044.2
  },
  "metrics": {
    "vus": {
      "type": "gauge",
      "contains": "default",
      "values": {
        "value": 6,
        "min": 6,
        "max": 6
      }
    },
    "iterations": {
      "type": "counter",
      "contains": "default",
      "values": {
        "count": 10548,
        "rate": 5.8566
      }
    },
    "http_req_failed": {
      "type": "rate",
      "contains": "default",
      "values": {
        "rate": 0.002939,
        "passes": 31,
        "fails": 10517
      }
    },
    "divert_ms": {
      "type": "trend",
      "contains": "time",
      "values": {
        "avg": 24.37,
        "min": 13.36,
        "med": 24.02,
        "max": 112.7,
        "p(95)": 31.33,
        "p(99)": 35.5,
        "p(99.95)": 59.67
      },
      "thresholds": {
        "p(99.95)<200": {
          "ok": true
        }
      }
    }
  }
}
```

## switchback\_runbook.md

[Open the file](inputs/switchback_runbook.md) · text, 4 KB

# Switchback 4 runbook

Owner: Tyrone Torres, Infrastructure. Last edited 3 Feb 2026.

## What runs where

- Two application servers, `nisb-app1` and `nisb-app2`, in the Neville Island server room. One is live and one is cold standby. The service address moves with the live one.
- PostgreSQL primary `nisb-db1` and a streaming replica `nisb-db2`. The replica usually lags by less than a second. Reports read from it.
- All four jobs run in the same process on the live server: divert replies, handheld confirms, order acknowledgment and wave planning. Divert replies and wave planning draw on the same pool of database connections.

## Divert exchange log

One row per question from the Line 2 PLC. Virginia Alexander pulls the PLC side from the exchange history; a script joins it to our side on sequence and tote.

| Column | Meaning | Clock |
|---|---|---|
| `seq` | Row number in this extract | |
| `tote`, `tunnel` | Tote and scan tunnel | |
| `plc_tx` | Request left the PLC port | PLC |
| `svc_in` | A Switchback worker took the request off the queue | Server |
| `svc_out` | Switchback handed its answer to the network | Server |
| `plc_rx` | Answer reached the PLC port. Blank if the timer had run out | PLC |
| `answer` | What Switchback answered | |
| `exch` | 0 good, 7 reply timer ran out | PLC |

Times are Eastern, to the millisecond. The servers keep time by NTP. The PLC clock is set by hand at the panel and runs free. The extract for the night of 5 January was pulled because that was the busiest night we have had.

The ops board panel "Divert reply time" is `svc_out` minus `svc_in`.

## Order chain, mailbox to acknowledgment

| Step | Runs on | Timing |
|---|---|---|
| 1. Pick up 850s from the mailbox | EDI provider's mailbox, our poller | Every 5 minutes |
| 2. Translate | EDI translator | 20 s or less |
| 3. Credit, license and item checks | ERP batch job | Every 3 minutes; a pass takes 25 s or less |
| 4. Allocate stock and write the 855 | Switchback | Last measured at 35 s for 99% of orders, January |
| 5. Send the 855 | Translator and provider | 15 s or less |

Steps 1 and 3 run on their own schedules and are not tied to each other. Both intervals are set by others: the provider will not poll faster on our plan, and the ERP team will not shorten theirs before the fall upgrade.

## Availability of what we lean on

| Service | Figure | Source |
|---|---|---|
| EDI provider mailbox and network | 99.8% a month | Provider contract |
| ERP, unscheduled outages only | 99.85% a month | Our records, calendar 2025 |
| Switchback, unscheduled outages only | 99.93% a month | Our records, calendar 2025 |

There is no second path for orders if any of the three is down.

## Nightly jobs

| Time | Job | Notes |
|---|---|---|
| 20:40 | Wave 1 planning | Starts once cut-off orders are acknowledged. About 11 minutes on 5 January |
| 22:30 | Wave 2 planning | 4 to 5 minutes |
| 23:15 | Database backup, `nisb-db1` | About 20 minutes. Night shift puts the slow spells down to this |
| 00:00 | Wave 3 planning | 4 to 5 minutes |
| 02:30 | Archive and purge | |

SWB-1182: read wave planning from the replica with its own connections. Raised in October to make planning finish sooner. Estimated at eight working days. Not scheduled.

## Handhelds

Confirms are timed on the handheld, from trigger to screen. January: average 0.31 s, 95th percentile 0.74 s, 99th percentile 1.9 s.

## Patching

Servers are patched and restarted on the second Tuesday of the month at 21:30. About 12 minutes. It is the time when somebody from Infrastructure is still on site.

## Failover

By hand. The PLC stops the line, night shift phones the on-call engineer, the on-call engineer logs in, moves the service address and starts Switchback on the standby.

| Date | What happened | First missed reply to Switchback answering again |
|---|---|---|
| 11 Mar 2025, 22:52 | `nisb-app1` power supply | 14 min |
| 8 Jul 2025, 23:20 | Process ran out of memory | 9 min |
| 24 Sep 2025, 21:47 | Network switch restart | 22 min |
| 2 Dec 2025, 00:11 | Process hung, killed by hand | 11 min |
