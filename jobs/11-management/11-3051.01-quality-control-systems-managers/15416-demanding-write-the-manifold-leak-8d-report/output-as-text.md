# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 8D\_report\_TDC-SCAR-0412.pdf

[Open the file](output/8D_report_TDC-SCAR-0412.pdf) · PDF, 219 KB

```
--- page 1 of 6 ---
8D report, TDC-SCAR-0412. Pedernales Thermal Products for Tessarine Data Centers
Page 1
8D report: leaking rack manifolds at AUS3
SCAR TDC-SCAR-0412  |  Owner: Minh Armstrong, Pedernales Thermal Products  |  December 12, 2026  |  Data to end of day 12/09
The cause is our assembly grease, not O-ring lot E-2231. 386 manifolds installed at AUS3 were assembled with
the wrong grease and must come out, along with 26 of your shelf spares. Leaks will keep speeding up unless we
cool the halls and swap. Both can start Monday.
What went wrong, and why testing missed it
In August our regular O-ring grease was on back order. Our stores bought a substitute under the same part number, with no
engineering or quality check that I can find. It is made with mineral oil. The O-rings (EPDM rubber) soak the oil up, swell by about a
third and squeeze out of their grooves. 65 manifolds have leaked at a joint: 64 had this grease and the other had a cut O-ring. Please
don’t say “bad lot”. 21 of the 65 had a different O-ring lot, and the lab saw only E-2231 because that is all we sent it. Our helium test
runs when the manifold is built; the swelling takes weeks.
Are we past the worst?
No. If we did nothing, expect about 65 more leaking manifolds by January 4 (likely range 45 to 90), as many as in the whole period
since September: about 40 in Hall 2, 15 in Hall 3 and 10 in Hall 1. With the plan below, expect about 20 (10 to 30), roughly half of
them before the first swaps take effect.
Which racks, in what order, and what about the holidays?
Mon 12/14
Tue 12/15
Wed 12/16
Thu 12/17
Fri 12/18
Mon 12/21
Tue 12/22
Hall 3
Hall 2
Hall 2
Hall 2
Hall 3
Hall 2
Hall 3
20 racks a night, 140 in all. Racks already leaking go first, then the longest in service. Don’t leave Hall 1 until spring. It stayed dry
because it ran at 32 °C. Your log shows 42 °C since November 16, and its first joint leak came two days later. Cool all three halls to
30 °C now and keep them there. That slows the swelling but does not reverse it. The 197 live racks left on December 22 stay cold
and watched over the freeze, when we expect about 4 leaks (1 to 9), then come out from January 4, Hall 1 included.
Torque wrench, pressure test, clear the ones that hold?
No. The joints are already metal to metal, so more torque cannot help a swollen ring. A pressure test only shows that a rack isn’t
leaking today: every one of these passed ours, and two that were dry when pulled had rings already swollen 16% and 20%.
What we are changing
Change
Owner
Due
Wrong grease locked away at every bench, store and van
Carl Henderson
Mon 12/14
Grease named by maker and grade on the drawing, and controlled like any other
component
Thuy Turner, Carl Henderson
Fri 12/18
Grease batch scanned to every serial, before our lines restart
Carl Henderson
Mon 01/04
Every new grease batch tested against the O-ring before use
Olga Dunn
Fri 01/08
No substitute material without Quality approval and notice to you
Minh Armstrong
Fri 01/08
What I need from you
• Tell the BMS desk to set Halls 1, 2 and 3 to 30 °C. It needs a day’s notice, so please do this first, before Monday if you can.
• Accept resealed manifolds as replacements. We have 90 good units for 140 swaps; the rest are returns rebuilt with new rings
and the right grease, first needed Wednesday night.
• Agree that leaking racks can be swapped during the freeze, and that no listed manifold in Hall 4 is filled on January 18.
Not settled yet: the forecast rests on three months of leaks, only three of them in Hall 1. The lab has not yet opened a leaker from
another O-ring lot. January’s swap dates depend on new builds. Section D8 has the full list.

--- page 2 of 6 ---
8D report, TDC-SCAR-0412. Pedernales Thermal Products for Tessarine Data Centers
Page 2
D1. Team
Minh Armstrong, Quality Systems, leads and owns this 8D. Carl Henderson, Production: lines, rework bench, stores. Thuy
Turner: joint drawing and grease specification. Margaret Martin, Field Service: swap crews. Olga Dunn: laboratory. Doris
Ivanova: management sponsor.
D2. Problem
RM-42 and RM-48 manifolds leak PG25 at the bolted face joints in live halls. There are six of these joints on each manifold,
sealed by an EPDM O-ring. Your tickets from September 16 to December 9 break down like this:
Tickets
Count
What they are
At a face joint
72
65 different manifolds; 7 tickets repeat an earlier one
Everything else
12
7 quick disconnects, 2 server hoses, 3 condensation. Not this problem, left out of the analysis
Filled with coolant
Leaked at a joint
Live now and must come out
Leaking now, not yet
swapped
Hall 1 (RM-42)
365
3
114
0
Hall 2 (RM-48)
561
49
113
7
Hall 3 (RM-42)
342
13
110
3
Total
1,268
65
337
10
“Filled” counts every manifold ever filled, including those since removed.
The chart on page 1 counts leaks from swollen rings only, so it leaves out the single cut ring. Its shaded band is the likely range if
nothing is done.
Counted by build month, our figures look as if the problem ended in September. It did not. Another 44 October builds with the
wrong grease are in your halls with no leaks yet, because they are younger. No grease leak has appeared before day 20 in
service, and the rate in Hall 2 was still climbing at day 90.
D3. Containment
What is affected
Where
Affected
What happens to them
In service, Halls 1 to 3
337
140 swapped before the freeze, 197 from January 4
Installed, not filled, Hall 4
49 of 86
Stay dry. Swapped by day, before the first fill on 01/18
Your shelf spares
26 of 33
Collected Monday 12/14. The other 7 are good to install
In transit
0
Every shipped serial is accounted for in your register or on your shelf
At Pedernales, built for you
19 of 102
On hold: 16 with the wrong grease, 3 we cannot prove either way. 83 are
good
At Pedernales, returned from AUS3
45 of 47
To be stripped and resealed. The other 2 are the cut-ring unit and one sound
unit
The workbook lists all 412 at your site by serial, hall and rack. We traced them from stores issue dates, build times and the
rework log. Our build records could not be used: the grease field says “Silmark 40” on every manifold, even those built when
only WL-2 was on the bench.
The eleven resealed in place are on the list. All eleven had been built or reworked with the wrong grease, and it was also the
only grease issued to our service vans after June. They are dry because the clock was reset, not because they are fixed.
Cool the halls first
Your leak data suggests the swelling roughly doubles in speed for every 10 °C. Dropping all three halls to 30 °C on Tuesday cuts
the expected leaks to January 4 from about 65 to about 30 before a single extra rack is swapped. It costs you energy only. With
the swaps as well, the number is about 20.

--- page 3 of 6 ---
8D report, TDC-SCAR-0412. Pedernales Thermal Products for Tessarine Data Centers
Page 3
The seven nights
Night of
Hall
Racks
Who goes first
Mon 12/14
Hall 3
20
3 leaking now, then in service since 08/27 to 09/09
Tue 12/15, Wed 12/16, Thu 12/17
Hall 2
60
7 leaking now, then in service since 08/26 to 09/17
Fri 12/18
Hall 3
20
In service since 09/03 to 09/09
Mon 12/21
Hall 2
20
In service since 09/22 to 10/03
Tue 12/22
Hall 3
20
In service since 09/09 to 10/04
Hall 2 is hottest and has lost the most, so it gets all four nights it is open. Hall 3 gets the rest because its manifolds have had
more heat and time than Hall 1’s. Giving Tuesday 12/22 to Hall 1 instead would cost about 0.3 of a leak, so if you want to start
on Hall 1 before the holidays, use that night.
Stock is enough, but tight for Hall 2. Good units on hand are 65 RM-42 and 25 RM-48. Hall 2 needs 80 RM-48, so our rework
bench will reseal 12 a day for it. Thursday 12/17 has one to spare. If the bench falls short, we swap fewer racks that night. We
will not fit a held unit to make up the number. All 19 held units passed this week’s helium retest, which is why that test cannot
clear them.
Over the freeze, December 23 to January 3
• All three halls stay at 30 °C. Any plan to warm one comes to us first.
• Every one of the 197 listed racks has a drip tray and leak rope by December 22, Hall 2 first. We ask your techs to look at each
one twice a day.
• 34 good manifolds are held for emergencies, 17 of each model. A rack that leaks is isolated and swapped the same night, if
you approve that exception. Margaret Martin confirms the on-call crew by Friday 12/18.
• No retightening and no resealing in place. Both disturb a ring that is already soft and out of its groove.
After the freeze
At 20 racks a night the 197 take eleven weeknights, January 4 to 18: Hall 2, then Hall 3, then Hall 1. Hall 4 runs alongside by day.
That plus three capped Hall 2 positions needs 249 manifolds, of which about 95 must be new builds. That is roughly half of what
both our lines make in two weeks. If builds slip, fill only the Hall 4 racks that have good manifolds on January 18.
D4. Root cause
Why it happened
The joint needs a silicone grease, Silmark 40. On August 7 stores received a substitute, Cavalier WL-2, under the same item
number, MRO-20417. WL-2 is 82% mineral oil by weight. Its data sheet lists nitrile, HNBR and fluorocarbon seals, but not EPDM.
Where used
First use of WL-2
Last use of WL-2
Affected, of 457 shipped to you
Line 2
08/10
10/26, back to Silmark 40
382 built there
Line 1
09/14
09/21, back to Silmark 40
56 built there
Rework bench
08/12
Not proven clean. Some Silmark 40 added
11/09
19 more, built right and then
reworked
Service vans
09/28
Not returned
11 resealed in place, counted above
Swelling explains the leak in numbers. A new ring fills 82% of its groove, so it has room to grow by about 22%. The ten rings the
lab took from grease leaks had grown 30 to 36%. Two from manifolds that were still dry had grown 16% and 20%. The grease
applied to one joint holds enough oil to swell the ring by up to about 37%. Infrared on the swollen rings shows hydrocarbon oil.
The two rings that had the right grease show silicone.

--- page 4 of 6 ---
8D report, TDC-SCAR-0412. Pedernales Thermal Products for Tessarine Data Centers
Page 4
Left: manifolds filled at AUS3. With the wrong grease both older ring lots leak; the E-2244 units are the youngest. Right: each bar is one joint
opened by the lab.
What we ruled out
Suspect
What the records show
O-ring lot E-2231
210 manifolds at AUS3 have E-2231 rings and the right grease. One has leaked, from a cut. 21 leakers have
lot E-2207. New rings from all three lots measure the same. The request to the lab asked only for E-2231
units.
Torque wrench TW-118, found
9.7% low on 10/19
With the wrong grease, 29 of 164 manifolds leaked from the shift using TW-118 and 26 of 156 from the
other shift on that line, so the wrench made no difference. With the right grease, 0 of 68 leaked. A feeler
gauge would not enter any of the 14 joints opened. The low reading is still a nonconformance; see D8.
Heat, pressure, coolant
Heat speeds the swelling but does not cause it: 415 manifolds with the right grease have run in Hall 2, most
at 45 °C for months, with only the cut-ring leak. Pressure held at 3.3 to 3.6 bar against a 6.9 limit. The one
coolant sample, from Hall 2, was normal.
Groove machining
All 14 opened joints are within drawing.
The one different leak. RM48-603433 (H2-R06, leaking six days after fill) had the right grease, and its ring was cut where it met
a nick on the groove edge. That is an assembly fault of its own, covered by action 11.
Why we did not catch it before shipment
The helium test asks whether a joint is tight at the moment it is built, and these were. The 64 that later leaked had passed with
typical readings slightly better than the good units. We had no test for whether grease and ring are compatible over time, and
no inspection on receipt because the grease was bought as a shop supply.
Which control failed
Change control. The grease was classed as an expense item with “alternate brand allowed”. The drawing calls up the item
number, not the product, so the swap looked like no change at all. Under section 2.3 of the Supplier Quality Agreement, grease
left in the product is a Material, and section 5.1 required 90 days’ notice and your approval. I find no record that we gave either.

--- page 5 of 6 ---
8D report, TDC-SCAR-0412. Pedernales Thermal Products for Tessarine Data Centers
Page 5
D5, D6 and D7. Actions
All of these are planned unless marked done. I assigned the owners and dates; the owners have not yet confirmed them, and I
will tell you if a date moves.
#
Action
Owner
Due
How we will know it worked
D3 Containment
1
Halls 1, 2 and 3 to 30 °C
Katherine McCoy
(Tessarine)
Tue 12/15
Daily log averages 31 °C or less in all
three halls
2
Lock away all WL-2: 9 tubes in stores, plus benches and
vans. Strip and clean the rework bench before its first
reseal
Carl Henderson
Mon 12/14
Every tube received is accounted
for; bench wipe shows no mineral
oil
3
Collect 26 shelf spares; tag 19 units on hold at
Pedernales
Margaret Martin, Carl
Henderson
Mon 12/14
Serials match the list
4
Reseal 84 manifolds: grooves cleaned, new rings,
Silmark 40, helium test
Carl Henderson
Tue 12/22
Grease batch recorded on every
serial; none leaks in 90 days
5
Swap 140 racks, then 197 live and 49 in Hall 4
Margaret Martin
12/22; 01/18;
Hall 4 by 01/15
Serials out match the list; no joint
leak on a swapped rack
D5 and D6 Corrective
6
Drawing names Silmark 40 by maker and grade, no
alternates
Thuy Turner
Fri 12/18
Revised drawing released and sent
to you
7
Grease gets its own controlled item number, approved
source and receiving inspection; WL-2 removed
Carl Henderson
Fri 12/18
A trial purchase of another brand is
blocked
8
Grease batch scanned to each serial on both lines,
rework bench and vans
Carl Henderson
Mon 01/04
Batch on 100% of serials in the first
two weeks; wrong batch stops the
job
9
Each new grease batch checked by infrared and by
soaking a ring in it, before release
Olga Dunn
Fri 01/08
WL-2 fails the check and Silmark 40
passes
10
Torque wrenches checked every shift; calibration every
30 days, not 90
Carl Henderson
Mon 01/04
No wrench more than 4% out at
calibration, two cycles running
11
Groove edges checked for nicks and burrs before the
ring goes in
Thuy Turner
Mon 01/04
No cut rings in 90 days
D7 Prevention
12
No substitute for any material that stays with the
product without Quality approval and notice to you
Minh Armstrong
Fri 01/08
Audit of all purchases since June;
none unapproved in the next 90
days
13
Review every shop supply that touches product,
starting with the 13 in this stores ledger
Minh Armstrong
Fri 01/15
Each one classed as controlled or
not, with a reason
14
Trace all other product built or reworked in the same
windows and tell whoever holds it
Minh Armstrong
Wed 12/16
Every serial traced and its holder
told
Already done: WL-2 off Line 1 (09/21) and Line 2 (10/26); TW-118 repaired and recalibrated (10/19); 14 joints torn down
(report issued 12/02). The wrong grease left the lines because regular stock returned, not because we had found it. Why we
trust the fix: 886 manifolds with Silmark 40 have been filled at AUS3, some since June, and none has leaked except the one with
the cut ring.
Actions 9 to 11 change how we inspect, so they need your written approval under section 5.1. Please treat this report as the
request.

--- page 6 of 6 ---
8D report, TDC-SCAR-0412. Pedernales Thermal Products for Tessarine Data Centers
Page 6
D8. Closure, open points and notices
This 8D stays open. I propose closing it when every listed manifold is out, no manifold with the right grease has leaked at a joint
for 90 days after the last swap, and you agree that the actions worked.
What we don’t know yet
Open point
Why it matters
Who closes it, and when
Leaks since 12/09
The forecast has about 9 more by the first swap night. I have not seen
your tickets since then, and new ones move up the order
Tessarine sends tickets daily from
Monday; we re-rank
How well 30 °C works
The temperature effect comes from three halls and only three leaks in
Hall 1. Doubling per 10 °C could be as little as 1.5 times or as much as 3
Minh Armstrong compares tickets with
forecast, Tue 12/22
A direct match to WL-2
The lab found mineral oil in the rings but has not tested WL-2 itself, and
has not opened a leaker with ring lot E-2207. I expect both to agree. If
not, I will call you
Olga Dunn, Fri 12/18
Grease by serial
We know which grease was on each bench by date, not by manifold.
Units near a changeover are the least certain. The 83 good units at
Pedernales were all built after the risky dates for their line
Olga Dunn opens two of the 83 and two
units from Hall 1, Fri 12/18
Field reseals
No record of how many joints were opened on each of the eleven
Margaret Martin, Wed 12/16
Oil in your coolant
One clean sample, Hall 2 only
Olga Dunn samples all three halls, Fri
12/18
January supply
Depends on about 95 new builds by 01/15, enough O-rings, and a day
crew for Hall 4
Carl Henderson and Margaret Martin
confirm, Fri 12/18
Formal notices
• Section 6.1. This report and the workbook are our notice, by serial number, that nonconforming manifolds were shipped to
you.
• Section 8.2. TW-118 read 21.7 N·m at a setting of 24. The drawing minimum is 22. We should have assessed this and told you
within five business days of October 19. The review form is blank and I find no record that we told you. 68 good-grease
manifolds in service and one shelf spare were built with it after its last good calibration on July 17. I ask for a concession to
leave them in: none has leaked, and at 21.7 N·m, by my estimate, the bolts still clamp with about 50 times the force the
coolant can exert at full rated pressure. They are listed in the workbook. The impact review will be finished by Fri 12/18
(Minh Armstrong).
• Section 6.3. Replacement manifolds and field labor for this are at our cost.
• Section 9.1. Our build records do not show the true grease by serial, as they should. Action 8 fixes that for new units; the
workbook gives the basis for each listed one.
How the forecast was made
We fitted a wear-out curve (Weibull) to all 382 manifolds filled with the wrong grease, using days in service and your daily
supply temperatures. It reproduces the leaks in each hall (Hall 1: 3 actual, 3 fitted; Hall 2: 48 and 48; Hall 3: 13 and 13). As a
check, we fitted it only to earlier data and compared it with what followed by December 9. From November 15 it predicted 40
and there were 38. From November 1 it predicted 60 and there were 49, so it may run a little high. Counting Hall 2 leaks by age,
with no curve at all, gives 38 there by January 4 against the model’s 40.
```

