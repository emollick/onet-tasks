# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## W41\_build\_instruction\_PO26-0611.pdf

[Open the file](output/W41_build_instruction_PO26-0611.pdf) · PDF, 133 KB

```
--- page 1 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 1
W41 harness, S/N 003 to 006: nine decisions for Katherine Kowalski
Oildale Interconnect Co. Build instruction for PO 26-0611, line 3. For your review on Friday, June 12, 2026.
We recommend Yes on every line. With nine Yes answers on Friday, all four sets ship on Friday, July 17. There are no spare days. Build and test take 14 working days (July 3 is
closed), so every part must be here on Friday, June 26. One order cannot wait for your answer: line 1 goes out on Wednesday, June 10.
Please approve
Why
Effect on July 17
Answer
1
P22 and P24: use D38999/26WA35SA in
place of 26WA35SN.
Your ICD, read off the units, has SG2 and SG4 as key A. The
schematic calls key N for all four bridges. A key N plug will not
mate with them.
Yes: none, with the order placed June 10. We plan
to place it then, before you answer ($246.50).
Ordered Friday, the job ships July 21. No: SG2 and
SG4 cannot be connected.
Yes
No
2
TX power at P5: splice a 20 AWG tail, about
15 in. long, onto C222 and C223.
P5 has size 20 contacts. They take 20 AWG at most, and the wire
is 18 AWG. Your spec (3.7) needs approval for the splice and for
the smaller wire. 20 AWG all the way gives 25.9 V at J5, below
the 26.2 V limit. With tails it is 26.5 V, or 26.3 V with the pod at
160 F.
Yes: none. No: P5 cannot be wired, so no set can
ship.
Yes
No
3
Ship W41B with P5 off. Your crew fits it
after the TX branch is through Rib 3, then
retests six circuits.
The Rib 3 grommet is .63 clear. P5 is shell 11, about 1 in. across,
and the rib cannot be reworked. We run final test with P5 fitted,
then take it off. That voids those six results (5.4), so your crew
needs a 500 V insulation tester. Steps are in section 13.
Yes: none. No: the harness cannot be installed as
drawn.
Yes
No
4
W41B-2 S/N 006 only: M27500-22SB4T23
for its seven four-conductor cables.
The job needs 627 ft of the 24 AWG cable. We have 634 ft with
certificates, but in three lots. Under your one-lot rule (3.2) they
cover seven of the eight assemblies. The 22 AWG is one certified
lot, larger wire, same pins, .139 OD.
Yes: none. No: new 24 AWG takes 10 weeks. S/N
006 ships about September 10 and misses its
August 17 pod. Or waive 3.2 for this one assembly
and we re-plan the cuts: it fits, with under 7 ft to
spare.
Yes
No
5
Type K contacts in cavities 1 to 8 of P2,
J11 and P11 (Chromel for +, Alumel for -).
The schematic names no contacts. The ICD has type K at J2.
Standard contacts at the bulkhead would add an error about
equal to the temperature difference across the connector, and the
whole budget is 2.0 F.
Yes: none if we have it by end of day Friday. Each
working day later moves the ship date a day. No:
thermocouple channels will likely be out of budget.
Yes
No
6
Confirm the pods and the A1 setup: S/N
003 and 004 go in pods before pod 3. S/N
005 and 006 go in pod 3 or later, with PT3
read on input 12.
The ECN moves PT3 to P1-47/48. ICD Rev D still shows PT3 on
input 11 and input 12 as not assigned. In a long-tail pod a -1
harness is 52 in. short at ACC4, and PT3 lands on a retired input.
Yes: none. No: tell us which serial numbers
change before June 29, when we cut. Lengths and
the cable plan change.
Yes
No
7
Get all 16 mini plugs here by June 26, with
certificates, and add two spares.
They complete the kit, and the job is not released without them.
Sixteen is the exact count.
Yes: none. Each working day late moves the ship
date a day.
Yes
No
8
Pack mini plugs in foam, and the loose P5
contacts in a capped tube.
Your spec (6.1) wants a cap on every connector. There is no cap
for a mini plug in our stock or on the quote.
Yes: none. No: send caps with the mini plugs.
Yes
No
9
Agree now that complete sets may ship as
they are ready, S/N 003 to 005 first.
The PO (term 3) needs this in writing before the ship date. With
no spare days, one late part could hold all four. Only 003 to 005
are needed for July 20.
Yes: protects July 17 for the sets you need first.
No: everything waits for the last part.
Yes
No
Approved by: ______________________________    Date: ______________      Pages 2 on are for the floor and for your installation crew (section 13).

--- page 2 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 2
1. What we are building
Four sets. Each set is one W41A (fuselage) and one W41B (pod), joined at the pylon bulkhead. Use this with the workbook
W41_build_package_PO26-0611.xlsx. Sheet numbers below refer to it. This instruction assumes nine Yes answers on page
one. If any answer is No, stop and see the lead.
S/N 003
S/N 004
S/N 005
S/N 006
Mark the halves
7240-W41A-1
7240-W41B-1
7240-W41A-1
7240-W41B-1
7240-W41A-2
7240-W41B-2
7240-W41A-2
7240-W41B-2
PT3 SIG+ / SIG- at P1
44 / 45
44 / 45
47 / 48
47 / 48
Empty at P1 instead
47, 48
47, 48
44, 45
44, 45
N7 to N8
30 in.
30 in.
44 in.
44 in.
P34 and P43 branches
21 and 44 in.
21 and 44 in.
59 and 71 in.
59 and 71 in.
C212, C215, C219 cut
207, 230, 239 in.
207, 230, 239 in.
259, 271, 253 in.
259, 271, 253 in.
Four-conductor cable, W41B
24 AWG
24 AWG
24 AWG
22 AWG, reel NEW-C
Amber is what changes. Every other pin, color and length is the same on all four sets.
Where the documents disagree, and what this build does
Documents
Disagreement
This build
Schematic sh. 1 / ICD 5
Schematic has P22 and P24 as key N. ICD has SG2 and
SG4 as key A.
Key A. The ICD ranks higher for anything that
mates (spec 1.2). Decision 1.
Schematic sh. 1 and 4
18 AWG wire into size 20 cavities at P5-A and P5-B.
20 AWG tails. Decision 2.
Layout sh. 3 / spec 5.4, 6.1
P5 cannot pass the Rib 3 grommet with the harness
finished, tested and capped.
P5 ships loose and is fitted in the pod. Decision 3.
ECN item 4 / ICD 2
ECN puts PT3 on P1-47/48. ICD Rev D calls those pins
not assigned.
ECN, on S/N 005 and 006. The ICD needs a
revision. Decision 6.
ICD 2 / schematic sh. 4
ICD has type K contacts in J2. The schematic gives no
contact part numbers.
Type K at P2, and at J11 and P11 as well.
Decision 5.
Spec 3.2 / our stock
One lot per assembly. No lot mix covers all eight.
22 AWG cable in one assembly. Decision 4.
Schematic cable table
"Type K TSP", no part number.
TCK-24-TSP, the type K shielded pair we stock.
Close these before release to the floor (Oildale)
The documents we were given do not hold these values. The lead or Quality fills them in. None needs a Cinder Mesa decision.
Item
Why it matters
Value
By
Test adapters for all 16 connector
part numbers
The tool register lists the 256 point tester but no mating adapters.
Order now if we have none: keyed parts take 8 to 12 working days.
Crimp selector numbers
Read from each positioner data plate. Enter in section 3.
In section 3
TCC type K contacts: positioner,
setting, pull limit
We assume they crimp like M39029 22D contacts and meet the 8 lbf
shop limit. Get the maker's data sheet.
Backshell torque, shells 09, 11, 17,
19
BS-38xx-S maker's data. Torque wrench OI-T-061.
OI-T-047 thermocouple simulator
Calibration ends July 31. Good for July 17. Recalibrate first if a set
slips into August. OI-T-044 and OI-T-046 end August 30.

--- page 3 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 3
2. Plan and kit
Two assemblers, A and B. The split below fills the 14 working days that WI-20 allows. It is a plan, not measured times. Print one
copy of sections 5 to 12 for each set and write the serial number on it: S/N ________
Dates
Work
Who
Mon June 29, Tue June 30
Kit check, crimp samples, cut and mark all 184 pieces and the tails
A cuts, B marks and bags
Wed July 1 to Mon July 6
Four W41A, one board each. Shop closed Friday, July 3
A: 003, 005. B: 004, 006
Tue July 7 to Mon July 13
Four W41B, one at a time, on both boards joined. Order 003, 004, 005, 006
A: bulkhead end. B: pod ends
Tue July 14, Wed July 15
Inspection and test, all eight
A tests, B reworks and
records
Thu July 16
Take P5 off, build P5 kits, paperwork
Both
Fri July 17
Pack and ship
Both
Kit check
Step
Do this
Initials
2.1
Check the kit against sheet 3b. The kit is complete when every line on sheet 3c and the 16 mini plugs are here.
Do not cut before that.
2.2
Check every connector by its full part number. The last letter is the key. P22 and P24 end in SA. P21 and P23
end in SN. P4 ends in PN and P12 in PA. P3 ends in PA and P13 in PB. J12 ends in SA and J13 in SB. P2 and
P11 are the same part.
2.3
Type K contacts: try each lot with a magnet. Alumel is drawn to it, Chromel is not. Keep them in two marked
trays.
2.4
Check each reel number and lot against the table in section 4. Tag these and keep them off the bench: R-0359
(no certificate), R-0431 and R-0444 (other work orders), R-0438 (type J). Leave at least 120 ft on R-0405.
2.5
Measure and write down: backshell BS-3817-S, length behind the P1 rear face ______ in. (2.4 max). Splice
length: red ______ blue ______ yellow ______ in. (1.2 max). Solder sleeve lead ______ in. (4 min). P5 across
the coupling ring ______ in. TUBE-050 outside ______ in. If one is outside its limit, see the lead before section
6.

--- page 4 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 4
3. Crimp samples and tools
Pull three of each line before any production crimp. Use offcuts. If one pulls below the minimum, stop, fix the tool or setting and
pull three more. Keep this page: it is the crimp record that ships with the job.
Contact
AWG
Used at
Frame, S/N
Positioner
Sel.
Min
lbf
1
2
3
M39029/58-360
24
P1, P10 conductors
AFM8, OI-T-021, 60418
K42 (M22520/2-09),
OI-T-026
8
M39029/58-360
22
Tails at P1; shield leads at
P2, P10, P11
AFM8, OI-T-021, 60418
K42 (M22520/2-09),
OI-T-026
12
TCC-22D-P-CR
24
P2, P11 odd cavities 1-7
AFM8, OI-T-021, 60418
K42 (M22520/2-09),
OI-T-026 *
8
TCC-22D-P-AL
24
P2, P11 even cavities 2-8
AFM8, OI-T-021, 60418
K42 (M22520/2-09),
OI-T-026 *
8
M39029/56-348
24
J10, P21-P43 conductors
AFM8, OI-T-022, 61277
K40 (M22520/2-07),
OI-T-024
8
M39029/56-348
22
Shield leads at J10, J11; S/N
006 22 AWG conductors
AFM8, OI-T-022, 61277
K40 (M22520/2-07),
OI-T-024
12
TCC-22D-S-CR
24
J11 odd cavities 1-7
AFM8, OI-T-022, 61277
K40 (M22520/2-07),
OI-T-024 *
8
TCC-22D-S-AL
24
J11 even cavities 2-8
AFM8, OI-T-022, 61277
K40 (M22520/2-07),
OI-T-024 *
8
M39029/58-363
22
P3, P13
AFM8, OI-T-022, 61277
K43 (M22520/2-10),
OI-T-027
12
M39029/56-351
22
J13; P5 cavities C to F
AFM8, OI-T-022, 61277
K43 (M22520/2-10),
OI-T-027
12
M39029/56-351
20
P5 cavities A, B (20 AWG
tails)
AFM8, OI-T-022, 61277
K43 (M22520/2-10),
OI-T-027
20
M39029/58-364
18
P4, P12
AF8, OI-T-011, 114207
TH163
(M22520/1-04),
OI-T-014
32
M39029/56-352
18
J12
AF8, OI-T-011, 114207
TH163
(M22520/1-04),
OI-T-014
32
* Confirm against the maker's data sheet (section 1). Pull tester OI-T-041, S/N PT-226. Splices: AD-1377, OI-T-031, S/N 3309, nest color to
match the splice. Do not use OI-T-012: its calibration ran out on May 29. Heads TH1A, K13-1 and K41 are not for this job.
4. Cut and mark
Step
Do this
Initials
4.1
Cut from sheet 2b, reel by reel, top line first. It gives reel, lot, serial number and length for each of the 184
pieces. One piece, one reel. Sign each line.
4.2
Lot K25-0907 (W41A 003 and 004) has no spare four-conductor piece, and R-0433 (type K) has 6 ft left
over. If a cut goes bad, stop and see the lead. Never swap in cable from another lot and never splice to recover
length.
4.3
Cut tails. Per W41A: seven of M22759/32-22-9, 20 in., marked T30, T31, T38, T39, T50, T51, T52. Per W41B:
two of M22759/16-20-9, 18 in., marked C222T and C223T.
4.4
Slide printed markers on both ends of every piece now: MKR-187 on shielded cable, MKR-125 on single wires.
Finished position is within 6 in. of each end. Shrink them after the end is stripped. No handwriting.
4.5
Bag by assembly. Tag each bag with part number, serial number and the lots below.

--- page 5 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 5
Assembly
Four-conductor
Three-conductor, 24
AWG
Pair, 22 AWG
Type K pair
W41A-1 003
K25-0907
R-0440, R-0446
K25-0877
R-0427
K24-1390
R-0399
TK-8841
R-0371
W41B-1 003
K25-0318
R-0417, R-0418
K25-0877
R-0427
K24-1390
R-0399
TK-9027
R-0433
W41A-1 004
K25-0907
R-0440
K25-0611
R-0412
K24-1390
R-0399
TK-9027
R-0433
W41B-1 004
K25-0318
R-0417, R-0418
K25-0611
R-0412
K24-1390
R-0399
TK-9027
R-0433
W41A-2 005
K24-1162
R-0388, R-0391
K25-0611
R-0412
NEW-B
TK-8841
R-0371
W41B-2 005
K24-1162
R-0388, R-0391, R-0402
K25-0611
R-0412
NEW-B
TK-8841
R-0371
W41A-2 006
K24-1162
R-0388, R-0391, R-0402
NEW-A
K24-1390
R-0399
TK-8841
R-0371
W41B-2 006
NEW-C
NEW-A
NEW-B
TK-8841
R-0371
Bold is the maker's lot, then our reels. Pair, 24 AWG: reel R-0405, lot K25-0442, all assemblies. 18 AWG wire: reel R-0420, lot H18-6023, all.
NEW-A, NEW-B and NEW-C are the cables on order: write in the lot when they arrive. A __________ B __________ C __________
Cut lengths, inches
W41A, all serial numbers: C101 to C115: 121. C116 to C119: 117. C120, C121: 121. C122, C123: 120. W41B:
Cable
-1
-2
Cable
-1
-2
Cable
-1
-2
Cable
-1
-2
C201
90
90
C207
135
135
C213
144
144
C219
239
253
C202
90
90
C208
135
135
C214
190
190
C220
221
221
C203
96
96
C209
85
85
C215
230
271
C221
221
221
C204
96
96
C210
123
123
C216
105
105
C222
219
219
C205
129
129
C211
182
182
C217
149
149
C223
219
219
C206
129
129
C212
207
259
C218
196
196
-1 is S/N 003 and 004. -2 is S/N 005 and 006. The length includes 4 in. at shells 09 and 11, 6 in. at shells 17 and 19, and 5 in. at a mini plug.
5. Set up the boards
Step
Do this
Initials
5.1
W41A fits one 4 x 12 ft board. Its longest run, P3 to J13, is 113 in. Build one on each board.
5.2
W41B does not. Its longest run is 230 in. on a -1 and 261 in. on a -2. Join both boards end to end (288 in.)
and finish all W41A first.
5.3
Put a peg at each node. Mark a line for the rear face of each connector and the tip of each mini plug. Finished
tolerance is +1.0 / -0.0 on branches and +/-1.0 on the trunk. Run branches along the board, not across it.
5.4
Change the pegs for -2 after S/N 004: N7 to N8, P34 and P43.
14
P1
C101-C115
11
P2
C116-C119
16
P3
C120, C121
38
P4
C122, C123
22
64
N2+10
N2+31
N2+54
9
J10
C101-C115
12
J11
C116-C119
10
J12
C122, C123
11
J13
C120, C121
N1
N2
N3
7 splices on this leg, Figure 3
Figure 1. W41A board, seen flat. Inches, not to scale. Same for -1 and -2. Boxes on the trunk are clamp stations for the crew.

--- page 6 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 6
10
P10
15 cables
12
P11
C216-C219
11
P12
C222, C223
13
P13
C220, C221
48
36
52
30 | 44
N4+22
N5+18
N6+26
22
P21
SG1
28
P22
SG2
25
P23
SG3
31
P24
SG4
40
P41
PT1
26
P33
ACC3
34
P42
PT2
21 | 59
P34
ACC4
44 | 71
P43
PT3
17
P31
ACC1
36
P51
TC1
19
P32
ACC2
44
P52
TC2
39
P53
TC3
64
P5
A3-J5
52
P54
TC4
Rib 3, N7+49
N4
N5
N6
N7
N8
Figure 2. W41B board. Amber: first figure is -1 (003, 004), second is -2 (005, 006). Not to scale.
6. W41A, the P1 end
The seven commons sit between P1 and N1. This is the crowded part of the harness, so keep to the stations. The ACC and PT
wires run outside their shields for the last 10 to 13.5 in. to P1, because the commons have to be on this leg.
No splices: backshell (2.4 max) + 2.0 in.
P1
rear face at 0
SP50
5.0
SP31
6.3
SP30
7.6
SP51
8.9
SP39
10.2
SP38
11.5
SP52
12.8
N1
C101 to C108: jackets end at 4
C109 to C112: jackets end at 10
C113 to C115: 13.5
Green: solder sleeve
Figure 3. Splice centers and jacket ends, inches from the rear face of P1 toward N1.
Splice
Part no.
Station
End A (from N1)
End B (from P1)
Tail to
SP52
M81824/1-2, blue
12.8
C113, C114: shields
C115: shield, and tail T52
P1-52
SP38
M81824/1-1, red
11.5
C113, C114: whites
C115: white, and tail T38
P1-38
SP39
M81824/1-1, red
10.2
C113, C114: blues
C115: blue, and tail T39
P1-39
SP51
M81824/1-2, blue
8.9
C109, C110, C111: shields
C112: shield, and tail T51
P1-51
SP30
M81824/1-1, red
7.6
C109, C110, C111: whites
C112: white, and tail T30
P1-30
SP31
M81824/1-1, red
6.3
C109, C110, C111: blues
C112: blue, and tail T31
P1-31
SP50
M81824/1-3, yellow
5.0
C101, C102, C103, C104, C105: shields
C106, C107, C108: shields,
and tail T50
P1-50
Step
Do this
Initials
6.1
Slide the P1 name label and backshell BS-3817-S onto the bundle.
6.2
Strip jackets to Figure 3. Put a solder sleeve SST-24-22W on each shield at the jacket end, 15 in all, with the
lead pointing at its splice. Offset neighbors so sleeves do not sit on top of each other.
6.3
Make the splices in table order, SP52 first. Crimp end A, tug, then end B. The wire that goes into end B with the
tail comes past the splice and folds back in a smooth loop, about 3/4 in. across. A tail alone in end B is too
small for the splice, so always fold the second wire back.
6.4
Shrink the sealing sleeve only after both crimps are checked. Adhesive must show at both ends.
6.5
Check: no splice beside another, none within 2.0 in. of the P1 backshell, none past N1.

--- page 7 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 7
Step
Do this
Initials
6.6
Trim, crimp and insert P1 from the table in section 14. Contact M39029/58-360, wires and tails alike.
6.7
Stop. Check PT3 at P1: 003 and 004 go to 44 (orange) and 45 (green). 005 and 006 go to 47 (orange) and
48 (green). Second person signs.
6.8
Fit an uncrimped contact and a sealing plug MS27488-22-2 in all 14 empty cavities.
7. W41A, the other seven connectors
Method for every circular connector
Step
Do this
Initials
7.1
Slide the name label and backshell on first.
7.2
Lay the cable to the board line. End the jacket 3 in. behind the rear face. Solder sleeve at the jacket end where
the table in section 14 shows a shield pin. Offset the sleeves.
7.3
Strip, crimp and look at each crimp: wire in the inspection hole, no strands out.
7.4
Insert from the center outward with the plastic tool: 22D is M81969/14-01, 20 is 14-10, 16 is 14-03. Tug each
wire lightly. Every contact must be locked.
7.5
Fill empty cavities: uncrimped contact plus sealing plug.
7.6
Build up the bundle under the clamp with silicone tape. Tighten the backshell to the torque in section 1.
Do in this order
Cables
Watch
J10
C101 to C115
15 shield leads, each to its own pin. They stay apart here. Empty: 64, 65, 66
P2, J11
C116 to C119
Yellow is +, Chromel, odd cavities. Red is -, Alumel, even cavities. Shields on 9 to 12 use
standard contacts. Empty: 13
P3, J13
C120, C121
Size 20. A to A, straight through to F. Shields on C and F at both ends
P4, J12
C122, C123
Size 16, 18 AWG. Both wires are white: go by the marker. A is +28 V, B is return
8. W41B, except the TX branch
Step
Do this
Initials
8.1
Bulkhead end first: P10, P11, P12, P13, by the method in section 7. Shields are sleeved at this end only. Empty:
P10-64, 65, 66 and P11-13.
8.2
Pod end: cut the shield back 1/2 in. behind the jacket end and shrink 1 in. of ATUM-6/2-0 over it. The shield
touches nothing. This is all 21 shielded cables, C220 and C221 at P5 included.
8.3
P21 to P24: two cables each. The order is not straight: EXC- goes to 4, SNS+ to 5, SNS- to 6, SIG+ to 2, SIG-
to 3.
8.4
P31 to P34: EXC to 1, RTN (blue) to 3, SIG (orange) to 2. Empty: 4, 5, 6.
8.5
P41 to P43: 1, 2, 3, 4 straight. Empty: 5, 6.
8.6
P51 to P54, mini plugs: yellow to the + terminal, red to the - terminal. The jacket goes under the plug's cable
clamp. Branch length is to the tip of the plug.
8.7
S/N 006 only: the four-conductor cables are 22 AWG. Pins and contacts are the same. Use the 22 AWG crimp
setting. Minimum bend is 1.4 in. radius.

--- page 8 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 8
9. W41B, the TX branch
Rib 3 grommet, 49
Clamp, 57
Backshell + 2 in.
SP5A
SP5B
C222
C223
20 AWG tails
52
54
64
Inches from N7
P5
rear face, 64
Figure 4. TX branch aft of N7. Pink zones take no splices. Thick line is 18 AWG, thin line is 20 AWG.
Step
Do this
Initials
9.1
Trim C222 so splice SP5A centers 52 in. from N7, and C223 so SP5B centers 54 in. from N7. They must not sit
side by side.
9.2
Splice M81824/1-2, blue: 18 AWG in end A, 20 AWG tail in end B. Shrink. Check 2.0 in. clear of the Rib 3 mark
at 49 and the clamp mark at 57.
9.3
Put the markers C222T and C223T within 6 in. of P5, and the P5 name label within 4 in. of the backshell. Both
must pass a .63 hole.
9.4
Crimp the six P5 contacts, M39029/56-351. 20 AWG and 22 AWG take different selector settings. The letters
change on this branch: A C222T (+28 V), B C223T (return), C C220 white (PCM+), D C220 blue (PCM-), E
C221 white (TX INH), F C221 blue (INH RTN).
9.5
Before P5 goes on, pass the branch with its labels, contacts and splices through a .63 gauge hole in scrap
sheet. If it snags, fix it now.
9.6
Fit P5 and its backshell completely. It stays on through test.
10. Lace, label, inspect
Step
Do this
Initials
10.1
Lacing tape every 4 in. at most on the trunk, every 2 in. within 6 in. of a connector or breakout. No plastic ties.
Lace across each splice, not on it.
10.2
Name label on every connector within 4 in. of the backshell: printed sleeve, or wrap label LBL-200 on P1, J10
and P10.
10.3
One assembly label on each half, on the trunk near P1 or P10. Part number with dash, serial number, date,
builder. Example: 7240-W41B-2, S/N 005.
10.4
Measure every branch and trunk segment against Figure 1 or 2. Write the measurements on the test record.
10.5
Second person checks: connector keys, P1 PT3 pins for the serial number, all 41 empty cavities per set filled,
type K colors, splice stations, cable numbers at both ends, torque.

--- page 9 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 9
11. Final test
Every connector is on, P5 included. Nothing is connected to A1, A2, A3 or a transducer. If a contact is moved after test, that
circuit's result is void and it is tested again.
Step
Do this
Initials
11.1
Continuity and isolation, tester OI-T-044. Load sheet 4a for the right dash number. Test W41A and W41B
separately: 163 and 167 points plus shells, and the tester has 256. Every net to every other net and to every
shell.
11.2
These read connected on purpose in W41A: P1-30, 31, 38, 39, 50, 51 and 52, each with its group at J10. In
W41B all 21 shields read open to everything at the pod end.
11.3
Insulation, tester OI-T-046: 500 V DC, 100 megohms minimum, 60 seconds. Each conductor to all others and
to shell, shields included.
11.4
Thermocouple polarity, OI-T-047 set to type K. W41B: feed each mini plug, read P11-1/2, 3/4, 5/6, 7/8. W41A:
feed J11, read P2. A reading that goes down as the input goes up is reversed. TC1 to TC4 must arrive on their
own pair.
11.5
Record the results by serial number, with tester asset numbers and calibration dates. Quality signs before
section 12.
12. Take P5 off, pack, ship
Step
Do this
Initials
12.1
Only after the test record is signed: loosen the P5 backshell, take out the six contacts with M81969/14-10, and
remove P5 and its backshell.
12.2
On the test record, write against P5-A to F: "Void. Contacts removed after final test. Retest after P5 is fitted in
the pod."
12.3
Lay the six contacts in line, wrap them in one smooth layer of silicone tape, and cap them in TUBE-050. Tag:
"P5 ships loose. See section 13."
12.4
P5 kit, one bag per W41B, marked with the serial number: P5, backshell BS-3811-S, cap DC-P11, tool
M81969/14-10, two spare M39029/56-351 contacts, a tag with the backshell torque, and a copy of section 13.
12.5
Caps on every other circular connector. Plugs: DC-P09, P11, P17, P19. Receptacles: DC-R11, DC-R19. Wrap
each mini plug in foam.
12.6
Coil 12 in. diameter or larger. One half to a bag. Mark the bag with part and serial number. Tape the P5 kit to its
own W41B bag.
12.7
Papers in the box: certificates of conformance, test results, crimp records (section 3), and the lots used in each
assembly (section 4).
12.8
Ship to Receiving, Hangar 161, Mojave, attention K. Kowalski, on Friday, July 17.

--- page 10 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 10
13. Installation, for the Cinder Mesa crew
P5 arrives off the harness. It does not fit through the Rib 3 grommet. Fit it in the TX bay after the branch is through, then retest six
circuits before you connect A3.
Before you start
Check
S/N 003 and 004 (W41A-1, W41B-1)
S/N 005 and 006 (W41A-2, W41B-2)
Pod
Standard tail cone, before pod 3
Extended tail cone, pod 3 or later
PT3 reads on
A1 input 11 (P1-44, 45)
A1 input 12 (P1-47, 48). Set A1 before first power
Reach from N8
ACC4 21 in., PT3 44 in., TC4 52 in.
ACC4 59 in., PT3 71 in., TC4 52 in.
Never mix a -1 half with a -2 half. They mate, but PT3 goes to the wrong input or the aft plugs do not reach. You need: 500 V DC
insulation tester, continuity meter, torque wrench, and the P5 kit bag.
W41A, fuselage
Step
Do this
Initials
13A.1
Mount J10 to J13 from the fuselage side of the pylon bulkhead. Hardware is yours.
13A.2
Clamp at 10, 31 and 54 in. from N2. Do not clamp between P1 and N1: seven splices sit there.
13A.3
Leave P1 to P4 unmated and capped until the P5 retest below is done.
W41B, pod
Step
Do this
Initials
13B.1
Feed from the pylon cavity outboard, pod end first. Order on S/N 003 and 004: P54, P43, P34. On 005 and 006:
P43, P34, P54. Then on all: the P5 branch, P53, P42, P33, then P52, P41, P24, P23, P32, then P51, P22, P21,
P31. Feed connectors through a rib one at a time, with caps on.
13B.2
Trunk goes through Rib 1, Rib 2 and Rib 4. Hold the TX branch back at N7. It is the only one that goes
through Rib 3.
13B.3
Clamp the trunk at N4 + 22, N5 + 18 and N6 + 26 in.
13B.4
Minimum bend radius 1.25 in. S/N 006: 1.4 in. At a breakout tied on both sides, 3 times the cable diameter is
allowed.
13B.5
Mate P10 to P13 at the bulkhead only after the P5 retest.
Fit P5 in the TX bay
Step
Do this
Initials
13C.1
Take the access panel off. Measure the capped tube. If it is under .60 in. outside, leave it on and pass it through
the grommet. If not, take it off and pass the taped contacts through. Push from the N7 side and guide by hand
from the TX bay. Do not pull on the contacts.
13C.2
Let 15 in. come through, so P5 reaches A3. Two blue splices sit 3 and 5 in. aft of the rib. Keep the grommet and
the clamp 2.0 in. away from them.
13C.3
Remove the tube and tape. Slide the backshell on first.
13C.4
Insert the six contacts with the plastic tool until they lock. Read the marker on each wire, then tug lightly. A
C222T, B C223T, C C220 white, D C220 blue, E C221 white, F C221 blue.
13C.5
Tighten the backshell to the torque on the kit tag. Clamp the branch at 57 in. from N7, 8 in. aft of Rib 3.

--- page 11 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 11
Retest before anything is connected
P12, P13 and P5 all unmated. Continuity end to end, then isolation, then 500 V DC for 60 seconds, 100 megohms minimum, each
wire to the other five, to the P13-C and F shields, and to shell.
Circuit
From
To
Continuity
Open to others
Megohms
By, date
TX +28V
P12-A
P5-A
TX RTN
P12-B
P5-B
PCM+
P13-A
P5-C
PCM-
P13-B
P5-D
TX INH
P13-D
P5-E
INH RTN
P13-E
P5-F
Send us a copy. It replaces the six void lines in our test record.
Connect
Step
Do this
Initials
13D.1
Mate P10 to P13, then P1 to P4, then the pod connectors, then P5. Go by the name label on the plug, not by
what fits. These will plug into each other's units: P21 and P23. P22 and P24. P31 to P34. P41 to P43. P51 to
P54.
13D.2
SG1 and SG3 are the inboard units on each bracket and take P21 and P23. SG2 and SG4 are outboard and
take P22 and P24.
13D.3
Shields float at the pod end and at A3 on purpose. Do not ground them. They are grounded inside A1 only.
13D.4
First power: measure J5 with the transmitter on. It must be 26.2 V or more. Expect about 26.4 V cold and 26.3 V
hot when A2 is at its 27.5 V minimum. If it is lower, check the P4, J12 and P5 contacts first.
13D.5
Never run the insulation test with A1, A2, A3 or a transducer connected.

--- page 12 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 12
14. Pin tables
Same data as sheets 1a and 1b, sorted by connector. W white, B blue, O orange, G green, Y yellow, R red, SH shield lead from
the solder sleeve. Empty cavities get an uncrimped contact and a sealing plug.
P1, D38999/26WE35PN. Contact M39029/58-360
1
C101 W SG1 EXC+
15
C105 W SG3 EXC+
29
empty
43
C114 G PT2 SIG-
2
C101 B SG1 EXC-
16
C105 B SG3 EXC-
30
T30 ACC EXC
44
003/004: C115 O PT3 SIG+
005/006: empty
3
C101 O SG1 SNS+
17
C105 O SG3 SNS+
31
T31 ACC RTN
45
003/004: C115 G PT3 SIG-
005/006: empty
4
C101 G SG1 SNS-
18
C105 G SG3 SNS-
32
C109 O ACC1 SIG
46
empty
5
C102 W SG1 SIG+
19
C106 W SG3 SIG+
33
C110 O ACC2 SIG
47
003/004: empty
005/006: C115 O PT3 SIG+
6
C102 B SG1 SIG-
20
C106 B SG3 SIG-
34
C111 O ACC3 SIG
48
003/004: empty
005/006: C115 G PT3 SIG-
7
empty
21
empty
35
C112 O ACC4 SIG
49
empty
8
C103 W SG2 EXC+
22
C107 W SG4 EXC+
36
empty
50
T50 SG SHIELDS
9
C103 B SG2 EXC-
23
C107 B SG4 EXC-
37
empty
51
T51 ACC SHIELDS
10
C103 O SG2 SNS+
24
C107 O SG4 SNS+
38
T38 PT EXC+
52
T52 PT SHIELDS
11
C103 G SG2 SNS-
25
C107 G SG4 SNS-
39
T39 PT EXC-
53
empty
12
C104 W SG2 SIG+
26
C108 W SG4 SIG+
40
C113 O PT1 SIG+
54
empty
13
C104 B SG2 SIG-
27
C108 B SG4 SIG-
41
C113 G PT1 SIG-
55
empty
14
empty
28
empty
42
C114 O PT2 SIG+
J10, D38999/20WF35SN (contact M39029/56-348) and P10, D38999/26WF35PN (contact M39029/58-360).
C1xx at J10; same pin, C2xx at P10
1
C101 W SG1 EXC+
18
C105 B SG3 EXC-
35
C109 O ACC1 SIG
52
C113 G PT1 SIG-
2
C101 B SG1 EXC-
19
C105 O SG3 SNS+
36
C109 SH ACC1
53
C113 SH PT1
3
C101 O SG1 SNS+
20
C105 G SG3 SNS-
37
C110 W ACC2 EXC
54
C114 W PT2 EXC+
4
C101 G SG1 SNS-
21
C105 SH SG3 EXC/SNS
38
C110 B ACC2 RTN
55
C114 B PT2 EXC-
5
C101 SH SG1 EXC/SNS
22
C106 W SG3 SIG+
39
C110 O ACC2 SIG
56
C114 O PT2 SIG+
6
C102 W SG1 SIG+
23
C106 B SG3 SIG-
40
C110 SH ACC2
57
C114 G PT2 SIG-
7
C102 B SG1 SIG-
24
C106 SH SG3 SIG
41
C111 W ACC3 EXC
58
C114 SH PT2
8
C102 SH SG1 SIG
25
C107 W SG4 EXC+
42
C111 B ACC3 RTN
59
C115 W PT3 EXC+
9
C103 W SG2 EXC+
26
C107 B SG4 EXC-
43
C111 O ACC3 SIG
60
C115 B PT3 EXC-
10
C103 B SG2 EXC-
27
C107 O SG4 SNS+
44
C111 SH ACC3
61
C115 O PT3 SIG+
11
C103 O SG2 SNS+
28
C107 G SG4 SNS-
45
C112 W ACC4 EXC
62
C115 G PT3 SIG-
12
C103 G SG2 SNS-
29
C107 SH SG4 EXC/SNS
46
C112 B ACC4 RTN
63
C115 SH PT3
13
C103 SH SG2 EXC/SNS
30
C108 W SG4 SIG+
47
C112 O ACC4 SIG
64
empty
14
C104 W SG2 SIG+
31
C108 B SG4 SIG-
48
C112 SH ACC4
65
empty
15
C104 B SG2 SIG-
32
C108 SH SG4 SIG
49
C113 W PT1 EXC+
66
empty
16
C104 SH SG2 SIG
33
C109 W ACC1 EXC
50
C113 B PT1 EXC-
17
C105 W SG3 EXC+
34
C109 B ACC1 RTN
51
C113 O PT1 SIG+
Example: J10-33 is C109 white, P10-33 is C209 white. Add 100 to the cable number.
P2 and P11, D38999/26WB35PN; J11, D38999/20WB35SN. P2 and J11 C1xx; P11 same pin, C2xx
1
C116 Y TC1 +
5
C118 Y TC3 +
9
C116 SH TC1
13
empty
2
C116 R TC1 -
6
C118 R TC3 -
10
C117 SH TC2
3
C117 Y TC2 +
7
C119 Y TC4 +
11
C118 SH TC3
4
C117 R TC2 -
8
C119 R TC4 -
12
C119 SH TC4
Cavities 1 to 8, pins at P2 and P11: TCC-22D-P-CR for yellow, TCC-22D-P-AL for red. Sockets at J11: TCC-22D-S-CR for yellow,
TCC-22D-S-AL for red. Cavities 9 to 13: M39029/58-360 at P2 and P11, M39029/56-348 at J11.

--- page 13 of 13 ---
W41 build instruction, S/N 003 to 006, PO 26-0611
Page 13
Digital and power
Cavity
P3 (M39029/58-363) and J13 (M39029/56-351)
P13 (M39029/58-363)
To P5 cavity
A
C120 W, PCM+
C220 W
C
B
C120 B, PCM-
C220 B
D
C
C120 SH
C220 SH
none, floats
D
C121 W, TX INH
C221 W
E
E
C121 B, INH RTN
C221 B
F
F
C121 SH
C221 SH
none, floats
P4, J12
A C122, +28 V. B C123, return. M39029/58-364 at P4,
M39029/56-352 at J12
P12: A C222, B C223. M39029/58-364
A C222T, B C223T. P5:
M39029/56-351
Pod connectors. Contact M39029/56-348, all
Pin
P21 SG1, P22 SG2, P23 SG3, P24 SG4
P31 ACC1 to P34 ACC4
P41 PT1 to P43 PT3
1
EXC+, four-conductor cable, W
EXC, W
EXC+, W
2
SIG+, pair, W
SIG, O
EXC-, B
3
SIG-, pair, B
RTN, B
SIG+, O
4
EXC-, four-conductor cable, B
empty
SIG-, G
5
SNS+, four-conductor cable, O
empty
empty
6
SNS-, four-conductor cable, G
empty
empty
Cables
P21: C201, C202. P22: C203, C204. P23: C205, C206.
P24: C207, C208
P31: C209. P32: C210. P33: C211. P34:
C212
P41: C213. P42: C214. P43: C215
Mini plugs: P51 C216, P52 C217, P53 C218, P54 C219. Yellow to +, red to -.
```

## W41\_build\_package\_PO26-0611.xlsx

[Open the file](output/W41_build_package_PO26-0611.xlsx) · Excel workbook, 89 KB

**Sheet: Start here**

| W41 build package: wire run list, cut plan, material |   |   |   |   |
|---|---|---|---|---|
| PO 26-0611 line 3. Four harness sets, S/N 003 to 006. For Cinder Mesa review on Friday, June 12, 2026. |   |   |   |   |
| This workbook assumes the decisions on page one of the build instruction are answered Yes. Lines that depend on one say so. |   |   |   |   |
| What differs by serial number | S/N 003 | S/N 004 | S/N 005 | S/N 006 |
| Assembly part numbers | 7240-W41A-1 and W41B-1 | 7240-W41A-1 and W41B-1 | 7240-W41A-2 and W41B-2 | 7240-W41A-2 and W41B-2 |
| ECN-7240-03 | No | No | Yes | Yes |
| PT3 SIG+ / SIG- at P1 | 44 / 45 | 44 / 45 | 47 / 48 | 47 / 48 |
| P1 cavities left unused in that group | 47, 48 | 47, 48 | 44, 45 | 44, 45 |
| C212 (ACC4) cut length | 207 in. | 207 in. | 259 in. | 259 in. |
| C215 (PT3) cut length | 230 in. | 230 in. | 271 in. | 271 in. |
| C219 (TC4) cut length | 239 in. | 239 in. | 253 in. | 253 in. |
| Four-conductor cable in W41B | M27500-24SB4T23 | M27500-24SB4T23 | M27500-24SB4T23 | M27500-22SB4T23 (decision 4) |
| Everything else | Same on all four sets | Same | Same | Same |
| Sheet | What it holds |   |   |   |
| 1a Runs W41A | Every conductor, shield and tail in the fuselage half |   |   |   |
| 1b Runs W41B | Every conductor, shield and tail in the pod half |   |   |   |
| 1c Splices | What goes in which end of each splice, with the size check |   |   |   |
| 1d Unused cavities | Every empty cavity, its contact and sealing plug |   |   |   |
| 2a Cut list | Length of every cable for every serial number, with the route it comes from |   |   |   |
| 2b Cut plan | All 184 cuts in cutting order: reel, lot, serial number, footage left |   |   |   |
| 2c Reels and lots | Footage used per reel, one lot per assembly, reels not to use |   |   |   |
| 3a Cable | Footage by serial number, from stock and to buy |   |   |   |
| 3b Parts | Quantity per set, for the job, from stock, to buy |   |   |   |
| 3c Buy list | For Luz: what, how many, order by date |   |   |   |
| 3d Crimp samples | Pull samples, tools and minimum pull |   |   |   |
| 4a Test points | Every net for the harness tester, by dash number |   |   |   |
| 4b TX voltage | Supply voltage at J5 |   |   |   |
| Amber marks a difference between serial numbers. Grey rows are shields. |   |   |   |   |
| "Tail" is a short wire from a splice to a contact. The schematic does not number them, so we call them T30 to T52 (after the P1 cavity), C222T and C223T. |   |   |   |   |
| Connector part numbers are in sheet 3b. P22 and P24 are key A, not key N as the schematic shows (decision 1). |   |   |   |   |