## AUS3\_manifold\_pull\_list\_and\_swap\_order.xlsx

[Open the file](output/AUS3_manifold_pull_list_and_swap_order.xlsx) · Excel workbook, 69 KB

**Sheet: Read first**

| AUS3 manifold pull list and swap order |   |   |   |   |
|---|---|---|---|---|
| SCAR TDC-SCAR-0412. Goes with the 8D report. Built from your register, tickets and shelf list at end of day 12/09/2026. |   |   |   |   |
| How many come out |   |   |   |   |
| Where | Manifolds listed | Before freeze | January or Hall 4 day work | Already leaking |
| Hall 1 | 114 | 0 | 114 | 0 |
| Hall 2 | 113 | 80 | 33 | 7 |
| Hall 3 | 110 | 60 | 50 | 3 |
| Hall 4 (dry) | 49 | 0 | 49 | 0 |
| Shelf spares | 26 | 26 | 0 | 0 |
| Total | 412 | 166 | 246 | 10 |
| Tabs |   |   |   |   |
| Pull list: all 412, by hall and rack, to walk with. |   |   |   |   |
| Swap order before freeze: 140 racks, night by night, with the replacement for each. |   |   |   |   |
| Nights and stock: whether we have enough good units each night. |   |   |   |   |
| After the freeze: the 197 live racks left, in provisional order. |   |   |   |   |
| Shelf spares: which 26 to pull and which 7 to keep. |   |   |   |   |
| Torque list (stay in): 69 good-grease units we need a concession for. Do not swap or retorque. |   |   |   |   |
| Check before you start |   |   |   |   |
| Three racks have no readable serial. H2-T02 is on the list as RM48-603543, the only Hall 2 unit we shipped that is not otherwise accounted for. Check its asset tag, TDC-71711. |   |   |   |   |
| H1-E17 (RM42-602949) and H4-C26 (RM48-604543) are also unreadable. By the same method both have the right grease and stay in. |   |   |   |   |
| The eleven manifolds resealed in place in October and November are on the list. All eleven had been built or reworked with the wrong grease, and the only grease our stores issued to the vans after June was the same wrong one. |   |   |   |   |
| We know the grease from stores issue dates and build times, not from a record by serial. Every unit completed while the wrong grease was on that bench is listed. |   |   |   |   |