**Sheet: 1a Runs W41A**

| Wire run list, W41A: 92 lines |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fuselage half. Same for all four sets except PT3 SIG+ and SIG- at P1 (amber). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "On tail" means the conductor ends in a splice and shares one P1 contact, which is on the tail. P1-30, 31, 38, 39, 50, 51 and 52 carry one tail each (last seven lines). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Cable | Signal | Type | Color | AWG | From | Cavity | Contact at "from" end | In between | To | Cavity | Contact at "to" end | Cable P/N | S/N | Note |
| A1 | C101 | SG1 EXC+ | Conductor | White | 24 | P1 | 1 | M39029/58-360 | Direct | J10 | 1 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A2 | C101 | SG1 EXC- | Conductor | Blue | 24 | P1 | 2 | M39029/58-360 | Direct | J10 | 2 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A3 | C101 | SG1 SNS+ | Conductor | Orange | 24 | P1 | 3 | M39029/58-360 | Direct | J10 | 3 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A4 | C101 | SG1 SNS- | Conductor | Green | 24 | P1 | 4 | M39029/58-360 | Direct | J10 | 4 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A5 | C101 | SG1 EXC/SNS shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end A, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 5 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A6 | C102 | SG1 SIG+ | Conductor | White | 24 | P1 | 5 | M39029/58-360 | Direct | J10 | 6 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A7 | C102 | SG1 SIG- | Conductor | Blue | 24 | P1 | 6 | M39029/58-360 | Direct | J10 | 7 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A8 | C102 | SG1 SIG shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end A, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 8 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A9 | C103 | SG2 EXC+ | Conductor | White | 24 | P1 | 8 | M39029/58-360 | Direct | J10 | 9 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A10 | C103 | SG2 EXC- | Conductor | Blue | 24 | P1 | 9 | M39029/58-360 | Direct | J10 | 10 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A11 | C103 | SG2 SNS+ | Conductor | Orange | 24 | P1 | 10 | M39029/58-360 | Direct | J10 | 11 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A12 | C103 | SG2 SNS- | Conductor | Green | 24 | P1 | 11 | M39029/58-360 | Direct | J10 | 12 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A13 | C103 | SG2 EXC/SNS shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end A, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 13 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A14 | C104 | SG2 SIG+ | Conductor | White | 24 | P1 | 12 | M39029/58-360 | Direct | J10 | 14 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A15 | C104 | SG2 SIG- | Conductor | Blue | 24 | P1 | 13 | M39029/58-360 | Direct | J10 | 15 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A16 | C104 | SG2 SIG shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end A, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 16 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A17 | C105 | SG3 EXC+ | Conductor | White | 24 | P1 | 15 | M39029/58-360 | Direct | J10 | 17 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A18 | C105 | SG3 EXC- | Conductor | Blue | 24 | P1 | 16 | M39029/58-360 | Direct | J10 | 18 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A19 | C105 | SG3 SNS+ | Conductor | Orange | 24 | P1 | 17 | M39029/58-360 | Direct | J10 | 19 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A20 | C105 | SG3 SNS- | Conductor | Green | 24 | P1 | 18 | M39029/58-360 | Direct | J10 | 20 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A21 | C105 | SG3 EXC/SNS shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end A, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 21 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A22 | C106 | SG3 SIG+ | Conductor | White | 24 | P1 | 19 | M39029/58-360 | Direct | J10 | 22 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A23 | C106 | SG3 SIG- | Conductor | Blue | 24 | P1 | 20 | M39029/58-360 | Direct | J10 | 23 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A24 | C106 | SG3 SIG shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end B, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 24 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A25 | C107 | SG4 EXC+ | Conductor | White | 24 | P1 | 22 | M39029/58-360 | Direct | J10 | 25 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A26 | C107 | SG4 EXC- | Conductor | Blue | 24 | P1 | 23 | M39029/58-360 | Direct | J10 | 26 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A27 | C107 | SG4 SNS+ | Conductor | Orange | 24 | P1 | 24 | M39029/58-360 | Direct | J10 | 27 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A28 | C107 | SG4 SNS- | Conductor | Green | 24 | P1 | 25 | M39029/58-360 | Direct | J10 | 28 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A29 | C107 | SG4 EXC/SNS shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end B, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 29 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A30 | C108 | SG4 SIG+ | Conductor | White | 24 | P1 | 26 | M39029/58-360 | Direct | J10 | 30 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A31 | C108 | SG4 SIG- | Conductor | Blue | 24 | P1 | 27 | M39029/58-360 | Direct | J10 | 31 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A32 | C108 | SG4 SIG shield | Shield | Shield | 22 lead | P1 | 50 | M39029/58-360, on tail T50 | P1 end: solder sleeve SST-24-22W, lead to splice SP50 end B, tail T50. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 32 | M39029/56-348 | M27500-24SB2T23 | All |   |
| A33 | C109 | ACC1 EXC | Conductor | White | 24 | P1 | 30 | M39029/58-360, on tail T30 | Splice SP30 end A, tail T30 (ACC EXC common) | J10 | 33 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A34 | C109 | ACC1 RTN | Conductor | Blue | 24 | P1 | 31 | M39029/58-360, on tail T31 | Splice SP31 end A, tail T31 (ACC RTN common) | J10 | 34 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A35 | C109 | ACC1 SIG | Conductor | Orange | 24 | P1 | 32 | M39029/58-360 | Direct | J10 | 35 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A36 | C109 | ACC1 shield | Shield | Shield | 22 lead | P1 | 51 | M39029/58-360, on tail T51 | P1 end: solder sleeve SST-24-22W, lead to splice SP51 end A, tail T51. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 36 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A37 | C110 | ACC2 EXC | Conductor | White | 24 | P1 | 30 | M39029/58-360, on tail T30 | Splice SP30 end A, tail T30 (ACC EXC common) | J10 | 37 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A38 | C110 | ACC2 RTN | Conductor | Blue | 24 | P1 | 31 | M39029/58-360, on tail T31 | Splice SP31 end A, tail T31 (ACC RTN common) | J10 | 38 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A39 | C110 | ACC2 SIG | Conductor | Orange | 24 | P1 | 33 | M39029/58-360 | Direct | J10 | 39 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A40 | C110 | ACC2 shield | Shield | Shield | 22 lead | P1 | 51 | M39029/58-360, on tail T51 | P1 end: solder sleeve SST-24-22W, lead to splice SP51 end A, tail T51. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 40 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A41 | C111 | ACC3 EXC | Conductor | White | 24 | P1 | 30 | M39029/58-360, on tail T30 | Splice SP30 end A, tail T30 (ACC EXC common) | J10 | 41 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A42 | C111 | ACC3 RTN | Conductor | Blue | 24 | P1 | 31 | M39029/58-360, on tail T31 | Splice SP31 end A, tail T31 (ACC RTN common) | J10 | 42 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A43 | C111 | ACC3 SIG | Conductor | Orange | 24 | P1 | 34 | M39029/58-360 | Direct | J10 | 43 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A44 | C111 | ACC3 shield | Shield | Shield | 22 lead | P1 | 51 | M39029/58-360, on tail T51 | P1 end: solder sleeve SST-24-22W, lead to splice SP51 end A, tail T51. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 44 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A45 | C112 | ACC4 EXC | Conductor | White | 24 | P1 | 30 | M39029/58-360, on tail T30 | Splice SP30 end B, tail T30 (ACC EXC common) | J10 | 45 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A46 | C112 | ACC4 RTN | Conductor | Blue | 24 | P1 | 31 | M39029/58-360, on tail T31 | Splice SP31 end B, tail T31 (ACC RTN common) | J10 | 46 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A47 | C112 | ACC4 SIG | Conductor | Orange | 24 | P1 | 35 | M39029/58-360 | Direct | J10 | 47 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A48 | C112 | ACC4 shield | Shield | Shield | 22 lead | P1 | 51 | M39029/58-360, on tail T51 | P1 end: solder sleeve SST-24-22W, lead to splice SP51 end B, tail T51. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 48 | M39029/56-348 | M27500-24SB3T23 | All |   |
| A49 | C113 | PT1 EXC+ | Conductor | White | 24 | P1 | 38 | M39029/58-360, on tail T38 | Splice SP38 end A, tail T38 (PT EXC+ common) | J10 | 49 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A50 | C113 | PT1 EXC- | Conductor | Blue | 24 | P1 | 39 | M39029/58-360, on tail T39 | Splice SP39 end A, tail T39 (PT EXC- common) | J10 | 50 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A51 | C113 | PT1 SIG+ | Conductor | Orange | 24 | P1 | 40 | M39029/58-360 | Direct | J10 | 51 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A52 | C113 | PT1 SIG- | Conductor | Green | 24 | P1 | 41 | M39029/58-360 | Direct | J10 | 52 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A53 | C113 | PT1 shield | Shield | Shield | 22 lead | P1 | 52 | M39029/58-360, on tail T52 | P1 end: solder sleeve SST-24-22W, lead to splice SP52 end A, tail T52. J10 end: solder sleeve SST-24-22W, lead to contact | J10 | 53 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A54 | C114 | PT2 EXC+ | Conductor | White | 24 | P1 | 38 | M39029/58-360, on tail T38 | Splice SP38 end A, tail T38 (PT EXC+ common) | J10 | 54 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A55 | C114 | PT2 EXC- | Conductor | Blue | 24 | P1 | 39 | M39029/58-360, on tail T39 | Splice SP39 end A, tail T39 (PT EXC- common) | J10 | 55 | M39029/56-348 | M27500-24SB4T23 | All |   |
| A56 | C114 | PT2 SIG+ | Conductor | Orange | 24 | P1 | 42 | M39029/58-360 | Direct | J10 | 56 | M39029/56-348 | M27500-24SB4T23 | All |   |

… (36 more rows in the original file)

**Sheet: 1b Runs W41B**

| Wire run list, W41B: 85 lines |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pod half. Pins are the same for all four sets. S/N 006 uses 22 AWG four-conductor cable (amber column, decision 4), shown as 24 (22) under AWG. Lengths differ: see sheet 2a. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shields are terminated at the P10, P11 and P13 end only. The other end is cut back, insulated and floats. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Cable | Signal | Type | Color | AWG | From | Cavity | Contact at "from" end | In between | To | Cavity | Contact at "to" end | Cable P/N, S/N 003, 004, 005 | Cable P/N, S/N 006 | Note |
| B1 | C201 | SG1 EXC+ | Conductor | White | 24 (22) | P10 | 1 | M39029/58-360 | Direct | P21 | 1 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B2 | C201 | SG1 EXC- | Conductor | Blue | 24 (22) | P10 | 2 | M39029/58-360 | Direct | P21 | 4 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B3 | C201 | SG1 SNS+ | Conductor | Orange | 24 (22) | P10 | 3 | M39029/58-360 | Direct | P21 | 5 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B4 | C201 | SG1 SNS- | Conductor | Green | 24 (22) | P10 | 4 | M39029/58-360 | Direct | P21 | 6 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B5 | C201 | SG1 EXC/SNS shield | Shield | Shield | 22 lead | P10 | 5 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P21 | floats | None: cut back, insulated | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B6 | C202 | SG1 SIG+ | Conductor | White | 24 | P10 | 6 | M39029/58-360 | Direct | P21 | 2 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B7 | C202 | SG1 SIG- | Conductor | Blue | 24 | P10 | 7 | M39029/58-360 | Direct | P21 | 3 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B8 | C202 | SG1 SIG shield | Shield | Shield | 22 lead | P10 | 8 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P21 | floats | None: cut back, insulated | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B9 | C203 | SG2 EXC+ | Conductor | White | 24 (22) | P10 | 9 | M39029/58-360 | Direct | P22 | 1 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B10 | C203 | SG2 EXC- | Conductor | Blue | 24 (22) | P10 | 10 | M39029/58-360 | Direct | P22 | 4 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B11 | C203 | SG2 SNS+ | Conductor | Orange | 24 (22) | P10 | 11 | M39029/58-360 | Direct | P22 | 5 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B12 | C203 | SG2 SNS- | Conductor | Green | 24 (22) | P10 | 12 | M39029/58-360 | Direct | P22 | 6 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B13 | C203 | SG2 EXC/SNS shield | Shield | Shield | 22 lead | P10 | 13 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P22 | floats | None: cut back, insulated | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B14 | C204 | SG2 SIG+ | Conductor | White | 24 | P10 | 14 | M39029/58-360 | Direct | P22 | 2 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B15 | C204 | SG2 SIG- | Conductor | Blue | 24 | P10 | 15 | M39029/58-360 | Direct | P22 | 3 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B16 | C204 | SG2 SIG shield | Shield | Shield | 22 lead | P10 | 16 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P22 | floats | None: cut back, insulated | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B17 | C205 | SG3 EXC+ | Conductor | White | 24 (22) | P10 | 17 | M39029/58-360 | Direct | P23 | 1 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B18 | C205 | SG3 EXC- | Conductor | Blue | 24 (22) | P10 | 18 | M39029/58-360 | Direct | P23 | 4 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B19 | C205 | SG3 SNS+ | Conductor | Orange | 24 (22) | P10 | 19 | M39029/58-360 | Direct | P23 | 5 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B20 | C205 | SG3 SNS- | Conductor | Green | 24 (22) | P10 | 20 | M39029/58-360 | Direct | P23 | 6 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B21 | C205 | SG3 EXC/SNS shield | Shield | Shield | 22 lead | P10 | 21 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P23 | floats | None: cut back, insulated | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B22 | C206 | SG3 SIG+ | Conductor | White | 24 | P10 | 22 | M39029/58-360 | Direct | P23 | 2 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B23 | C206 | SG3 SIG- | Conductor | Blue | 24 | P10 | 23 | M39029/58-360 | Direct | P23 | 3 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B24 | C206 | SG3 SIG shield | Shield | Shield | 22 lead | P10 | 24 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P23 | floats | None: cut back, insulated | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B25 | C207 | SG4 EXC+ | Conductor | White | 24 (22) | P10 | 25 | M39029/58-360 | Direct | P24 | 1 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B26 | C207 | SG4 EXC- | Conductor | Blue | 24 (22) | P10 | 26 | M39029/58-360 | Direct | P24 | 4 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B27 | C207 | SG4 SNS+ | Conductor | Orange | 24 (22) | P10 | 27 | M39029/58-360 | Direct | P24 | 5 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B28 | C207 | SG4 SNS- | Conductor | Green | 24 (22) | P10 | 28 | M39029/58-360 | Direct | P24 | 6 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B29 | C207 | SG4 EXC/SNS shield | Shield | Shield | 22 lead | P10 | 29 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P24 | floats | None: cut back, insulated | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B30 | C208 | SG4 SIG+ | Conductor | White | 24 | P10 | 30 | M39029/58-360 | Direct | P24 | 2 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B31 | C208 | SG4 SIG- | Conductor | Blue | 24 | P10 | 31 | M39029/58-360 | Direct | P24 | 3 | M39029/56-348 | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B32 | C208 | SG4 SIG shield | Shield | Shield | 22 lead | P10 | 32 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P24 | floats | None: cut back, insulated | M27500-24SB2T23 | M27500-24SB2T23 |   |
| B33 | C209 | ACC1 EXC | Conductor | White | 24 | P10 | 33 | M39029/58-360 | Direct | P31 | 1 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B34 | C209 | ACC1 RTN | Conductor | Blue | 24 | P10 | 34 | M39029/58-360 | Direct | P31 | 3 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B35 | C209 | ACC1 SIG | Conductor | Orange | 24 | P10 | 35 | M39029/58-360 | Direct | P31 | 2 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B36 | C209 | ACC1 shield | Shield | Shield | 22 lead | P10 | 36 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P31 | floats | None: cut back, insulated | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B37 | C210 | ACC2 EXC | Conductor | White | 24 | P10 | 37 | M39029/58-360 | Direct | P32 | 1 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B38 | C210 | ACC2 RTN | Conductor | Blue | 24 | P10 | 38 | M39029/58-360 | Direct | P32 | 3 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B39 | C210 | ACC2 SIG | Conductor | Orange | 24 | P10 | 39 | M39029/58-360 | Direct | P32 | 2 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B40 | C210 | ACC2 shield | Shield | Shield | 22 lead | P10 | 40 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P32 | floats | None: cut back, insulated | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B41 | C211 | ACC3 EXC | Conductor | White | 24 | P10 | 41 | M39029/58-360 | Direct | P33 | 1 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B42 | C211 | ACC3 RTN | Conductor | Blue | 24 | P10 | 42 | M39029/58-360 | Direct | P33 | 3 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B43 | C211 | ACC3 SIG | Conductor | Orange | 24 | P10 | 43 | M39029/58-360 | Direct | P33 | 2 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B44 | C211 | ACC3 shield | Shield | Shield | 22 lead | P10 | 44 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P33 | floats | None: cut back, insulated | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B45 | C212 | ACC4 EXC | Conductor | White | 24 | P10 | 45 | M39029/58-360 | Direct | P34 | 1 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B46 | C212 | ACC4 RTN | Conductor | Blue | 24 | P10 | 46 | M39029/58-360 | Direct | P34 | 3 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B47 | C212 | ACC4 SIG | Conductor | Orange | 24 | P10 | 47 | M39029/58-360 | Direct | P34 | 2 | M39029/56-348 | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B48 | C212 | ACC4 shield | Shield | Shield | 22 lead | P10 | 48 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P34 | floats | None: cut back, insulated | M27500-24SB3T23 | M27500-24SB3T23 |   |
| B49 | C213 | PT1 EXC+ | Conductor | White | 24 (22) | P10 | 49 | M39029/58-360 | Direct | P41 | 1 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B50 | C213 | PT1 EXC- | Conductor | Blue | 24 (22) | P10 | 50 | M39029/58-360 | Direct | P41 | 2 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B51 | C213 | PT1 SIG+ | Conductor | Orange | 24 (22) | P10 | 51 | M39029/58-360 | Direct | P41 | 3 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B52 | C213 | PT1 SIG- | Conductor | Green | 24 (22) | P10 | 52 | M39029/58-360 | Direct | P41 | 4 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B53 | C213 | PT1 shield | Shield | Shield | 22 lead | P10 | 53 | M39029/58-360 | P10 end: solder sleeve SST-24-22W, lead to contact | P41 | floats | None: cut back, insulated | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B54 | C214 | PT2 EXC+ | Conductor | White | 24 (22) | P10 | 54 | M39029/58-360 | Direct | P42 | 1 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B55 | C214 | PT2 EXC- | Conductor | Blue | 24 (22) | P10 | 55 | M39029/58-360 | Direct | P42 | 2 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |
| B56 | C214 | PT2 SIG+ | Conductor | Orange | 24 (22) | P10 | 56 | M39029/58-360 | Direct | P42 | 3 | M39029/56-348 | M27500-24SB4T23 | M27500-22SB4T23 |   |