**Sheet: Pull list**

| Every manifold that has to come out (412) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sorted by hall and rack for walking. Match the serial on the manifold before you swap. If it does not match this list, stop and call Pedernales field service. |   |   |   |   |   |   |   |   |   |   |   |   |
| WL-2 is the substitute grease. A manifold that is dry today, passed a pressure test or was resealed in place still comes out. |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Model | Hall | Rack or shelf | Asset tag | Filled | Status at 12/09 | When | Swap night | Order that night | Why it is on the list | Note | Removed (initials, date) |
| RM42-603276 | RM-42 | Hall 1 | H1-G06 | TDC-70445 | 2026-09-06 | In service | January (provisional) | 2027-01-11 | 1 | Built 08/17/2026 on Line 1 with the right grease; fully resealed at our rework bench 08/24 with WL-2 (R26-0494) |   |   |
| RM42-603371 | RM-42 | Hall 1 | H1-H01 | TDC-70482 | 2026-09-10 | In service | January (provisional) | 2027-01-11 | 2 | Built 08/24/2026 on Line 1 with the right grease; fully resealed at our rework bench 08/26 with WL-2 (R26-0500) |   |   |
| RM42-603444 | RM-42 | Hall 1 | H1-H16 | TDC-70511 | 2026-09-20 | In service | January (provisional) | 2027-01-11 | 3 | Built 08/27/2026 on Line 1 with the right grease; fully resealed at our rework bench 08/29 with WL-2 (R26-0505) |   |   |
| RM42-603546 | RM-42 | Hall 1 | H1-J01 | TDC-70530 | 2026-09-23 | In service | January (provisional) | 2027-01-11 | 4 | Built 09/02/2026 on Line 2 with WL-2 |   |   |
| RM42-603550 | RM-42 | Hall 1 | H1-J02 | TDC-70533 | 2026-09-23 | In service | January (provisional) | 2027-01-11 | 5 | Built 09/02/2026 on Line 2 with WL-2 |   |   |
| RM42-603554 | RM-42 | Hall 1 | H1-J03 | TDC-70534 | 2026-09-23 | In service; resealed in place 11/24 | January (provisional) | 2027-01-11 | 6 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603556 | RM-42 | Hall 1 | H1-J04 | TDC-70537 | 2026-09-23 | In service | January (provisional) | 2027-01-11 | 7 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603561 | RM-42 | Hall 1 | H1-J05 | TDC-70538 | 2026-09-23 | In service | January (provisional) | 2027-01-11 | 8 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603575 | RM-42 | Hall 1 | H1-J06 | TDC-70539 | 2026-09-23 | In service | January (provisional) | 2027-01-11 | 9 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603579 | RM-42 | Hall 1 | H1-J07 | TDC-70542 | 2026-09-23 | In service | January (provisional) | 2027-01-11 | 10 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603588 | RM-42 | Hall 1 | H1-J08 | TDC-70545 | 2026-09-23 | In service | January (provisional) | 2027-01-11 | 11 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603549 | RM-42 | Hall 1 | H1-J09 | TDC-70546 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 12 | Built 09/02/2026 on Line 2 with WL-2 |   |   |
| RM42-603552 | RM-42 | Hall 1 | H1-J10 | TDC-70548 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 13 | Built 09/02/2026 on Line 2 with WL-2 |   |   |
| RM42-603559 | RM-42 | Hall 1 | H1-J11 | TDC-70551 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 14 | Built 09/03/2026 on Line 2 with WL-2; fully resealed at our rework bench 09/04 with WL-2 (R26-0515) |   |   |
| RM42-603564 | RM-42 | Hall 1 | H1-J12 | TDC-70553 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 15 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603567 | RM-42 | Hall 1 | H1-J13 | TDC-70555 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 16 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603569 | RM-42 | Hall 1 | H1-J14 | TDC-70556 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 17 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603571 | RM-42 | Hall 1 | H1-J15 | TDC-70559 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 18 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603577 | RM-42 | Hall 1 | H1-J16 | TDC-70562 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 19 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603580 | RM-42 | Hall 1 | H1-J17 | TDC-70563 | 2026-09-24 | In service | January (provisional) | 2027-01-11 | 20 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603563 | RM-42 | Hall 1 | H1-J18 | TDC-70565 | 2026-09-25 | In service | January (provisional) | 2027-01-12 | 1 | Built 09/03/2026 on Line 2 with WL-2 |   |   |
| RM42-603572 | RM-42 | Hall 1 | H1-J19 | TDC-70568 | 2026-09-25 | In service | January (provisional) | 2027-01-12 | 2 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603583 | RM-42 | Hall 1 | H1-J20 | TDC-70570 | 2026-09-25 | In service | January (provisional) | 2027-01-12 | 3 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603585 | RM-42 | Hall 1 | H1-J21 | TDC-70572 | 2026-09-25 | In service | January (provisional) | 2027-01-12 | 4 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603589 | RM-42 | Hall 1 | H1-J22 | TDC-70573 | 2026-09-25 | In service | January (provisional) | 2027-01-12 | 5 | Built 09/04/2026 on Line 2 with WL-2 |   |   |
| RM42-603642 | RM-42 | Hall 1 | H1-J23 | TDC-70574 | 2026-09-28 | In service | January (provisional) | 2027-01-12 | 6 | Built 09/10/2026 on Line 2 with WL-2; fully resealed at our rework bench 09/15 with WL-2 (R26-0525) |   |   |
| RM42-603654 | RM-42 | Hall 1 | H1-J24 | TDC-70577 | 2026-09-28 | In service | January (provisional) | 2027-01-12 | 7 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603660 | RM-42 | Hall 1 | H1-J25 | TDC-70580 | 2026-09-28 | In service | January (provisional) | 2027-01-12 | 8 | Built 09/11/2026 on Line 2 with WL-2; fully resealed at our rework bench 09/18 with WL-2 (R26-0533) |   |   |
| RM42-603666 | RM-42 | Hall 1 | H1-J26 | TDC-70582 | 2026-09-28 | In service | January (provisional) | 2027-01-12 | 9 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603668 | RM-42 | Hall 1 | H1-K01 | TDC-70585 | 2026-09-28 | In service | January (provisional) | 2027-01-12 | 10 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603675 | RM-42 | Hall 1 | H1-K02 | TDC-70588 | 2026-09-28 | In service | January (provisional) | 2027-01-12 | 11 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603649 | RM-42 | Hall 1 | H1-K04 | TDC-70597 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 12 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603651 | RM-42 | Hall 1 | H1-K05 | TDC-70599 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 13 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603676 | RM-42 | Hall 1 | H1-K06 | TDC-70602 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 14 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603679 | RM-42 | Hall 1 | H1-K07 | TDC-70605 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 15 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603680 | RM-42 | Hall 1 | H1-K08 | TDC-70608 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 16 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603726 | RM-42 | Hall 1 | H1-K09 | TDC-70611 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 17 | Built 09/15/2026 on Line 2 with WL-2 |   |   |
| RM42-603729 | RM-42 | Hall 1 | H1-K10 | TDC-70614 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 18 | Built 09/16/2026 on Line 2 with WL-2 |   |   |
| RM42-603737 | RM-42 | Hall 1 | H1-K11 | TDC-70615 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 19 | Built 09/16/2026 on Line 2 with WL-2 |   |   |
| RM42-603740 | RM-42 | Hall 1 | H1-K12 | TDC-70617 | 2026-09-29 | In service | January (provisional) | 2027-01-12 | 20 | Built 09/16/2026 on Line 2 with WL-2; end cap joint redone at our rework bench 09/19 with WL-2 (R26-0537) |   |   |
| RM42-603752 | RM-42 | Hall 1 | H1-K13 | TDC-70620 | 2026-09-29 | In service | January (provisional) | 2027-01-13 | 1 | Built 09/17/2026 on Line 2 with WL-2 |   |   |
| RM42-603638 | RM-42 | Hall 1 | H1-K14 | TDC-70622 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 2 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603645 | RM-42 | Hall 1 | H1-K15 | TDC-70624 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 3 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603647 | RM-42 | Hall 1 | H1-K16 | TDC-70627 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 4 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603655 | RM-42 | Hall 1 | H1-K17 | TDC-70629 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 5 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603657 | RM-42 | Hall 1 | H1-K18 | TDC-70632 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 6 | Built 09/10/2026 on Line 2 with WL-2 |   |   |
| RM42-603664 | RM-42 | Hall 1 | H1-K19 | TDC-70635 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 7 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603671 | RM-42 | Hall 1 | H1-K20 | TDC-70638 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 8 | Built 09/11/2026 on Line 2 with WL-2 |   |   |
| RM42-603673 | RM-42 | Hall 1 | H1-K21 | TDC-70641 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 9 | Built 09/11/2026 on Line 2 with WL-2; end cap joint redone at our rework bench 09/15 with WL-2 (R26-0526) |   |   |
| RM42-603682 | RM-42 | Hall 1 | H1-K22 | TDC-70643 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 10 | Built 09/14/2026 on Line 2 with WL-2 |   |   |
| RM42-603735 | RM-42 | Hall 1 | H1-K23 | TDC-70644 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 11 | Built 09/16/2026 on Line 2 with WL-2 |   |   |
| RM42-603738 | RM-42 | Hall 1 | H1-K24 | TDC-70647 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 12 | Built 09/16/2026 on Line 2 with WL-2 |   |   |
| RM42-603743 | RM-42 | Hall 1 | H1-K25 | TDC-70648 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 13 | Built 09/16/2026 on Line 2 with WL-2 |   |   |
| RM42-603750 | RM-42 | Hall 1 | H1-K26 | TDC-70651 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 14 | Built 09/16/2026 on Line 2 with WL-2 |   |   |
| RM42-603760 | RM-42 | Hall 1 | H1-L01 | TDC-70654 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 15 | Built 09/17/2026 on Line 2 with WL-2 |   |   |
| RM42-603761 | RM-42 | Hall 1 | H1-L02 | TDC-70656 | 2026-09-30 | In service | January (provisional) | 2027-01-13 | 16 | Built 09/17/2026 on Line 2 with WL-2 |   |   |