… (29 more rows in the original file)

**Sheet: 1c Splices**

| Splice schedule, per set: 7 in W41A, 2 in W41B |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Both ends of a splice must be inside its circular mil range (WI-20 section 6). 24 AWG = 475, 22 AWG and shield leads = 754, 20 AWG = 1216, 18 AWG = 1900. |   |   |   |   |   |   |   |   |   |   |   |   |
| End A faces the cable side, end B faces the connector. One conductor folds back into end B with the tail, because a lone tail is too small for the range. |   |   |   |   |   |   |   |   |   |   |   |   |
| Splice | Part no. | Color | Common | Tail | End A wires | End A cir mil | End B wires | End B cir mil | Range min | Range max | In range? | Where (splice center) |
| SP50 | M81824/1-3 | Yellow | SG SHIELDS | T50 to P1-50 | C101 shield, C102 shield, C103 shield, C104 shield, C105 shield | 3770 | C106 shield, C107 shield, C108 shield, T50 | 3016 | 1900 | 6755 | Yes | 5.0 in. from the rear face of P1 toward N1 |
| SP31 | M81824/1-1 | Red | ACC RTN | T31 to P1-31 | C109 blue, C110 blue, C111 blue | 1425 | C112 blue, T31 | 1229 | 304 | 1510 | Yes | 6.3 in. from the rear face of P1 toward N1 |
| SP30 | M81824/1-1 | Red | ACC EXC | T30 to P1-30 | C109 white, C110 white, C111 white | 1425 | C112 white, T30 | 1229 | 304 | 1510 | Yes | 7.6 in. from the rear face of P1 toward N1 |
| SP51 | M81824/1-2 | Blue | ACC SHIELDS | T51 to P1-51 | C109 shield, C110 shield, C111 shield | 2262 | C112 shield, T51 | 1508 | 779 | 2680 | Yes | 8.9 in. from the rear face of P1 toward N1 |
| SP39 | M81824/1-1 | Red | PT EXC- | T39 to P1-39 | C113 blue, C114 blue | 950 | C115 blue, T39 | 1229 | 304 | 1510 | Yes | 10.2 in. from the rear face of P1 toward N1 |
| SP38 | M81824/1-1 | Red | PT EXC+ | T38 to P1-38 | C113 white, C114 white | 950 | C115 white, T38 | 1229 | 304 | 1510 | Yes | 11.5 in. from the rear face of P1 toward N1 |
| SP52 | M81824/1-2 | Blue | PT SHIELDS | T52 to P1-52 | C113 shield, C114 shield | 1508 | C115 shield, T52 | 1508 | 779 | 2680 | Yes | 12.8 in. from the rear face of P1 toward N1 |
| SP5A | M81824/1-2 | Blue | TX +28V | C222T to P5-A | C222 (18 AWG) | 1900 | C222T (20 AWG) | 1216 | 779 | 2680 | Yes | 52 in. from N7, between Rib 3 (49) and the clamp (57). Decision 2 |
| SP5B | M81824/1-2 | Blue | TX RTN | C223T to P5-B | C223 (18 AWG) | 1900 | C223T (20 AWG) | 1216 | 779 | 2680 | Yes | 54 in. from N7, between Rib 3 (49) and the clamp (57). Decision 2 |
| Tails in W41A: M22759/32-22-9, cut 20 in., trim at the splice. Tails in W41B: M22759/16-20-9, cut 18 in., trim at the splice. |   |   |   |   |   |   |   |   |   |   |   |   |
| If S/N 006 ever takes 22 AWG four-conductor cable in W41A, SP38 and SP39 must be rechecked. The plan here keeps 24 AWG there. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 1d Unused cavities**

| Unused cavities: 41 per set, 164 for the job |   |   |   |   |   |
|---|---|---|---|---|---|
| Fit an uncrimped contact and one sealing plug MS27488-22-2 behind it in every cavity below (CMFT-HS-012, 3.5). |   |   |   |   |   |
| P3, P4, P5, J12, J13, P12, P13 and P21 to P24 have no unused cavities. |   |   |   |   |   |
| Connector | Assembly | Cavities, S/N 003 and 004 | Cavities, S/N 005 and 006 | Contact | Qty per set |
| P1 | W41A | 7, 14, 21, 28, 29, 36, 37, 46, 47, 48, 49, 53, 54, 55 | 7, 14, 21, 28, 29, 36, 37, 44, 45, 46, 49, 53, 54, 55 | M39029/58-360 | 14 |
| P2 | W41A | 13 | 13 | M39029/58-360 | 1 |
| J10 | W41A | 64, 65, 66 | 64, 65, 66 | M39029/56-348 | 3 |
| J11 | W41A | 13 | 13 | M39029/56-348 | 1 |
| P10 | W41B | 64, 65, 66 | 64, 65, 66 | M39029/58-360 | 3 |
| P11 | W41B | 13 | 13 | M39029/58-360 | 1 |
| P31 | W41B | 4, 5, 6 | 4, 5, 6 | M39029/56-348 | 3 |
| P32 | W41B | 4, 5, 6 | 4, 5, 6 | M39029/56-348 | 3 |
| P33 | W41B | 4, 5, 6 | 4, 5, 6 | M39029/56-348 | 3 |
| P34 | W41B | 4, 5, 6 | 4, 5, 6 | M39029/56-348 | 3 |
| P41 | W41B | 5, 6 | 5, 6 | M39029/56-348 | 2 |
| P42 | W41B | 5, 6 | 5, 6 | M39029/56-348 | 2 |
| P43 | W41B | 5, 6 | 5, 6 | M39029/56-348 | 2 |
| Total |   |   |   |   | 41 |

**Sheet: 2a Cut list**

| Cut list: every cable, every serial number (inches) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cut length = route + end allowance at each end (WI-20 section 1): 4 in. at shell 09 and 11, 6 in. at shell 17 and 19, 5 in. at a mini plug. All results are whole inches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cut every conductor in a cable to the full length. Trim at the splice. Amber = changed by ECN-7240-03 (N7 to N8 is 44, P34 branch 59, P43 branch 71; P54 branch stays 52). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assy | Cable | Cable P/N, S/N 003, 004, 005 | Cable P/N, S/N 006 | From | To | Route, S/N 003 and 004 | Route, S/N 005 and 006 | Allow. from | Allow. to | S/N 003 | S/N 004 | S/N 005 | S/N 006 | Job, ft | Path |
| W41A | C101 | M27500-24SB4T23 | M27500-24SB4T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C102 | M27500-24SB2T23 | M27500-24SB2T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C103 | M27500-24SB4T23 | M27500-24SB4T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C104 | M27500-24SB2T23 | M27500-24SB2T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C105 | M27500-24SB4T23 | M27500-24SB4T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C106 | M27500-24SB2T23 | M27500-24SB2T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C107 | M27500-24SB4T23 | M27500-24SB4T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C108 | M27500-24SB2T23 | M27500-24SB2T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C109 | M27500-24SB3T23 | M27500-24SB3T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C110 | M27500-24SB3T23 | M27500-24SB3T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C111 | M27500-24SB3T23 | M27500-24SB3T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C112 | M27500-24SB3T23 | M27500-24SB3T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C113 | M27500-24SB4T23 | M27500-24SB4T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C114 | M27500-24SB4T23 | M27500-24SB4T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C115 | M27500-24SB4T23 | M27500-24SB4T23 | P1 | J10 | 109 | 109 | 6 | 6 | 121 | 121 | 121 | 121 | 40.3333 | P1-N1-N2-N3-J10 |
| W41A | C116 | TCK-24-TSP | TCK-24-TSP | P2 | J11 | 109 | 109 | 4 | 4 | 117 | 117 | 117 | 117 | 39 | P2-N1-N2-N3-J11 |
| W41A | C117 | TCK-24-TSP | TCK-24-TSP | P2 | J11 | 109 | 109 | 4 | 4 | 117 | 117 | 117 | 117 | 39 | P2-N1-N2-N3-J11 |
| W41A | C118 | TCK-24-TSP | TCK-24-TSP | P2 | J11 | 109 | 109 | 4 | 4 | 117 | 117 | 117 | 117 | 39 | P2-N1-N2-N3-J11 |
| W41A | C119 | TCK-24-TSP | TCK-24-TSP | P2 | J11 | 109 | 109 | 4 | 4 | 117 | 117 | 117 | 117 | 39 | P2-N1-N2-N3-J11 |
| W41A | C120 | M27500-22SB2T23 | M27500-22SB2T23 | P3 | J13 | 113 | 113 | 4 | 4 | 121 | 121 | 121 | 121 | 40.3333 | P3-N1-N2-N3-J13 |
| W41A | C121 | M27500-22SB2T23 | M27500-22SB2T23 | P3 | J13 | 113 | 113 | 4 | 4 | 121 | 121 | 121 | 121 | 40.3333 | P3-N1-N2-N3-J13 |
| W41A | C122 | M22759/16-18-9 | M22759/16-18-9 | P4 | J12 | 112 | 112 | 4 | 4 | 120 | 120 | 120 | 120 | 40 | P4-N2-N3-J12 |
| W41A | C123 | M22759/16-18-9 | M22759/16-18-9 | P4 | J12 | 112 | 112 | 4 | 4 | 120 | 120 | 120 | 120 | 40 | P4-N2-N3-J12 |
| W41B | C201 | M27500-24SB4T23 | M27500-22SB4T23 | P10 | P21 | 80 | 80 | 6 | 4 | 90 | 90 | 90 | 90 | 30 | P10-N4-N5-P21 |
| W41B | C202 | M27500-24SB2T23 | M27500-24SB2T23 | P10 | P21 | 80 | 80 | 6 | 4 | 90 | 90 | 90 | 90 | 30 | P10-N4-N5-P21 |
| W41B | C203 | M27500-24SB4T23 | M27500-22SB4T23 | P10 | P22 | 86 | 86 | 6 | 4 | 96 | 96 | 96 | 96 | 32 | P10-N4-N5-P22 |
| W41B | C204 | M27500-24SB2T23 | M27500-24SB2T23 | P10 | P22 | 86 | 86 | 6 | 4 | 96 | 96 | 96 | 96 | 32 | P10-N4-N5-P22 |
| W41B | C205 | M27500-24SB4T23 | M27500-22SB4T23 | P10 | P23 | 119 | 119 | 6 | 4 | 129 | 129 | 129 | 129 | 43 | P10-N4-N5-N6-P23 |
| W41B | C206 | M27500-24SB2T23 | M27500-24SB2T23 | P10 | P23 | 119 | 119 | 6 | 4 | 129 | 129 | 129 | 129 | 43 | P10-N4-N5-N6-P23 |
| W41B | C207 | M27500-24SB4T23 | M27500-22SB4T23 | P10 | P24 | 125 | 125 | 6 | 4 | 135 | 135 | 135 | 135 | 45 | P10-N4-N5-N6-P24 |
| W41B | C208 | M27500-24SB2T23 | M27500-24SB2T23 | P10 | P24 | 125 | 125 | 6 | 4 | 135 | 135 | 135 | 135 | 45 | P10-N4-N5-N6-P24 |
| W41B | C209 | M27500-24SB3T23 | M27500-24SB3T23 | P10 | P31 | 75 | 75 | 6 | 4 | 85 | 85 | 85 | 85 | 28.3333 | P10-N4-N5-P31 |
| W41B | C210 | M27500-24SB3T23 | M27500-24SB3T23 | P10 | P32 | 113 | 113 | 6 | 4 | 123 | 123 | 123 | 123 | 41 | P10-N4-N5-N6-P32 |
| W41B | C211 | M27500-24SB3T23 | M27500-24SB3T23 | P10 | P33 | 172 | 172 | 6 | 4 | 182 | 182 | 182 | 182 | 60.6667 | P10-N4-N5-N6-N7-P33 |
| W41B | C212 | M27500-24SB3T23 | M27500-24SB3T23 | P10 | P34 | 197 | 249 | 6 | 4 | 207 | 207 | 259 | 259 | 77.6667 | P10-N4-N5-N6-N7-N8-P34 |
| W41B | C213 | M27500-24SB4T23 | M27500-22SB4T23 | P10 | P41 | 134 | 134 | 6 | 4 | 144 | 144 | 144 | 144 | 48 | P10-N4-N5-N6-P41 |
| W41B | C214 | M27500-24SB4T23 | M27500-22SB4T23 | P10 | P42 | 180 | 180 | 6 | 4 | 190 | 190 | 190 | 190 | 63.3333 | P10-N4-N5-N6-N7-P42 |
| W41B | C215 | M27500-24SB4T23 | M27500-22SB4T23 | P10 | P43 | 220 | 261 | 6 | 4 | 230 | 230 | 271 | 271 | 83.5 | P10-N4-N5-N6-N7-N8-P43 |
| W41B | C216 | TCK-24-TSP | TCK-24-TSP | P11 | P51 | 96 | 96 | 4 | 5 | 105 | 105 | 105 | 105 | 35 | P11-N4-N5-P51 |
| W41B | C217 | TCK-24-TSP | TCK-24-TSP | P11 | P52 | 140 | 140 | 4 | 5 | 149 | 149 | 149 | 149 | 49.6667 | P11-N4-N5-N6-P52 |
| W41B | C218 | TCK-24-TSP | TCK-24-TSP | P11 | P53 | 187 | 187 | 4 | 5 | 196 | 196 | 196 | 196 | 65.3333 | P11-N4-N5-N6-N7-P53 |
| W41B | C219 | TCK-24-TSP | TCK-24-TSP | P11 | P54 | 230 | 244 | 4 | 5 | 239 | 239 | 253 | 253 | 82 | P11-N4-N5-N6-N7-N8-P54 |
| W41B | C220 | M27500-22SB2T23 | M27500-22SB2T23 | P13 | P5 | 213 | 213 | 4 | 4 | 221 | 221 | 221 | 221 | 73.6667 | P13-N4-N5-N6-N7-P5 |
| W41B | C221 | M27500-22SB2T23 | M27500-22SB2T23 | P13 | P5 | 213 | 213 | 4 | 4 | 221 | 221 | 221 | 221 | 73.6667 | P13-N4-N5-N6-N7-P5 |
| W41B | C222 | M22759/16-18-9 | M22759/16-18-9 | P12 | P5 | 211 | 211 | 4 | 4 | 219 | 219 | 219 | 219 | 73 | P12-N4-N5-N6-N7-P5 |
| W41B | C223 | M22759/16-18-9 | M22759/16-18-9 | P12 | P5 | 211 | 211 | 4 | 4 | 219 | 219 | 219 | 219 | 73 | P12-N4-N5-N6-N7-P5 |
| Total, feet |   |   |   |   |   |   |   |   |   | 532.917 | 532.917 | 541.833 | 541.833 | 2149.5 |   |
| The route columns hold the layout dimensions added up: click a cell to see them. Tails are not in this list: W41A 7 x 20 in. of M22759/32-22-9, W41B 2 x 18 in. of M22759/16-20-9, per set. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2b Cut plan**

| Cut plan: 184 pieces in cutting order |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cut each reel from top to bottom. Longest pieces come first, so a bad cut can still become a shorter piece. One piece, one reel, no splices to recover length. Lot K25-0907 (W41A 003 and 004) has no spare piece: if a cut goes bad, stop and see the lead. |   |   |   |   |   |   |   |   |   |   |   |
| "NEW" is cable on order. Write the maker's lot and our reel number on this sheet when it arrives. |   |   |   |   |   |   |   |   |   |   |   |
| Reel | Cable P/N | Maker's lot | Cut no. | S/N | Assembly | Cable | Length, in. | Length, ft | Left on reel after cut, ft | Cut by | Marked and tagged |
| R-0388 | M27500-24SB4T23 | K24-1162 | 1 | 005 | W41B-2 | C207 | 135 | 11.25 | 120.75 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 2 | 005 | W41B-2 | C205 | 129 | 10.75 | 110 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 3 | 005 | W41A-2 | C101 | 121 | 10.0833 | 99.9167 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 4 | 005 | W41A-2 | C103 | 121 | 10.0833 | 89.8333 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 5 | 005 | W41A-2 | C105 | 121 | 10.0833 | 79.75 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 6 | 005 | W41A-2 | C107 | 121 | 10.0833 | 69.6667 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 7 | 005 | W41A-2 | C113 | 121 | 10.0833 | 59.5833 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 8 | 005 | W41A-2 | C114 | 121 | 10.0833 | 49.5 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 9 | 006 | W41A-2 | C101 | 121 | 10.0833 | 39.4167 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 10 | 006 | W41A-2 | C103 | 121 | 10.0833 | 29.3333 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 11 | 006 | W41A-2 | C113 | 121 | 10.0833 | 19.25 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 12 | 006 | W41A-2 | C115 | 121 | 10.0833 | 9.1667 |   |   |
| R-0388 | M27500-24SB4T23 | K24-1162 | 13 | 005 | W41B-2 | C201 | 90 | 7.5 | 1.6667 |   |   |
| R-0391 | M27500-24SB4T23 | K24-1162 | 1 | 005 | W41B-2 | C215 | 271 | 22.5833 | 58.4167 |   |   |
| R-0391 | M27500-24SB4T23 | K24-1162 | 2 | 005 | W41B-2 | C213 | 144 | 12 | 46.4167 |   |   |
| R-0391 | M27500-24SB4T23 | K24-1162 | 3 | 005 | W41A-2 | C115 | 121 | 10.0833 | 36.3333 |   |   |
| R-0391 | M27500-24SB4T23 | K24-1162 | 4 | 006 | W41A-2 | C105 | 121 | 10.0833 | 26.25 |   |   |
| R-0391 | M27500-24SB4T23 | K24-1162 | 5 | 006 | W41A-2 | C114 | 121 | 10.0833 | 16.1667 |   |   |
| R-0391 | M27500-24SB4T23 | K24-1162 | 6 | 005 | W41B-2 | C203 | 96 | 8 | 8.1667 |   |   |
| R-0402 | M27500-24SB4T23 | K24-1162 | 1 | 005 | W41B-2 | C214 | 190 | 15.8333 | 22.1667 |   |   |
| R-0402 | M27500-24SB4T23 | K24-1162 | 2 | 006 | W41A-2 | C107 | 121 | 10.0833 | 12.0833 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 1 | 003 | W41B-1 | C215 | 230 | 19.1667 | 98.8333 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 2 | 003 | W41B-1 | C213 | 144 | 12 | 86.8333 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 3 | 004 | W41B-1 | C213 | 144 | 12 | 74.8333 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 4 | 003 | W41B-1 | C207 | 135 | 11.25 | 63.5833 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 5 | 004 | W41B-1 | C207 | 135 | 11.25 | 52.3333 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 6 | 003 | W41B-1 | C205 | 129 | 10.75 | 41.5833 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 7 | 004 | W41B-1 | C205 | 129 | 10.75 | 30.8333 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 8 | 004 | W41B-1 | C203 | 96 | 8 | 22.8333 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 9 | 003 | W41B-1 | C201 | 90 | 7.5 | 15.3333 |   |   |
| R-0417 | M27500-24SB4T23 | K25-0318 | 10 | 004 | W41B-1 | C201 | 90 | 7.5 | 7.8333 |   |   |
| R-0418 | M27500-24SB4T23 | K25-0318 | 1 | 004 | W41B-1 | C215 | 230 | 19.1667 | 57.8333 |   |   |
| R-0418 | M27500-24SB4T23 | K25-0318 | 2 | 003 | W41B-1 | C214 | 190 | 15.8333 | 42 |   |   |
| R-0418 | M27500-24SB4T23 | K25-0318 | 3 | 004 | W41B-1 | C214 | 190 | 15.8333 | 26.1667 |   |   |
| R-0418 | M27500-24SB4T23 | K25-0318 | 4 | 003 | W41B-1 | C203 | 96 | 8 | 18.1667 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 1 | 003 | W41A-1 | C114 | 121 | 10.0833 | 85.9167 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 2 | 003 | W41A-1 | C115 | 121 | 10.0833 | 75.8333 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 3 | 004 | W41A-1 | C101 | 121 | 10.0833 | 65.75 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 4 | 004 | W41A-1 | C103 | 121 | 10.0833 | 55.6667 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 5 | 004 | W41A-1 | C105 | 121 | 10.0833 | 45.5833 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 6 | 004 | W41A-1 | C107 | 121 | 10.0833 | 35.5 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 7 | 004 | W41A-1 | C113 | 121 | 10.0833 | 25.4167 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 8 | 004 | W41A-1 | C114 | 121 | 10.0833 | 15.3333 |   |   |
| R-0440 | M27500-24SB4T23 | K25-0907 | 9 | 004 | W41A-1 | C115 | 121 | 10.0833 | 5.25 |   |   |
| R-0446 | M27500-24SB4T23 | K25-0907 | 1 | 003 | W41A-1 | C101 | 121 | 10.0833 | 47.9167 |   |   |
| R-0446 | M27500-24SB4T23 | K25-0907 | 2 | 003 | W41A-1 | C103 | 121 | 10.0833 | 37.8333 |   |   |
| R-0446 | M27500-24SB4T23 | K25-0907 | 3 | 003 | W41A-1 | C105 | 121 | 10.0833 | 27.75 |   |   |
| R-0446 | M27500-24SB4T23 | K25-0907 | 4 | 003 | W41A-1 | C107 | 121 | 10.0833 | 17.6667 |   |   |
| R-0446 | M27500-24SB4T23 | K25-0907 | 5 | 003 | W41A-1 | C113 | 121 | 10.0833 | 7.5833 |   |   |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 1 | 006 | W41B-2 | C215 | 271 | 22.5833 | 77.4167 |   |   |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 2 | 006 | W41B-2 | C214 | 190 | 15.8333 | 61.5833 |   |   |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 3 | 006 | W41B-2 | C213 | 144 | 12 | 49.5833 |   |   |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 4 | 006 | W41B-2 | C207 | 135 | 11.25 | 38.3333 |   |   |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 5 | 006 | W41B-2 | C205 | 129 | 10.75 | 27.5833 |   |   |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 6 | 006 | W41B-2 | C203 | 96 | 8 | 19.5833 |   |   |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 7 | 006 | W41B-2 | C201 | 90 | 7.5 | 12.0833 |   |   |

… (128 more rows in the original file)

**Sheet: 2c Reels and lots**