… (356 more rows in the original file)

**Sheet: Swap order before freeze**

| Swap order, seven nights before the freeze (140 racks) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One hall a night, 20 racks, 22:00 to 05:00, two crews. Work down the order. Leaking racks go first, then the longest in service in that hall. |   |   |   |   |   |   |   |   |   |   |
| A rack that starts leaking before its night moves to the top of the next night its hall is open. The last rack on that night drops to January. |   |   |   |   |   |   |   |   |   |   |
| Night of | Order | Hall | Rack | Asset tag | Model | Serial coming out | Why here in the order | Replacement serial | Replacement from | Done (initials, time) |
| 2026-12-14 | 1 | Hall 3 | H3-F17 | TDC-72227 | RM-42 | RM42-603301 | Leaking now, joint J5 (FM-2588) | RM42-604167 | Pedernales stock |   |
| 2026-12-14 | 2 | Hall 3 | H3-G08 | TDC-72267 | RM-42 | RM42-603391 | Leaking now, joint J3 (FM-2630) | RM42-604746 | Pedernales stock |   |
| 2026-12-14 | 3 | Hall 3 | H3-G21 | TDC-72293 | RM-42 | RM42-603379 | Leaking now, joint J2 (FM-2591) | RM42-604747 | Pedernales stock |   |
| 2026-12-14 | 4 | Hall 3 | H3-E20 | TDC-72179 | RM-42 | RM42-603172 | In service since 08/27 | RM42-604749 | Pedernales stock |   |
| 2026-12-14 | 5 | Hall 3 | H3-F11 | TDC-72213 | RM-42 | RM42-603273 | In service since 09/01 | RM42-604750 | Pedernales stock |   |
| 2026-12-14 | 6 | Hall 3 | H3-F12 | TDC-72216 | RM-42 | RM42-603275 | In service since 09/01 | RM42-604753 | Pedernales stock |   |
| 2026-12-14 | 7 | Hall 3 | H3-F13 | TDC-72218 | RM-42 | RM42-603289 | In service since 09/01 | RM42-604755 | Pedernales stock |   |
| 2026-12-14 | 8 | Hall 3 | H3-F15 | TDC-72222 | RM-42 | RM42-603296 | In service since 09/01 | RM42-604756 | Pedernales stock |   |
| 2026-12-14 | 9 | Hall 3 | H3-F16 | TDC-72225 | RM-42 | RM42-603299 | In service since 09/01 | RM42-604758 | Pedernales stock |   |
| 2026-12-14 | 10 | Hall 3 | H3-F18 | TDC-72230 | RM-42 | RM42-603302 | In service since 09/01 | RM42-604759 | Pedernales stock |   |
| 2026-12-14 | 11 | Hall 3 | H3-F19 | TDC-72233 | RM-42 | RM42-603304 | In service since 09/01 | RM42-604760 | Pedernales stock |   |
| 2026-12-14 | 12 | Hall 3 | H3-F21 | TDC-72239 | RM-42 | RM42-603271 | In service since 09/02 | RM42-604763 | Pedernales stock |   |
| 2026-12-14 | 13 | Hall 3 | H3-F22 | TDC-72240 | RM-42 | RM42-603278 | In service since 09/02 | RM42-604765 | Pedernales stock |   |
| 2026-12-14 | 14 | Hall 3 | H3-F23 | TDC-72243 | RM-42 | RM42-603294 | In service since 09/02 | RM42-604766 | Pedernales stock |   |
| 2026-12-14 | 15 | Hall 3 | H3-F24 | TDC-72244 | RM-42 | RM42-603306 | In service since 09/02 | RM42-604769 | Pedernales stock |   |
| 2026-12-14 | 16 | Hall 3 | H3-F25 | TDC-72246 | RM-42 | RM42-603279 | In service since 09/03 | RM42-604770 | Pedernales stock |   |
| 2026-12-14 | 17 | Hall 3 | H3-F26 | TDC-72247 | RM-42 | RM42-603282 | In service since 09/03 | RM42-604772 | Pedernales stock |   |
| 2026-12-14 | 18 | Hall 3 | H3-G01 | TDC-72249 | RM-42 | RM42-603284 | In service since 09/03 | RM42-604773 | Pedernales stock |   |
| 2026-12-14 | 19 | Hall 3 | H3-G03 | TDC-72256 | RM-42 | RM42-603288 | In service since 09/03 | RM42-604775 | Pedernales stock |   |
| 2026-12-14 | 20 | Hall 3 | H3-G04 | TDC-72259 | RM-42 | RM42-603297 | In service since 09/03 | RM42-604780 | Pedernales stock |   |
| 2026-12-15 | 1 | Hall 2 | H2-N16 | TDC-71508 | RM-48 | RM48-603344 | Leaking now, joint J6 (FM-2614) | RM48-604872 | Pedernales stock |   |
| 2026-12-15 | 2 | Hall 2 | H2-P15 | TDC-71577 | RM-48 | RM48-603232 | Leaking now, joint J3 (FM-2620) | RM48-604875 | Pedernales stock |   |
| 2026-12-15 | 3 | Hall 2 | H2-S02 | TDC-71653 | RM-48 | RM48-603434 | Leaking now, joint J1 (FM-2623) | RM48-604877 | Pedernales stock |   |
| 2026-12-15 | 4 | Hall 2 | H2-T09 | TDC-71729 | RM-48 | RM48-603506 | Leaking now, joint J1 (FM-2624) | RM48-604878 | Pedernales stock |   |
| 2026-12-15 | 5 | Hall 2 | H2-U01 | TDC-71768 | RM-48 | RM48-603627 | Leaking now, joint J5 (FM-2605) | RM48-604881 | Pedernales stock |   |
| 2026-12-15 | 6 | Hall 2 | H2-V03 | TDC-71819 | RM-48 | RM48-603757 | Leaking now, joint J3 (FM-2583) | RM48-604884 | Pedernales stock |   |
| 2026-12-15 | 7 | Hall 2 | H2-N04 | TDC-71479 | RM-48 | RM48-603236 | Leaking now, joint J1 (FM-2637) | RM48-604885 | Pedernales stock |   |
| 2026-12-15 | 8 | Hall 2 | H2-L17 | TDC-71391 | RM-48 | RM48-603171 | In service since 08/26 | RM48-604887 | Pedernales stock |   |
| 2026-12-15 | 9 | Hall 2 | H2-L19 | TDC-71397 | RM-48 | RM48-603154 | In service since 08/27 | RM48-604890 | Pedernales stock |   |
| 2026-12-15 | 10 | Hall 2 | H2-L20 | TDC-71399 | RM-48 | RM48-603168 | In service since 08/27 | RM48-604891 | Pedernales stock |   |
| 2026-12-15 | 11 | Hall 2 | H2-L22 | TDC-71404 | RM-48 | RM48-603176 | In service since 08/27; resealed in place 10/23 | RM48-604894 | Pedernales stock |   |
| 2026-12-15 | 12 | Hall 2 | H2-L23 | TDC-71405 | RM-48 | RM48-603184 | In service since 08/27 | RM48-604896 | Pedernales stock |   |
| 2026-12-15 | 13 | Hall 2 | H2-L25 | TDC-71411 | RM-48 | RM48-603158 | In service since 08/28 | RM48-604898 | Pedernales stock |   |
| 2026-12-15 | 14 | Hall 2 | H2-M02 | TDC-71421 | RM-48 | RM48-603182 | In service since 08/28 | RM48-604901 | Pedernales stock |   |
| 2026-12-15 | 15 | Hall 2 | H2-M10 | TDC-71436 | RM-48 | RM48-603233 | In service since 08/31 | RM48-604902 | Pedernales stock |   |
| 2026-12-15 | 16 | Hall 2 | H2-M23 | TDC-71462 | RM-48 | RM48-603311 | In service since 09/01 | RM48-604904 | Pedernales stock |   |
| 2026-12-15 | 17 | Hall 2 | H2-M25 | TDC-71464 | RM-48 | RM48-603323 | In service since 09/01 | RM48-604908 | Pedernales stock |   |
| 2026-12-15 | 18 | Hall 2 | H2-N02 | TDC-71471 | RM-48 | RM48-603334 | In service since 09/01 | RM48-604911 | Pedernales stock |   |
| 2026-12-15 | 19 | Hall 2 | H2-N05 | TDC-71481 | RM-48 | RM48-603342 | In service since 09/01 | RM48-604912 | Pedernales stock |   |
| 2026-12-15 | 20 | Hall 2 | H2-N07 | TDC-71487 | RM-48 | RM48-603347 | In service since 09/01; resealed in place 11/03 | RM48-604915 | Pedernales stock |   |
| 2026-12-16 | 1 | Hall 2 | H2-N14 | TDC-71502 | RM-48 | RM48-603330 | In service since 09/02; resealed in place 10/27 | RM48-604917 | Pedernales stock |   |
| 2026-12-16 | 2 | Hall 2 | H2-N20 | TDC-71517 | RM-48 | RM48-603353 | In service since 09/02 | RM48-604918 | Pedernales stock |   |
| 2026-12-16 | 3 | Hall 2 | H2-N23 | TDC-71527 | RM-48 | RM48-603230 | In service since 09/03 | RM48-603650 | Your shelf: Cage 3, shelf B |   |
| 2026-12-16 | 4 | Hall 2 | H2-N24 | TDC-71530 | RM-48 | RM48-603243 | In service since 09/03 | RM48-603670 | Your shelf: Cage 3, shelf A |   |
| 2026-12-16 | 5 | Hall 2 | H2-N26 | TDC-71539 | RM-48 | RM48-603250 | In service since 09/03 | RM48-603663 | Your shelf: Cage 3, shelf B |   |
| 2026-12-16 | 6 | Hall 2 | H2-P04 | TDC-71550 | RM-48 | RM48-603317 | In service since 09/03; resealed in place 11/02 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 7 | Hall 2 | H2-P05 | TDC-71552 | RM-48 | RM48-603320 | In service since 09/03 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 8 | Hall 2 | H2-P08 | TDC-71561 | RM-48 | RM48-603327 | In service since 09/03 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 9 | Hall 2 | H2-P16 | TDC-71578 | RM-48 | RM48-603239 | In service since 09/04 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 10 | Hall 2 | H2-P18 | TDC-71583 | RM-48 | RM48-603247 | In service since 09/04 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 11 | Hall 2 | H2-P20 | TDC-71589 | RM-48 | RM48-603259 | In service since 09/04 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 12 | Hall 2 | H2-P21 | TDC-71591 | RM-48 | RM48-603261 | In service since 09/04 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 13 | Hall 2 | H2-R13 | TDC-71622 | RM-48 | RM48-603405 | In service since 09/12 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 14 | Hall 2 | H2-R15 | TDC-71627 | RM-48 | RM48-603411 | In service since 09/12 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 15 | Hall 2 | H2-R16 | TDC-71628 | RM-48 | RM48-603420 | In service since 09/12 |   | Rework bench reseal, serial on the night's delivery note |   |
| 2026-12-16 | 16 | Hall 2 | H2-R17 | TDC-71630 | RM-48 | RM48-603424 | In service since 09/12; resealed in place 11/16 |   | Rework bench reseal, serial on the night's delivery note |   |

… (84 more rows in the original file)

**Sheet: Nights and stock**

| Nights and replacement stock |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue numbers are inputs. Change them and the rest follows. A unit resealed during the day is counted for the next working night, not the same night. |   |   |   |   |   |   |   |   |
| Opening stock with the right grease | RM-42 | RM-48 | Total |   |   |   |   |   |
| At Pedernales (102 built, 19 held) | 61 | 22 | 83 |   |   |   |   |   |
| On your shelf (33 held, 26 pulled) | 4 | 3 | 7 |   |   |   |   |   |
| Total | 65 | 25 | 90 |   |   |   |   |   |
| Night of | Hall | Model | Swaps planned | Rework bench output that day, RM-48 | Rework bench output that day, RM-42 | RM-48 on hand for the night | RM-42 on hand for the night | Left over after the night, same model |
| 2026-12-14 | Hall 3 | RM-42 | 20 | 12 | 0 | 25 | 65 | 45 |
| 2026-12-15 | Hall 2 | RM-48 | 20 | 12 | 0 | 37 | 45 | 17 |
| 2026-12-16 | Hall 2 | RM-48 | 20 | 12 | 0 | 29 | 45 | 9 |
| 2026-12-17 | Hall 2 | RM-48 | 20 | 12 | 0 | 21 | 45 | 1 |
| 2026-12-18 | Hall 3 | RM-42 | 20 | 12 | 0 | 13 | 45 | 25 |
| 2026-12-21 | Hall 2 | RM-48 | 20 | 12 | 0 | 25 | 25 | 5 |
| 2026-12-22 | Hall 3 | RM-42 | 20 | 0 | 12 | 17 | 25 | 5 |
| Total |   |   | 140 | 72 | 12 |   |   |   |
| Tightest night is Thu 12/17, with one RM-48 to spare. If the rework bench falls short, that night does fewer racks. A held unit never goes in to make up the number. |   |   |   |   |   |   |   |   |
| Spare stock for the freeze, 12/23 to 01/03 |   |   |   |   |   |   |   |   |
| RM-48 | 17 |   |   |   |   |   |   |   |
| RM-42 | 17 |   |   |   |   |   |   |   |
| January need and supply |   |   |   |   |   |   |   |   |
| Live racks left after 12/22 | 197 |   |   |   |   |   |   |   |
| Hall 4, before fill on 01/18 | 49 |   |   |   |   |   |   |   |
| Hall 2 positions capped since 11/19 (N17, P09, T06) | 3 |   |   |   |   |   |   |   |
| Total needed | 249 |   |   |   |   |   |   |   |
| Spare stock carried over | 34 |   |   |   |   |   |   |   |
| Rework bench, 12 a day, 10 working days 01/04 to 01/15 | 120 |   |   |   |   |   |   |   |
| New builds needed from Lines 1 and 2 by 01/15 | 95 |   |   |   |   |   |   |   |
| Lines 1 and 2 together averaged about 20 manifolds a working day from June to November, so this is about half their output for two weeks. |   |   |   |   |   |   |   |   |