| Reels and lots |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Available = measured less allocated to other work orders. Every assembly takes each cable part number from one lot (CMFT-HS-012, 3.2). |   |   |   |   |   |   |
| Reel | Cable P/N | Maker's lot | Available, ft | Cut, ft | Left, ft | Feeds |
| R-0388 | M27500-24SB4T23 | K24-1162 | 132 | 130.333 | 1.6667 | W41A 005, W41A 006, W41B 005 |
| R-0391 | M27500-24SB4T23 | K24-1162 | 81 | 72.8333 | 8.1667 | W41A 005, W41A 006, W41B 005 |
| R-0402 | M27500-24SB4T23 | K24-1162 | 38 | 25.9167 | 12.0833 | W41A 006, W41B 005 |
| R-0417 | M27500-24SB4T23 | K25-0318 | 118 | 110.167 | 7.8333 | W41B 003, W41B 004 |
| R-0418 | M27500-24SB4T23 | K25-0318 | 77 | 58.8333 | 18.1667 | W41B 003, W41B 004 |
| R-0425 | M27500-24SB4T23 | K25-0318 | 34 | 0 | 34 | Not cut. Keep for recuts of W41B 003 and 004 (same lot) |
| R-0440 | M27500-24SB4T23 | K25-0907 | 96 | 90.75 | 5.25 | W41A 003, W41A 004 |
| R-0446 | M27500-24SB4T23 | K25-0907 | 58 | 50.4167 | 7.5833 | W41A 003 |
| NEW-C | M27500-22SB4T23 | per cert at receipt | 100 | 87.9167 | 12.0833 | W41B 006 |
| R-0405 | M27500-24SB2T23 | K25-0442 | 380 | 311.333 | 68.6667 | All eight assemblies |
| R-0427 | M27500-24SB3T23 | K25-0877 | 95 | 90.0833 | 4.9167 | W41A 003, W41B 003 |
| R-0412 | M27500-24SB3T23 | K25-0611 | 210 | 184.5 | 25.5 | W41A 004, W41A 005, W41B 004, W41B 005 |
| NEW-A | M27500-24SB3T23 | per cert at receipt | 100 | 94.4167 | 5.5833 | W41A 006, W41B 006 |
| R-0399 | M27500-22SB2T23 | K24-1390 | 140 | 134.167 | 5.8333 | W41A 003, W41A 004, W41A 006, W41B 003, W41B 004 |
| NEW-B | M27500-22SB2T23 | per cert at receipt | 100 | 93.8333 | 6.1667 | W41A 005, W41B 005, W41B 006 |
| R-0371 | TCK-24-TSP | TK-8841 | 250 | 234.167 | 15.8333 | W41A 003, W41A 005, W41A 006, W41B 005, W41B 006 |
| R-0433 | TCK-24-TSP | TK-9027 | 160 | 153.833 | 6.1667 | W41A 004, W41B 003, W41B 004 |
| R-0420 | M22759/16-18-9 | H18-6023 | 300 | 226 | 74 | All eight assemblies |
| Lot in each assembly |   |   |   |   |   |   |
| Assembly | Four-cond., 24 AWG | Four-cond., 22 AWG | Pair, 24 AWG | Three-cond., 24 AWG | Pair, 22 AWG | Type K / 18 AWG wire |
| W41A-1 003 | K25-0907 | none | K25-0442 | K25-0877 | K24-1390 | TK-8841 / H18-6023 |
| W41B-1 003 | K25-0318 | none | K25-0442 | K25-0877 | K24-1390 | TK-9027 / H18-6023 |
| W41A-1 004 | K25-0907 | none | K25-0442 | K25-0611 | K24-1390 | TK-9027 / H18-6023 |
| W41B-1 004 | K25-0318 | none | K25-0442 | K25-0611 | K24-1390 | TK-9027 / H18-6023 |
| W41A-2 005 | K24-1162 | none | K25-0442 | K25-0611 | NEW-B | TK-8841 / H18-6023 |
| W41B-2 005 | K24-1162 | none | K25-0442 | K25-0611 | NEW-B | TK-8841 / H18-6023 |
| W41A-2 006 | K24-1162 | none | K25-0442 | NEW-A | K24-1390 | TK-8841 / H18-6023 |
| W41B-2 006 | none | NEW-C | K25-0442 | NEW-A | NEW-B | TK-8841 / H18-6023 |
| Do not use |   |   |   |   |   |   |
| Reel | Cable P/N | Maker's lot | Feet |   |   | Why |
| R-0359 | M27500-24SB4T23 | UNKNOWN | 120 |   |   | No certificate. CMFT-HS-012, 3.1 |
| R-0431 | M27500-24SB4T23 | K25-0318 | 150 |   |   | All of it is allocated to WO 26-118 |
| R-0405 | M27500-24SB2T23 | K25-0442 | 120 |   |   | 120 of its 500 ft belong to WO 26-118. Leave at least that much |
| R-0438 | TCJ-24-TSP | TJ-4410 | 190 |   |   | Type J, not type K. Same rack as the type K reels |
| R-0367 | M27500-20SB2T23 | K24-0718 | 88 |   |   | Not on this job |
| R-0444 | M27500-22SB3T23 | K25-0866 | 140 |   |   | Allocated to WO 26-121 |

**Sheet: 3a Cable**

| Cable and wire for the job (feet) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No attrition on cable (WI-20 section 2). Footage by serial number comes from the cut list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | S/N 003 | S/N 004 | S/N 005 | S/N 006 | Job | Certified and free in stock | Pull from stock | Short | Buy | Unit \$ | Cost \$ | Lead, working days | Order by | How it works out |
| M27500-24SB4T23 | Four conductor, 24 AWG, shielded | 155.083 | 155.083 | 158.5 | 70.5833 | 539.25 | 634 | 539.25 | 0 | 0 |   |   |   |   | Without decision 4 the job needs 627.17 ft. 634 ft is free, in three lots of 251, 229 and 154 ft. They cover seven assemblies, never eight, because an assembly may not mix lots. |
| M27500-22SB4T23 | Four conductor, 22 AWG, shielded (decision 4) | 0 | 0 | 0 | 87.9167 | 87.9167 | 0 | 0 | 87.92 | 100 | 2.31 | 231 | 3 | 2026-06-23 | W41B-2 S/N 006 only. Minimum cut is 100 ft. Full certificate, one lot. |
| M27500-24SB2T23 | Pair, 24 AWG, shielded | 77.8333 | 77.8333 | 77.8333 | 77.8333 | 311.333 | 380 | 311.333 | 0 | 0 |   |   |   |   | One reel, one lot. 120 ft left for WO 26-118. |
| M27500-24SB3T23 | Three conductor, 24 AWG, shielded | 90.0833 | 90.0833 | 94.4167 | 94.4167 | 369 | 305 | 274.583 | 94.42 | 100 | 1.52 | 152 | 5 | 2026-06-19 | Two lots, 210 and 95 ft. 305 ft is free but the job needs 369. Minimum cut is 100 ft. |
| M27500-22SB2T23 | Pair, 22 AWG, shielded | 57 | 57 | 57 | 57 | 228 | 140 | 134.167 | 93.83 | 100 | 1.36 | 136 | 4 | 2026-06-22 | One lot, 140 ft. Minimum cut is 100 ft. |
| TCK-24-TSP | Type K pair, 24 AWG, shielded | 96.4167 | 96.4167 | 97.5833 | 97.5833 | 388 | 410 | 388 | 0 | 0 |   |   |   |   | Enough in two lots, 250 and 160 ft. Next reel would be 7 weeks, so cut this with care: 6 ft is left on R-0433. |
| M22759/16-18-9 | Hook-up wire, 18 AWG, white | 56.5 | 56.5 | 56.5 | 56.5 | 226 | 300 | 226 | 0 | 0 |   |   |   |   | One reel. |
| M22759/32-22-9 | Hook-up wire, 22 AWG, white (W41A tails) | 11.6667 | 11.6667 | 11.6667 | 11.6667 | 46.6667 | 250 | 46.6667 | 0 | 0 |   |   |   |   | Seven 20 in. tails per set. Crimp samples come from the same spool. Lot H22-4471 |
| M22759/16-20-9 | Hook-up wire, 20 AWG, white (W41B tails) | 3 | 3 | 3 | 3 | 12 | 120 | 12 | 0 | 0 |   |   |   |   | Two 18 in. tails per set (decision 2). Lot H20-3126 |

**Sheet: 3b Parts**

| Parts for the job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attrition is added to the job total, not per set (WI-20 section 3). Contacts 5%, at least 4. Type K contacts 10%, at least 2. Sealing plugs 10%. Splices 10%, at least 2. Solder sleeves 5%. Connectors, backshells, caps none. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sets | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ship date | 2026-07-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop closed | 2026-07-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kit complete | 2026-06-26 | 14 working days before the ship date (WI-20 section 7) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Stock no. | W41A | W41B | Per set | Job net | Attrition rule | Attri-tion | Samples | Job total | On hand | Alloc-ated | Free | Pull | Short |
| Connectors, less contacts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D38999/26WE35PN | Plug, 17-35, pin, key N | OI-3016 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 0 |
| D38999/26WB35PN | Plug, 11-35, pin, key N | OI-3017 | 1 | 1 | 2 | 8 | none | 0 | 0 | 8 | 6 | 0 | 6 | 6 | 2 |
| D38999/26WB98PA | Plug, 11-98, pin, key A | OI-3032 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 5 | 0 | 5 | 4 | 0 |
| D38999/26WB2PN | Plug, 11-2, pin, key N | OI-3057 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 0 |
| D38999/20WF35SN | Wall receptacle, 19-35, socket, key N | OI-3065 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 4 | 1 | 3 | 3 | 1 |
| D38999/20WB35SN | Wall receptacle, 11-35, socket, key N | OI-3067 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 5 | 0 | 5 | 4 | 0 |
| D38999/20WB2SA | Wall receptacle, 11-2, socket, key A | OI-3073 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 0 |
| D38999/20WB98SB | Wall receptacle, 11-98, socket, key B | none | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 4 |
| D38999/26WF35PN | Plug, 19-35, pin, key N | OI-3081 | 0 | 1 | 1 | 4 | none | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 0 |
| D38999/26WB2PA | Plug, 11-2, pin, key A | none | 0 | 1 | 1 | 4 | none | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 4 |
| D38999/26WB98PB | Plug, 11-98, pin, key B | OI-3040 | 0 | 1 | 1 | 4 | none | 0 | 0 | 4 | 2 | 0 | 2 | 2 | 2 |
| D38999/26WB98SN | Plug, 11-98, socket, key N | OI-3050 | 0 | 1 | 1 | 4 | none | 0 | 0 | 4 | 6 | 2 | 4 | 4 | 0 |
| D38999/26WA35SN | Plug, 9-35, socket, key N | OI-3088 | 0 | 2 | 2 | 8 | none | 0 | 0 | 8 | 18 | 0 | 18 | 8 | 0 |
| D38999/26WA35SA | Plug, 9-35, socket, key A | OI-3092 | 0 | 2 | 2 | 8 | none | 0 | 0 | 8 | 3 | 0 | 3 | 3 | 5 |
| D38999/26WA35SB | Plug, 9-35, socket, key B | OI-3098 | 0 | 4 | 4 | 16 | none | 0 | 0 | 16 | 16 | 4 | 12 | 12 | 4 |
| D38999/26WA35SC | Plug, 9-35, socket, key C | OI-3100 | 0 | 3 | 3 | 12 | none | 0 | 0 | 12 | 13 | 0 | 13 | 12 | 0 |
| Contacts (used cavities and unused cavities) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M39029/58-360 | Contact, pin, 22D | OI-3308 | 60 | 71 | 131 | 524 | 5%, min 4 | 27 | 6 | 557 | 1240 | 500 | 740 | 557 | 0 |
| M39029/56-348 | Contact, socket, 22D | OI-3317 | 71 | 66 | 137 | 548 | 5%, min 4 | 28 | 6 | 582 | 610 | 150 | 460 | 460 | 122 |
| M39029/58-363 | Contact, pin, 20 | OI-3323 | 6 | 6 | 12 | 48 | 5%, min 4 | 4 | 3 | 55 | 240 | 0 | 240 | 55 | 0 |
| M39029/56-351 | Contact, socket, 20 | OI-3326 | 6 | 6 | 12 | 48 | 5%, min 4 | 4 | 6 | 58 | 44 | 0 | 44 | 44 | 14 |
| M39029/58-364 | Contact, pin, 16 | OI-3334 | 2 | 2 | 4 | 16 | 5%, min 4 | 4 | 3 | 23 | 60 | 10 | 50 | 23 | 0 |
| M39029/56-352 | Contact, socket, 16 | OI-3337 | 2 | 0 | 2 | 8 | 5%, min 4 | 4 | 3 | 15 | 31 | 0 | 31 | 15 | 0 |
| TCC-22D-P-CR | Contact, pin, 22D, Chromel (KP) | OI-3351 | 4 | 4 | 8 | 32 | 10%, min 2 | 4 | 3 | 39 | 18 | 0 | 18 | 18 | 21 |
| TCC-22D-P-AL | Contact, pin, 22D, Alumel (KN) | OI-3354 | 4 | 4 | 8 | 32 | 10%, min 2 | 4 | 3 | 39 | 14 | 0 | 14 | 14 | 25 |
| TCC-22D-S-CR | Contact, socket, 22D, Chromel (KP) | none | 4 | 0 | 4 | 16 | 10%, min 2 | 2 | 3 | 21 | 0 | 0 | 0 | 0 | 21 |
| TCC-22D-S-AL | Contact, socket, 22D, Alumel (KN) | OI-3362 | 4 | 0 | 4 | 16 | 10%, min 2 | 2 | 3 | 21 | 6 | 0 | 6 | 6 | 15 |
| Termination |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MS27488-22-2 | Sealing plug, 22D, black | OI-3378 | 19 | 22 | 41 | 164 | 10% | 17 | 0 | 181 | 160 | 0 | 160 | 160 | 21 |
| M81824/1-1 | Splice, red | OI-3390 | 4 | 0 | 4 | 16 | 10%, min 2 | 2 | 0 | 18 | 34 | 0 | 34 | 18 | 0 |
| M81824/1-2 | Splice, blue | OI-3395 | 2 | 2 | 4 | 16 | 10%, min 2 | 2 | 0 | 18 | 9 | 0 | 9 | 9 | 9 |
| M81824/1-3 | Splice, yellow | OI-3401 | 1 | 0 | 1 | 4 | 10%, min 2 | 2 | 0 | 6 | 9 | 4 | 5 | 5 | 1 |
| SST-24-22W | Solder sleeve, 22 AWG lead | OI-3409 | 42 | 21 | 63 | 252 | 5% | 13 | 0 | 265 | 300 | 60 | 240 | 240 | 25 |
| Backshells and caps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BS-3809-S | Backshell, straight, shell 09 | OI-3506 | 0 | 11 | 11 | 44 | none | 0 | 0 | 44 | 30 | 0 | 30 | 30 | 14 |
| BS-3811-S | Backshell, straight, shell 11 | OI-3513 | 6 | 4 | 10 | 40 | none | 0 | 0 | 40 | 40 | 6 | 34 | 34 | 6 |
| BS-3817-S | Backshell, straight, shell 17 | OI-3525 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 5 | 0 | 5 | 4 | 0 |
| BS-3819-S | Backshell, straight, shell 19 | OI-3532 | 1 | 1 | 2 | 8 | none | 0 | 0 | 8 | 8 | 0 | 8 | 8 | 0 |
| DC-P09 | Cap, plug, shell 09 | OI-3546 | 0 | 11 | 11 | 44 | none | 0 | 0 | 44 | 60 | 0 | 60 | 44 | 0 |
| DC-P11 | Cap, plug, shell 11 | OI-3547 | 3 | 4 | 7 | 28 | none | 0 | 0 | 28 | 20 | 0 | 20 | 20 | 8 |
| DC-P17 | Cap, plug, shell 17 | OI-3550 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 6 | 0 | 6 | 4 | 0 |
| DC-P19 | Cap, plug, shell 19 | OI-3551 | 0 | 1 | 1 | 4 | none | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 0 |
| DC-R11 | Cap, receptacle, shell 11 | OI-3558 | 3 | 0 | 3 | 12 | none | 0 | 0 | 12 | 15 | 0 | 15 | 12 | 0 |
| DC-R19 | Cap, receptacle, shell 19 | OI-3562 | 1 | 0 | 1 | 4 | none | 0 | 0 | 4 | 2 | 0 | 2 | 2 | 2 |
| Consumables (shop estimate, no shortage) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MKR-187-W | Marker sleeve, 3/16 | OI-3741 | 44 | 54 | 98 | 392 | none | 0 | 0 | 392 | 1800 | 0 | 1800 | 392 | 0 |
| MKR-125-W | Marker sleeve, 1/8 | OI-3736 | 18 | 8 | 26 | 104 | none | 0 | 0 | 104 | 2400 | 0 | 2400 | 104 | 0 |
| MKR-500-W | Marker sleeve, 1/2 | OI-3744 | 4 | 7 | 11 | 44 | none | 0 | 0 | 44 | 320 | 0 | 320 | 44 | 0 |
| LBL-200 | Wrap label | OI-3753 | 3 | 2 | 5 | 20 | none | 0 | 0 | 20 | 150 | 0 | 150 | 20 | 0 |
| ATUM-6/2-0 | Adhesive-lined shrink, 1/4 (ft) | OI-3727 | 0 | 2 | 2 | 8 | none | 0 | 0 | 8 | 44 | 0 | 44 | 8 | 0 |
| A-A-52081-C-3 | Lacing tape (rolls; job needs 1) | OI-3756 | 0 | 0.25 | 0.25 | 1 | none | 0 | 0 | 1 | 3 | 0 | 3 | 1 | 0 |
| A-A-59163 | Self-fusing silicone tape (rolls; job needs 1) | OI-3763 | 0 | 0.25 | 0.25 | 1 | none | 0 | 0 | 1 | 6 | 0 | 6 | 1 | 0 |