**Sheet: After the freeze**

| What is left on live racks after 12/22 (197), provisional January order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Keep these under watch over the freeze. We re-rank in the first days of January on your leak tickets. Dates depend on new builds after our lines restart 01/04. |   |   |   |   |   |   |   |
| Hall 4 is separate: 49 racks, day work, on the Pull list. None may be filled first. |   |   |   |   |   |   |   |
| Night of | Order | Hall | Rack | Asset tag | Model | Serial coming out | Why here in the order |
| 2027-01-04 | 1 | Hall 2 | H2-V06 | TDC-71829 | RM-48 | RM48-603753 | In service since 10/04 |
| 2027-01-04 | 2 | Hall 2 | H2-V07 | TDC-71832 | RM-48 | RM48-603789 | In service since 10/04 |
| 2027-01-04 | 3 | Hall 2 | H2-V08 | TDC-71833 | RM-48 | RM48-603756 | In service since 10/05 |
| 2027-01-04 | 4 | Hall 2 | H2-V09 | TDC-71834 | RM-48 | RM48-603763 | In service since 10/05 |
| 2027-01-04 | 5 | Hall 2 | H2-V10 | TDC-71836 | RM-48 | RM48-603769 | In service since 10/05 |
| 2027-01-04 | 6 | Hall 2 | H2-V11 | TDC-71837 | RM-48 | RM48-603772 | In service since 10/05 |
| 2027-01-04 | 7 | Hall 2 | H2-V12 | TDC-71839 | RM-48 | RM48-603775 | In service since 10/05 |
| 2027-01-04 | 8 | Hall 2 | H2-V14 | TDC-71845 | RM-48 | RM48-603783 | In service since 10/05 |
| 2027-01-04 | 9 | Hall 2 | H2-V15 | TDC-71846 | RM-48 | RM48-603786 | In service since 10/05 |
| 2027-01-04 | 10 | Hall 2 | H2-V16 | TDC-71849 | RM-48 | RM48-603792 | In service since 10/05 |
| 2027-01-04 | 11 | Hall 2 | H2-P03 | TDC-71549 | RM-48 | RM48-603170 | In service since 10/12 |
| 2027-01-04 | 12 | Hall 2 | H2-V23 | TDC-71865 | RM-48 | RM48-604042 | In service since 10/21 |
| 2027-01-04 | 13 | Hall 2 | H2-P22 | TDC-71593 | RM-48 | RM48-603180 | In service since 10/24 |
| 2027-01-04 | 14 | Hall 2 | H2-V05 | TDC-71827 | RM-48 | RM48-603177 | In service since 10/28 |
| 2027-01-04 | 15 | Hall 2 | H2-W12 | TDC-71890 | RM-48 | RM48-603517 | In service since 10/29 |
| 2027-01-04 | 16 | Hall 2 | H2-T12 | TDC-71737 | RM-48 | RM48-603244 | In service since 11/09 |
| 2027-01-04 | 17 | Hall 2 | H2-N09 | TDC-71493 | RM-48 | RM48-603265 | In service since 11/13 |
| 2027-01-04 | 18 | Hall 2 | H2-X09 | TDC-71934 | RM-48 | RM48-603773 | In service since 11/14 |
| 2027-01-04 | 19 | Hall 2 | H2-S19 | TDC-71694 | RM-48 | RM48-603253 | In service since 11/18 |
| 2027-01-04 | 20 | Hall 2 | H2-U02 | TDC-71773 | RM-48 | RM48-603314 | In service since 11/18 |
| 2027-01-05 | 1 | Hall 2 | H2-N25 | TDC-71536 | RM-48 | RM48-603234 | In service since 11/19 |
| 2027-01-05 | 2 | Hall 2 | H2-L21 | TDC-71402 | RM-48 | RM48-603263 | In service since 11/22 |
| 2027-01-05 | 3 | Hall 2 | H2-S08 | TDC-71668 | RM-48 | RM48-603151 | In service since 11/22 |
| 2027-01-05 | 4 | Hall 2 | H2-V13 | TDC-71842 | RM-48 | RM48-603418 | In service since 11/27 |
| 2027-01-05 | 5 | Hall 2 | H2-R20 | TDC-71639 | RM-48 | RM48-603428 | In service since 11/29 |
| 2027-01-05 | 6 | Hall 2 | H2-T19 | TDC-71753 | RM-48 | RM48-603312 | In service since 11/29 |
| 2027-01-05 | 7 | Hall 2 | H2-N08 | TDC-71490 | RM-48 | RM48-603333 | In service since 11/30 |
| 2027-01-05 | 8 | Hall 2 | H2-P19 | TDC-71588 | RM-48 | RM48-603489 | In service since 11/30 |
| 2027-01-05 | 9 | Hall 2 | H2-V17 | TDC-71852 | RM-48 | RM48-603439 | In service since 11/30 |
| 2027-01-05 | 10 | Hall 2 | H2-M01 | TDC-71420 | RM-48 | RM48-603357 | In service since 12/02 |
| 2027-01-05 | 11 | Hall 2 | H2-U09 | TDC-71790 | RM-48 | RM48-603435 | In service since 12/03 |
| 2027-01-05 | 12 | Hall 2 | H2-R14 | TDC-71625 | RM-48 | RM48-603596 | In service since 12/04 |
| 2027-01-05 | 13 | Hall 2 | H2-L16 | TDC-71390 | RM-48 | RM48-603634 | In service since 12/05 |
| 2027-01-06 | 1 | Hall 3 | H3-J21 | TDC-72402 | RM-42 | RM42-603742 | In service since 10/04 |
| 2027-01-06 | 2 | Hall 3 | H3-J22 | TDC-72405 | RM-42 | RM42-603708 | In service since 10/05 |
| 2027-01-06 | 3 | Hall 3 | H3-J23 | TDC-72406 | RM-42 | RM42-603725 | In service since 10/05 |
| 2027-01-06 | 4 | Hall 3 | H3-J24 | TDC-72409 | RM-42 | RM42-603728 | In service since 10/05 |
| 2027-01-06 | 5 | Hall 3 | H3-J25 | TDC-72412 | RM-42 | RM42-603745 | In service since 10/05 |
| 2027-01-06 | 6 | Hall 3 | H3-J26 | TDC-72413 | RM-42 | RM42-603746 | In service since 10/05 |
| 2027-01-06 | 7 | Hall 3 | H3-K01 | TDC-72416 | RM-42 | RM42-603705 | In service since 10/06 |
| 2027-01-06 | 8 | Hall 3 | H3-K03 | TDC-72423 | RM-42 | RM42-603716 | In service since 10/06 |
| 2027-01-06 | 9 | Hall 3 | H3-K04 | TDC-72424 | RM-42 | RM42-603717 | In service since 10/06 |
| 2027-01-06 | 10 | Hall 3 | H3-K05 | TDC-72425 | RM-42 | RM42-603719 | In service since 10/06 |
| 2027-01-06 | 11 | Hall 3 | H3-K06 | TDC-72427 | RM-42 | RM42-603721 | In service since 10/06 |
| 2027-01-06 | 12 | Hall 3 | H3-K07 | TDC-72428 | RM-42 | RM42-603734 | In service since 10/06 |
| 2027-01-06 | 13 | Hall 3 | H3-K08 | TDC-72429 | RM-42 | RM42-603739 | In service since 10/06 |
| 2027-01-06 | 14 | Hall 3 | H3-K11 | TDC-72436 | RM-42 | RM42-603796 | In service since 10/09 |
| 2027-01-06 | 15 | Hall 3 | H3-K12 | TDC-72437 | RM-42 | RM42-603799 | In service since 10/09 |
| 2027-01-06 | 16 | Hall 3 | H3-K13 | TDC-72440 | RM-42 | RM42-603802 | In service since 10/09 |
| 2027-01-06 | 17 | Hall 3 | H3-K22 | TDC-72459 | RM-42 | RM42-603800 | In service since 10/10 |
| 2027-01-06 | 18 | Hall 3 | H3-L01 | TDC-72468 | RM-42 | RM42-603831 | In service since 10/10 |
| 2027-01-06 | 19 | Hall 3 | H3-L02 | TDC-72470 | RM-42 | RM42-603983 | In service since 10/14 |
| 2027-01-06 | 20 | Hall 3 | H3-L03 | TDC-72472 | RM-42 | RM42-603999 | In service since 10/14 |
| 2027-01-07 | 1 | Hall 3 | H3-L04 | TDC-72473 | RM-42 | RM42-604010 | In service since 10/14 |
| 2027-01-07 | 2 | Hall 3 | H3-L05 | TDC-72475 | RM-42 | RM42-603990 | In service since 10/15 |
| 2027-01-07 | 3 | Hall 3 | H3-L06 | TDC-72477 | RM-42 | RM42-603996 | In service since 10/15 |

… (141 more rows in the original file)

**Sheet: Shelf spares**

| Your 33 shelf spares: pull 26, keep 7 |   |   |   |   |   |
|---|---|---|---|---|---|
| Tag the 26 today so nobody fits one in a hurry. |   |   |   |   |   |
| Serial | Model | Location | Bag | What to do | Why |
| RM42-602922 | RM-42 | Cage 3, shelf A | sealed bag | KEEP, good to install | Right grease |
| RM42-603447 | RM-42 | Cage 3, shelf A | bag opened | PULL | Built 08/27/2026 on Line 2 with WL-2 |
| RM42-604108 | RM-42 | Cage 3, shelf A | sealed bag | PULL | Built 10/09/2026 on Line 2 with WL-2 |
| RM48-603624 | RM-48 | Cage 3, shelf A | sealed bag | PULL | Built 09/09/2026 on Line 2 with WL-2; fully resealed at our rework bench 09/14 with WL-2 (R26-0524) |
| RM48-603670 | RM-48 | Cage 3, shelf A | sealed bag | KEEP, good to install | Right grease |
| RM48-603695 | RM-48 | Cage 3, shelf A | sealed bag | PULL | Built 09/14/2026 on Line 1 with WL-2 |
| RM48-603766 | RM-48 | Cage 3, shelf A | sealed bag | PULL | Built 09/17/2026 on Line 1 with WL-2 |
| RM42-602817 | RM-42 | Cage 3, shelf B | sealed bag | KEEP, good to install | Right grease. Also on the torque list |
| RM42-603034 | RM-42 | Cage 3, shelf B | sealed bag | KEEP, good to install | Right grease |
| RM42-603446 | RM-42 | Cage 3, shelf B | sealed bag | KEEP, good to install | Right grease |
| RM42-603648 | RM-42 | Cage 3, shelf B | sealed bag | PULL | Built 09/10/2026 on Line 2 with WL-2 |
| RM42-603730 | RM-42 | Cage 3, shelf B | sealed bag | PULL | Built 09/16/2026 on Line 2 with WL-2 |
| RM42-603733 | RM-42 | Cage 3, shelf B | sealed bag | PULL | Built 09/16/2026 on Line 2 with WL-2 |
| RM42-603758 | RM-42 | Cage 3, shelf B | sealed bag | PULL | Built 09/17/2026 on Line 2 with WL-2 |
| RM42-603764 | RM-42 | Cage 3, shelf B | sealed bag | PULL | Built 09/17/2026 on Line 2 with WL-2 |
| RM42-603814 | RM-42 | Cage 3, shelf B | sealed bag | PULL | Built 09/21/2026 on Line 2 with WL-2; fully resealed at our rework bench 09/28 with WL-2 (R26-0548) |
| RM42-603914 | RM-42 | Cage 3, shelf B | sealed bag | PULL | Built 09/28/2026 on Line 2 with WL-2 |
| RM48-603242 | RM-48 | Cage 3, shelf B | sealed bag | PULL | Built 08/14/2026 on Line 1 with the right grease; end cap joint redone at our rework bench 09/19 with WL-2 (R26-0536) |
| RM48-603429 | RM-48 | Cage 3, shelf B | sealed bag | PULL | Built 08/26/2026 on Line 2 with WL-2 |
| RM48-603523 | RM-48 | Cage 3, shelf B | sealed bag | PULL | Built 09/01/2026 on Line 2 with WL-2; fully resealed at our rework bench 09/30 with WL-2 (R26-0553) |
| RM48-603609 | RM-48 | Cage 3, shelf B | sealed bag | PULL | Built 09/08/2026 on Line 2 with WL-2 |
| RM48-603650 | RM-48 | Cage 3, shelf B | sealed bag | KEEP, good to install | Right grease |
| RM48-603663 | RM-48 | Cage 3, shelf B | sealed bag | KEEP, good to install | Right grease |
| RM48-603684 | RM-48 | Cage 3, shelf B | sealed bag | PULL | Built 09/14/2026 on Line 1 with WL-2 |
| RM48-603762 | RM-48 | Cage 3, shelf B | sealed bag | PULL | Built 09/17/2026 on Line 1 with WL-2 |
| RM42-603545 | RM-42 | Cage 3, shelf C | sealed bag | PULL | Built 09/02/2026 on Line 2 with WL-2 |
| RM42-603593 | RM-42 | Cage 3, shelf C | sealed bag | PULL | Built 09/08/2026 on Line 2 with WL-2; fully resealed at our rework bench 09/10 with WL-2 (R26-0521) |
| RM42-603795 | RM-42 | Cage 3, shelf C | bag opened | PULL | Built 09/19/2026 on Line 1 with WL-2 |
| RM42-604100 | RM-42 | Cage 3, shelf C | sealed bag | PULL | Built 10/09/2026 on Line 2 with WL-2 |
| RM42-604102 | RM-42 | Cage 3, shelf C | sealed bag | PULL | Built 10/09/2026 on Line 2 with WL-2 |
| RM48-603636 | RM-48 | Cage 3, shelf C | sealed bag | PULL | Built 09/09/2026 on Line 2 with WL-2 |
| RM48-603692 | RM-48 | Cage 3, shelf C | sealed bag | PULL | Built 09/14/2026 on Line 1 with WL-2 |
| RM48-603759 | RM-48 | Cage 3, shelf C | sealed bag | PULL | Built 09/17/2026 on Line 1 with WL-2 |