… (6 more rows and more columns in the original file)

**Sheet: 3c Buy list**

| Buy list for Luz: Tri-Basin quote TB-60942 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Kit must be complete on Friday, June 26. Order by = last day that still gets it to our dock by then, at the quoted lead time. |   |   |   |   |   |   |   |   |   |   |
| Plan: put everything without a hold on one order on Wednesday, June 10. Orders marked "after Yes" wait for Katherine's answer on Friday, June 12. |   |   |   |   |   |   |   |   |   |   |
| Order by | Part no. | Description | Buy | UOM | Unit \$ | Cost \$ | Lead, working days | Here by, if ordered on that day | When to place it | Remarks |
| 2026-06-10 | D38999/26WA35SA | Plug, 9-35, socket, key A | 5 | ea | 49.3 | 246.5 | 12 | 2026-06-26 | June 10. Do not wait for Friday | P22, P24. Twelve working days. If ordered Friday, June 12, it lands June 30 and the job ships July 21 |
| 2026-06-11 | D38999/20WB98SB | Wall receptacle, 11-98, socket, key B | 4 | ea | 54.9 | 219.6 | 11 | 2026-06-26 | June 10, one order | J13. Stock has key N only (OI-3074). Do not use it |
| 2026-06-11 | D38999/26WB2PA | Plug, 11-2, pin, key A | 4 | ea | 57.75 | 231 | 11 | 2026-06-26 | June 10, one order | P12. Stock has key N only (OI-3057), which is for P4 |
| 2026-06-12 | D38999/20WF35SN | Wall receptacle, 19-35, socket, key N | 1 | ea | 88.2 | 88.2 | 10 | 2026-06-26 | June 10, one order | J10. 1 on hand is allocated to WO 26-121 |
| 2026-06-12 | D38999/26WB98PB | Plug, 11-98, pin, key B | 2 | ea | 58.1 | 116.2 | 10 | 2026-06-26 | June 10, one order | P13 |
| 2026-06-12 | TCC-22D-P-AL | Contact, pin, 22D, Alumel (KN) | 25 | ea | 9.8 | 245 | 10 | 2026-06-26 | June 10, one order | P2 and P11, TC -. P2 needs these whatever the answer to decision 5, so do not hold them |
| 2026-06-12 | TCC-22D-P-CR | Contact, pin, 22D, Chromel (KP) | 25 | ea | 9.8 | 245 | 10 | 2026-06-26 | June 10, one order | P2 and P11, TC +. P2 needs these whatever the answer to decision 5, so do not hold them |
| 2026-06-12 | TCC-22D-S-AL | Contact, socket, 22D, Alumel (KN) | 25 | ea | 11.25 | 281.25 | 10 | 2026-06-26 | After Yes to decision 5, Friday June 12. Last day | J11, TC - |
| 2026-06-12 | TCC-22D-S-CR | Contact, socket, 22D, Chromel (KP) | 25 | ea | 11.25 | 281.25 | 10 | 2026-06-26 | After Yes to decision 5, Friday June 12. Last day | J11, TC + |
| 2026-06-15 | D38999/26WA35SB | Plug, 9-35, socket, key B | 4 | ea | 49.3 | 197.2 | 9 | 2026-06-26 | June 10, one order | P31, P32, P33, P34. 4 on hand are allocated to WO 26-121 |
| 2026-06-16 | D38999/26WB35PN | Plug, 11-35, pin, key N | 2 | ea | 61.4 | 122.8 | 8 | 2026-06-26 | June 10, one order | P2, P11 |
| 2026-06-17 | BS-3809-S | Backshell, straight, shell 09 | 14 | ea | 31.5 | 441 | 7 | 2026-06-26 | June 10, one order | P21-P24, P31-P34, P41-P43. Not BS-3909-S (90 degree) |
| 2026-06-17 | BS-3811-S | Backshell, straight, shell 11 | 6 | ea | 33.1 | 198.6 | 7 | 2026-06-26 | June 10, one order | P2, P3, P4, J11, J12, J13, P11, P12, P13, P5. 6 on hand are allocated to WO 26-118 |
| 2026-06-19 | M27500-24SB3T23 | Cable, 24 AWG, 3 cond, shielded | 100 | ft | 1.52 | 152 | 5 | 2026-06-26 | June 10, one order | S/N 006, both halves. One lot per cut |
| 2026-06-22 | M27500-22SB2T23 | Cable, 22 AWG, pair, shielded | 100 | ft | 1.36 | 136 | 4 | 2026-06-26 | June 10, one order | S/N 005 both halves, S/N 006 pod half. One lot per cut |
| 2026-06-23 | DC-P11 | Cap, plug, shell 11 | 8 | ea | 4.1 | 32.8 | 3 | 2026-06-26 | June 10, one order | P2, P3, P4, P11, P12, P13, P5 |
| 2026-06-23 | DC-R19 | Cap, receptacle, shell 19 | 2 | ea | 6.2 | 12.4 | 3 | 2026-06-26 | June 10, one order | J10 |
| 2026-06-23 | M27500-22SB4T23 | Cable, 22 AWG, 4 cond, shielded | 100 | ft | 2.31 | 231 | 3 | 2026-06-26 | After Yes to decision 4 | W41B-2 S/N 006 only. Order when decision 4 is Yes |
| 2026-06-23 | SST-24-22W | Solder sleeve, 22 AWG lead | 50 | ea | 1.92 | 96 | 3 | 2026-06-26 | June 10, one order | 21 shielded cables x 2 ends in W41A, 1 end in W41B |
| 2026-06-24 | M39029/56-348 | Contact, socket, 22D | 200 | ea | 1.62 | 324 | 2 | 2026-06-26 | June 10, one order | J10, J11 9-13, P21 to P43. 150 are allocated to WO 26-118 |
| 2026-06-24 | M39029/56-351 | Contact, socket, 20 | 50 | ea | 1.48 | 74 | 2 | 2026-06-26 | June 10, one order | J13, P5 |
| 2026-06-24 | M81824/1-2 | Splice, blue | 25 | ea | 3.4 | 85 | 2 | 2026-06-26 | June 10, one order | SP51, SP52; SP5A, SP5B (decision 2) |
| 2026-06-24 | M81824/1-3 | Splice, yellow | 10 | ea | 3.85 | 38.5 | 2 | 2026-06-26 | June 10, one order | SP50. 4 on hand are allocated to WO 26-121 |
| 2026-06-24 | MS27488-22-2 | Sealing plug, 22D, black | 100 | ea | 0.18 | 18 | 2 | 2026-06-26 | June 10, one order | One behind every unused cavity. See sheet 1d |
| Total |   |   |   |   |   | 4113.3 |   |   |   | Parts only. Freight is FOB Ontario |
| Tri-Basin will-call is Tuesday and Friday. June 26 is a Friday. Ask Wanda Daniels to confirm every line for pickup no later than that day. |   |   |   |   |   |   |   |   |   |   |
| Ask for certificates with lot numbers on every line. CMFT-HS-012 does not accept material without them. |   |   |   |   |   |   |   |   |   |   |
| Do not buy: 24 AWG four-conductor surplus (no certificate); 500 ft mill reel (10 weeks, 500 ft minimum); Constantan or Iron contacts (type K is Chromel and Alumel). |   |   |   |   |   |   |   |   |   |   |

**Sheet: 3d Crimp samples**

| Crimp samples: 13 combinations, 39 samples |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Pull three of each before production crimping (WI-20 section 4). Record contact, wire size, tool serial number and pull (CMFT-HS-012, 5.5). Wire for samples comes from offcuts. |   |   |   |   |   |   |   |   |   |   |
| Set the selector from the positioner data plate. \* Confirm the positioner and setting for TCC contacts against the maker's data before the first sample. |   |   |   |   |   |   |   |   |   |   |
| Contact | AWG | Used at | Frame | Frame S/N | Positioner | Min. pull, lbf | Pull 1 | Pull 2 | Pull 3 | Selector |
| M39029/58-360 | 24 | P1, P10 conductors | AFM8 OI-T-021 | 60418 | K42 (M22520/2-09) OI-T-026 | 8 |   |   |   |   |
| M39029/58-360 | 22 | Tails at P1; shield leads at P2, P10, P11 | AFM8 OI-T-021 | 60418 | K42 (M22520/2-09) OI-T-026 | 12 |   |   |   |   |
| TCC-22D-P-CR | 24 | P2, P11 odd cavities 1-7 | AFM8 OI-T-021 | 60418 | K42 (M22520/2-09) OI-T-026 \* | 8 |   |   |   |   |
| TCC-22D-P-AL | 24 | P2, P11 even cavities 2-8 | AFM8 OI-T-021 | 60418 | K42 (M22520/2-09) OI-T-026 \* | 8 |   |   |   |   |
| M39029/56-348 | 24 | J10, P21-P43 conductors | AFM8 OI-T-022 | 61277 | K40 (M22520/2-07) OI-T-024 | 8 |   |   |   |   |
| M39029/56-348 | 22 | Shield leads at J10, J11; S/N 006 22 AWG conductors | AFM8 OI-T-022 | 61277 | K40 (M22520/2-07) OI-T-024 | 12 |   |   |   |   |
| TCC-22D-S-CR | 24 | J11 odd cavities 1-7 | AFM8 OI-T-022 | 61277 | K40 (M22520/2-07) OI-T-024 \* | 8 |   |   |   |   |
| TCC-22D-S-AL | 24 | J11 even cavities 2-8 | AFM8 OI-T-022 | 61277 | K40 (M22520/2-07) OI-T-024 \* | 8 |   |   |   |   |
| M39029/58-363 | 22 | P3, P13 | AFM8 OI-T-022 | 61277 | K43 (M22520/2-10) OI-T-027 | 12 |   |   |   |   |
| M39029/56-351 | 22 | J13; P5 cavities C to F | AFM8 OI-T-022 | 61277 | K43 (M22520/2-10) OI-T-027 | 12 |   |   |   |   |
| M39029/56-351 | 20 | P5 cavities A, B (20 AWG tails) | AFM8 OI-T-022 | 61277 | K43 (M22520/2-10) OI-T-027 | 20 |   |   |   |   |
| M39029/58-364 | 18 | P4, P12 | AF8 OI-T-011 | 114207 | TH163 (M22520/1-04) OI-T-014 | 32 |   |   |   |   |
| M39029/56-352 | 18 | J12 | AF8 OI-T-011 | 114207 | TH163 (M22520/1-04) OI-T-014 | 32 |   |   |   |   |
| Do not use OI-T-012: calibration ran out May 29 and it is out of the building until June 15. Other register heads and positioners (TH1A, K13-1, K41) are not for these contacts. |   |   |   |   |   |   |   |   |   |   |

… (2 more sheets in the original file: 4a Test points, 4b TX voltage)