**Sheet: Torque list (stay in)**

| Right grease, but tightened with torque wrench TW-118 (69). These stay in. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TW-118 was found 9.7% low on 10/19/2026. Joints may be at about 21.7 N·m against a drawing minimum of 22. None of the 68 in service has leaked at a joint. |   |   |   |   |   |   |
| Listed because the Supplier Quality Agreement (6.2 and 8.2) requires us to tell you and ask for a concession. Please do not retorque them. |   |   |   |   |   |   |
| Serial | Model | Hall | Rack or shelf | Asset tag | Filled | Built |
| RM42-603107 | RM-42 | Hall 1 | H1-E21 | TDC-70371 | 2026-08-20 | 2026-08-06 |
| RM42-603111 | RM-42 | Hall 1 | H1-E22 | TDC-70374 | 2026-08-20 | 2026-08-06 |
| RM42-603114 | RM-42 | Hall 1 | H1-E23 | TDC-70377 | 2026-08-20 | 2026-08-06 |
| RM42-603130 | RM-42 | Hall 1 | H1-F01 | TDC-70386 | 2026-08-20 | 2026-08-07 |
| RM42-603132 | RM-42 | Hall 1 | H1-F02 | TDC-70388 | 2026-08-20 | 2026-08-07 |
| RM42-603112 | RM-42 | Hall 1 | H1-F07 | TDC-70399 | 2026-08-21 | 2026-08-06 |
| RM42-603127 | RM-42 | Hall 1 | H1-F08 | TDC-70400 | 2026-08-21 | 2026-08-07 |
| RM42-603109 | RM-42 | Hall 1 | H1-F10 | TDC-70403 | 2026-08-22 | 2026-08-06 |
| RM42-603136 | RM-42 | Hall 1 | H1-F12 | TDC-70405 | 2026-08-22 | 2026-08-07 |
| RM42-603133 | RM-42 | Hall 1 | H1-L05 | TDC-70664 | 2026-11-20 | 2026-08-07 |
| RM48-602960 | RM-48 | Hall 2 | H2-K01 | TDC-71312 | 2026-08-11 | 2026-07-28 |
| RM48-602987 | RM-48 | Hall 2 | H2-K03 | TDC-71315 | 2026-08-11 | 2026-07-29 |
| RM48-602999 | RM-48 | Hall 2 | H2-K04 | TDC-71318 | 2026-08-11 | 2026-07-30 |
| RM48-602963 | RM-48 | Hall 2 | H2-K05 | TDC-71319 | 2026-08-12 | 2026-07-28 |
| RM48-602965 | RM-48 | Hall 2 | H2-K06 | TDC-71320 | 2026-08-12 | 2026-07-28 |
| RM48-602982 | RM-48 | Hall 2 | H2-K10 | TDC-71330 | 2026-08-12 | 2026-07-29 |
| RM48-602989 | RM-48 | Hall 2 | H2-K11 | TDC-71332 | 2026-08-12 | 2026-07-29 |
| RM48-602961 | RM-48 | Hall 2 | H2-K14 | TDC-71338 | 2026-08-13 | 2026-07-28 |
| RM48-602968 | RM-48 | Hall 2 | H2-K15 | TDC-71341 | 2026-08-13 | 2026-07-28 |
| RM48-602981 | RM-48 | Hall 2 | H2-K17 | TDC-71343 | 2026-08-13 | 2026-07-29 |
| RM48-602985 | RM-48 | Hall 2 | H2-K18 | TDC-71345 | 2026-08-13 | 2026-07-29 |
| RM48-603053 | RM-48 | Hall 2 | H2-K22 | TDC-71353 | 2026-08-19 | 2026-08-03 |
| RM48-603091 | RM-48 | Hall 2 | H2-K24 | TDC-71355 | 2026-08-19 | 2026-08-05 |
| RM48-603092 | RM-48 | Hall 2 | H2-K25 | TDC-71356 | 2026-08-19 | 2026-08-05 |
| RM48-603066 | RM-48 | Hall 2 | H2-L02 | TDC-71360 | 2026-08-20 | 2026-08-04 |
| RM48-603071 | RM-48 | Hall 2 | H2-L03 | TDC-71362 | 2026-08-20 | 2026-08-04 |
| RM48-603089 | RM-48 | Hall 2 | H2-L06 | TDC-71368 | 2026-08-20 | 2026-08-05 |
| RM48-603094 | RM-48 | Hall 2 | H2-L07 | TDC-71369 | 2026-08-20 | 2026-08-05 |
| RM48-603067 | RM-48 | Hall 2 | H2-L11 | TDC-71379 | 2026-08-21 | 2026-08-04 |
| RM48-603069 | RM-48 | Hall 2 | H2-L12 | TDC-71380 | 2026-08-21 | 2026-08-04 |
| RM48-603087 | RM-48 | Hall 2 | H2-L15 | TDC-71385 | 2026-08-21 | 2026-08-05 |
| RM48-603063 | RM-48 | Hall 2 | H2-R06 | TDC-71612 | 2026-09-18 | 2026-08-04 |
| RM42-602860 | RM-42 | Hall 3 | H3-C11 | TDC-72056 | 2026-08-08 | 2026-07-21 |
| RM42-602832 | RM-42 | Hall 3 | H3-C14 | TDC-72060 | 2026-08-09 | 2026-07-20 |
| RM42-602838 | RM-42 | Hall 3 | H3-C15 | TDC-72063 | 2026-08-09 | 2026-07-20 |
| RM42-602858 | RM-42 | Hall 3 | H3-C17 | TDC-72069 | 2026-08-09 | 2026-07-21 |
| RM42-602917 | RM-42 | Hall 3 | H3-C19 | TDC-72072 | 2026-08-09 | 2026-07-24 |
| RM42-602920 | RM-42 | Hall 3 | H3-C20 | TDC-72073 | 2026-08-09 | 2026-07-24 |
| RM42-602921 | RM-42 | Hall 3 | H3-C21 | TDC-72075 | 2026-08-09 | 2026-07-24 |
| RM42-602939 | RM-42 | Hall 3 | H3-C22 | TDC-72076 | 2026-08-09 | 2026-07-27 |
| RM42-602833 | RM-42 | Hall 3 | H3-C26 | TDC-72085 | 2026-08-10 | 2026-07-20 |
| RM42-602841 | RM-42 | Hall 3 | H3-D01 | TDC-72087 | 2026-08-10 | 2026-07-20 |
| RM42-602852 | RM-42 | Hall 3 | H3-D02 | TDC-72088 | 2026-08-10 | 2026-07-21 |
| RM42-602854 | RM-42 | Hall 3 | H3-D03 | TDC-72091 | 2026-08-10 | 2026-07-21 |
| RM42-602857 | RM-42 | Hall 3 | H3-D04 | TDC-72094 | 2026-08-10 | 2026-07-21 |
| RM42-602924 | RM-42 | Hall 3 | H3-D08 | TDC-72101 | 2026-08-10 | 2026-07-24 |
| RM42-602936 | RM-42 | Hall 3 | H3-D09 | TDC-72103 | 2026-08-10 | 2026-07-27 |
| RM42-602941 | RM-42 | Hall 3 | H3-D10 | TDC-72104 | 2026-08-10 | 2026-07-27 |
| RM42-602944 | RM-42 | Hall 3 | H3-D11 | TDC-72107 | 2026-08-10 | 2026-07-27 |
| RM42-602914 | RM-42 | Hall 3 | H3-D14 | TDC-72114 | 2026-08-11 | 2026-07-24 |
| RM42-602916 | RM-42 | Hall 3 | H3-D15 | TDC-72117 | 2026-08-11 | 2026-07-24 |
| RM42-602943 | RM-42 | Hall 3 | H3-D20 | TDC-72128 | 2026-08-11 | 2026-07-27 |
| RM42-603006 | RM-42 | Hall 3 | H3-D24 | TDC-72138 | 2026-08-17 | 2026-07-30 |
| RM42-603026 | RM-42 | Hall 3 | H3-D26 | TDC-72141 | 2026-08-17 | 2026-07-31 |
| RM42-603027 | RM-42 | Hall 3 | H3-E01 | TDC-72144 | 2026-08-17 | 2026-07-31 |
| RM42-603049 | RM-42 | Hall 3 | H3-E04 | TDC-72151 | 2026-08-17 | 2026-08-03 |

… (13 more rows in the original file)
