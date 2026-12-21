# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4418\_rev\_E\_memo.docx

[Open the file](output/4418_rev_E_memo.docx) · Word document, 40 KB

**4418 brackets: program O04418 rev E**

To: Selam Flores Copy: Adam Ross, Wanda Okafor October 14, 2026

**Rev E should run a load in about 46 minutes door to door, down from 97. We make the November 6 truck: 80 loads, off the mill Monday 10/26, one working day ahead of the last safe day.** The 46 is calculated. Rev E has not cut metal yet. Adam’s prove-out on Thursday 10/15 is the real test.

##### What changed

- **Each tool does all four stations before it changes** (1, 2, 4, 3). Tool changes drop from 52 a load to 13. Every part still sees its tools in the same order as today.

- **One M00 instead of four.** All 8 screws go in and all 12 straps come off in one stop.

- **Roughing is deeper and faster.** T8 now roughs the pocket as well as the bore, so T7 only has walls, slots and c-bores. T8 runs 6,000 rpm, the side lock limit. The outside takes two depths, not one, because T8’s flutes are .875 long and the cut is 1.03.

- **T9 makes one pass, not two, on the pocket, slots and outside,** and feeds faster there. The drawing allows Ra 125 and ±.005 or more on all of them.

- **L-only loads.** Block delete ON skips stations 3 and 4. We need this because the order is 160 L and 120 R.

##### What I left alone, and why

- **Brg bore finish:** same speed, feed, passes and spring pass, and each station keeps its own wear number (D21 to D24). It costs 4 minutes a load, but it is why Alice’s bores check good.

- **15/64 drill and reamer:** same speeds and feeds. Alice has checked the holes at these numbers. Bore and dowels are still finished in the same clamping, before the M00.

- **No. 7 drill still pecks .100.** Wanda’s 9/3 test showed what happens without it. The carbide No. 7 stays on the shelf: one only, coated for steel, and 1.10 of flute is too short to clear chips from a .90 hole.

- **T9 stays at 5,200 rpm.** At 7,500 it sang and left chatter (7/14).

- **Susan’s six end mills: not using them.** The AlTiN coating is made for steel, and aluminum tends to weld to it. Four flutes leave less chip room in a full-width slot. Her numbers came from 4140. Her 50 percent would put T9 at 7,800 rpm, over the machine’s top speed. Save them for a steel job.

##### Minutes per load

| **Tool**                         | **Rev D**             | **Rev E**                        | **Before** | **After** |
|----------------------------------|-----------------------|----------------------------------|------------|-----------|
| T1 spot drill                    | 2500 rpm, F15         | 4000 rpm, F20                    | 3.4        | 1.5       |
| T2 No. 7 drill                   | 2800, F14             | 5000, F25, same peck             | 5.1        | 2.5       |
| T4 15/64 drill                   | 2400, F12             | same                             | 3.4        | 2.1       |
| T6 13/32 drill                   | 1800, F16, peck .15   | 2600, F23, peck .20              | 4.3        | 2.1       |
| T3 1/4-20 tap                    | 600, F30              | 1000, F50                        | 3.4        | 1.4       |
| T5 reamer                        | 1200, F12             | same                             | 3.5        | 2.0       |
| T8 bore rough (E: and pocket)    | 4000, F66, .20 deep   | 6000, F80 to F100, about .6 deep | 5.8        | 3.3       |
| T7 pocket, slots, c-bores        | 4500, F60 / F40 / F18 | 6000, F80 / F70 / F30            | 18.7       | 4.0       |
| T9 pocket, slots, brg bore       | 5200, F40 / F24 / F15 | 5200, F60 / F45 / F15            | 10.9       | 6.4       |
| T10 break edges                  | 5000, F50             | 6000, F100                       | 4.9        | 2.3       |
| T8 outside rough                 | 4000, F66, 4 depths   | 6000, F130, 2 depths             | 8.0        | 2.1       |
| T9 outside finish                | 5200, F40, 2 passes   | 5200, F75, 1 pass                | 6.4        | 1.7       |
| T10 break outside edge           | 5000, F50             | 6000, F100                       | 3.4        | 1.4       |
| **Program**                      |                       |                                  | **81.1**   | **32.8**  |
| Hand: load, unload, clean off    |                       |                                  | 5.6        | 5.6       |
| Hand: M00, screws in, straps off | 4 stops               | 1 stop                           | 10.4       | 7.3       |
| **Door to door**                 |                       |                                  | **97.1**   | **45.7**  |

**How I got the numbers.** Before is Yolanda’s 9/22 study, with the four stations added up. After is calculated from every move in rev E. I ran rev D through the same calculation first, and it came out at 81.6 minutes against her 81.1. Each tool change carries her measured time less the dwells I took out. Hand work uses her times for each station, with one stop’s door time, and 44 seconds to hose all four stations at the M00. T4 and T5 save time only on tool changes and air moves. Lines are rounded, so they may not add exactly. Rev D loads normally ran 96 to 100, so expect rev E to land between about 45 and 47.

##### The November 6 truck

**Yes.** A load makes 2 L and 2 R, so 70 full loads would leave us 20 L short and 20 R over, and Foothill will not take extras. L cannot go in stations 3 and 4, because the right strap there sits by the L part’s fifth tapped hole.

- **60 full loads** (120 L, 120 R), then **20 L-only loads** (40 L) at about 25 minutes each. That is 54 hours of running. We have 67.5 open by the end of 10/27, after the 3-hour prove-out. Rev D would need about 113.

|              | **Thu 15** | **Fri 16** | **Mon 19** | **Tue 20** | **Wed 21** | **Thu 22** | **Fri 23** | **Mon 26** | **Tue 27** |
|--------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|
| Full loads   | 7          | 9          | 10         | 8          | 11         | 11         | 4          |            | spare      |
| L-only loads |            |            |            |            |            |            | 5          | 15         | spare      |

- **Last safe day on the mill is Tuesday 10/27.** Deburr and inspect 10/28, anodize van 7 am 10/29, back 7 am 11/5, count and pack 11/5, truck 11/6. Anodize is one lot, so every part has to be done first. If we slip, Adam’s two Saturdays (6 hours each) are the cushion. At 48 minutes a load we still finish 10/26.

- **Blanks:** 292 on the rack, 280 needed, so 12 spare. Count good R before starting the L-only loads. If R is short, run one more full load in place of an L-only load. Any extra R stays here.

- **Tools:** T7 has cut about 144 parts and the last one went 410. Change it after load 60 (three on the shelf). T8 works harder now and there is **one spare**, with no 3/4 rougher until mid-November.

- I counted no time for putting the fixture on and off between other jobs. If it comes off each day, use the slack for that. Madison also asked that the bores stay masked at anodize. Put bores and dowels on the Jurupa paperwork.

##### Adam: what to watch on the first load

I ran rev D and rev E through a cutting simulation. Both leave the same finished shape at all four stations, with no rapid into metal and no hit on a strap or stud. I had to assume standard collet nut and holder sizes, so watch the holders around the straps.

- **Before you start:** swap the long stud at station 3 for one of the 4 in. studs on the shelf. Rev E clears it either way (Z2.5 between stations, stud at 2.10), but it keeps catching Wanda.

- **Loading:** rev E has the same number as rev D, so it will replace it. Save rev D to USB first.

- **Settings:** block delete OFF, optional stop ON, rapids at 25 percent, single block through station 1 on each tool. Leave the offsets and D numbers alone.

- **T8 in the pocket (N800)** is the heaviest cut in the program. I estimate the load meter peaks near half as it runs into the corners. If it holds over 75, stop and turn the feed down.

- **T7 and T10 at 6,000 rpm** are new speeds. If either sings, bring the spindle down toward 5,000. In the slots, look for chips packing.

- **At the M00:** hose the c-bores out first. One station at a time, both screws in at 30 ft-lb, **then** the straps off. Count 8 screws in and 12 straps off before you close the door. A strap left on anywhere will get hit by T8 at N1800. For an L-only load it is 4 screws and 6 straps.

- **T8 outside (N1800)** now cuts .515 deep with only two screws holding the part. Listen for the part moving.

- **Restarts:** any M06 line, N100 to N2000. Never start in N4000 to N9500 after the M30. Those are cutting paths the program calls.

- **Alice, before load 2:** all four bores and dowels as usual, plus slot width (.531 ±.005), pocket and outside, because those lost their second pass. If a slot is tight or rough, tell me and I will put that pass back. On the slots alone it costs under a minute a load.

The setup sheet still says rev D and one station per M00. It needs updating once the first load checks good.

## O04418\_rev\_E.nc

[Open the file](output/O04418_rev_E.nc) · machine code (G-code), 20 KB

```
%
O04418 (4418 GATE SHAFT BRG BRACKET L/R REV E)
(REV E 10-14-26  SAME PARTS, LESS TIME. FIRST LOAD IS A PROVE-OUT)
(REV E WHAT CHANGED FROM REV D)
(  EACH TOOL DOES ALL 4 STATIONS BEFORE IT CHANGES. ORDER 1 2 4 3)
(  ONE M00 FOR ALL 4 STATIONS, NOT ONE PER STATION)
(  T8 ROUGHS THE POCKET TOO. T8 AND T7 TAKE DEEPER, FASTER CUTS)
(  T1 T2 T3 T6 T10 RUN FASTER. NO 7 DRILL STILL PECKS Q.1)
(  T9 ONE PASS ON POCKET, SLOTS, OUTSIDE. STILL 5200 RPM)
(REV E NOT CHANGED  BRG BORE FINISH CUTS, 15/64 DRILL AND REAMER)
(  SPEEDS AND FEEDS, ALL SIZES AND DEPTHS, ORDER OF TOOLS ON A PART)
(FIXTURE FX-4418, 4 STATIONS)
(G54 STA 1 = 4418-L   G55 STA 2 = 4418-L)
(G56 STA 3 = 4418-R   G57 STA 4 = 4418-R)
(X0 Y0 = CENTER OF BRG BORE, Z0 = TOP OF BLANK)
(6061-T6511 BLANK 1.000 X 5.25 X 7.25 SAWED)
(FULL LOAD, 2 L AND 2 R  = BLOCK DELETE OFF)
(L ONLY LOAD, STA 1 AND 2 = BLOCK DELETE ON, STA 3 AND 4 EMPTY)
(HEIGHTS  Z2.5 BETWEEN STATIONS, CLEARS THE 2.10 STUD AT STA 3)
(         Z.75 INSIDE A STATION, CLEARS THE .50 STRAPS)
(T9 BORE WEAR  D21 STA 1  D22 STA 2  D23 STA 3  D24 STA 4)
(COLD START ON ANY M06 LINE, N100 TO N2000)
(DO NOT COLD START IN N4000 TO N9500, THOSE ARE CUTTING PATHS)
(OLDER HISTORY)
(LM 04-11-19 FIRST RUN 8 PCS)
(LM 06-12-19 POCKET ROUGH MOVED AHEAD OF BRG BORE FINISH)
(LM 02-03-22 REV C ADDED 5TH 1/4-20, SENSOR TAB)
(REV D 06-30-26 AR  NO CUTTING CHANGES, RENUMBERED TOOLS TO MATCH CART)

(======== STRAPS ON ========)

N100 T1 M06 (1/2 90DEG SPOT DRILL)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X.9723 Y-.9723 S4000 M03
G43 H01 Z2.5 M08
G04 P1.
Z.75
G98 G82 X.9723 Y-.9723 Z-.14 R.1 P200 F20.
X.9723 Y.9723
X-.9723 Y.9723
X-.9723 Y-.9723
G98 G82 X-1.8 Y0. Z-.135 R.1 P200 F20.
G98 G82 X-1.8 Y-2. Z-.15 R.1 P200 F20.
X-1.8 Y2.
X4.3 Y2.
G98 G82 X4.3 Y0. Z-.135 R.1 P200 F20.
G98 G82 X4.3 Y-1. Z-.14 R.1 P200 F20.
G98 G82 X4.3 Y-2. Z-.15 R.1 P200 F20.
G80
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X.9723 Y-.9723
Z.75
G98 G82 X.9723 Y-.9723 Z-.14 R.1 P200 F20.
X.9723 Y.9723
X-.9723 Y.9723
X-.9723 Y-.9723
G98 G82 X-1.8 Y0. Z-.135 R.1 P200 F20.
G98 G82 X-1.8 Y-2. Z-.15 R.1 P200 F20.
X-1.8 Y2.
X4.3 Y2.
G98 G82 X4.3 Y0. Z-.135 R.1 P200 F20.
G98 G82 X4.3 Y-1. Z-.14 R.1 P200 F20.
G98 G82 X4.3 Y-2. Z-.15 R.1 P200 F20.
G80
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X.9723 Y-.9723
/Z.75
/G98 G82 X.9723 Y-.9723 Z-.14 R.1 P200 F20.
/X.9723 Y.9723
/X-.9723 Y.9723
/X-.9723 Y-.9723
/G98 G82 X-1.8 Y0. Z-.135 R.1 P200 F20.
/G98 G82 X-1.8 Y-2. Z-.15 R.1 P200 F20.
/X-1.8 Y2.
/X4.3 Y2.
/G98 G82 X4.3 Y1. Z-.14 R.1 P200 F20.
/G98 G82 X4.3 Y0. Z-.135 R.1 P200 F20.
/G98 G82 X4.3 Y-2. Z-.15 R.1 P200 F20.
/G80
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X.9723 Y-.9723
/Z.75
/G98 G82 X.9723 Y-.9723 Z-.14 R.1 P200 F20.
/X.9723 Y.9723
/X-.9723 Y.9723
/X-.9723 Y-.9723
/G98 G82 X-1.8 Y0. Z-.135 R.1 P200 F20.
/G98 G82 X-1.8 Y-2. Z-.15 R.1 P200 F20.
/X-1.8 Y2.
/X4.3 Y2.
/G98 G82 X4.3 Y1. Z-.14 R.1 P200 F20.
/G98 G82 X4.3 Y0. Z-.135 R.1 P200 F20.
/G98 G82 X4.3 Y-2. Z-.15 R.1 P200 F20.
/G80
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N200 T2 M06 (NO 7 DRILL, KEEP Q.1 PECK)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X.9723 Y.9723 S5000 M03
G43 H02 Z2.5 M08
G04 P1.
Z.75
G98 G83 X.9723 Y.9723 Z-.9 R.1 Q.1 F25.
X-.9723 Y.9723
X-.9723 Y-.9723
X.9723 Y-.9723
X4.3 Y-1.
G80
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X.9723 Y.9723
Z.75
G98 G83 X.9723 Y.9723 Z-.9 R.1 Q.1 F25.
X-.9723 Y.9723
X-.9723 Y-.9723
X.9723 Y-.9723
X4.3 Y-1.
G80
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X.9723 Y.9723
/Z.75
/G98 G83 X.9723 Y.9723 Z-.9 R.1 Q.1 F25.
/X-.9723 Y.9723
/X-.9723 Y-.9723
/X.9723 Y-.9723
/X4.3 Y1.
/G80
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X.9723 Y.9723
/Z.75
/G98 G83 X.9723 Y.9723 Z-.9 R.1 Q.1 F25.
/X-.9723 Y.9723
/X-.9723 Y-.9723
/X.9723 Y-.9723
/X4.3 Y1.
/G80
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N400 T4 M06 (15/64 DRILL, SAME S F Q AS REV D)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X-1.8 Y0. S2400 M03
G43 H04 Z2.5 M08
G04 P1.
Z.75
G98 G83 X-1.8 Y0. Z-1.12 R.1 Q.1 F12.
X4.3 Y0.
G80
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X-1.8 Y0.
Z.75
G98 G83 X-1.8 Y0. Z-1.12 R.1 Q.1 F12.
X4.3 Y0.
G80
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X-1.8 Y0.
/Z.75
/G98 G83 X-1.8 Y0. Z-1.12 R.1 Q.1 F12.
/X4.3 Y0.
/G80
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X-1.8 Y0.
/Z.75
/G98 G83 X-1.8 Y0. Z-1.12 R.1 Q.1 F12.
/X4.3 Y0.
/G80
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N600 T6 M06 (13/32 DRILL)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X-1.8 Y2. S2600 M03
G43 H06 Z2.5 M08
G04 P1.
Z.75
G98 G83 X-1.8 Y2. Z-1.17 R.1 Q.2 F23.
X-1.8 Y-2.
X4.3 Y-2.
X4.3 Y2.
G80
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X-1.8 Y2.
Z.75
G98 G83 X-1.8 Y2. Z-1.17 R.1 Q.2 F23.
X-1.8 Y-2.
X4.3 Y-2.
X4.3 Y2.
G80
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X-1.8 Y2.
/Z.75
/G98 G83 X-1.8 Y2. Z-1.17 R.1 Q.2 F23.
/X-1.8 Y-2.
/X4.3 Y-2.
/X4.3 Y2.
/G80
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X-1.8 Y2.
/Z.75
/G98 G83 X-1.8 Y2. Z-1.17 R.1 Q.2 F23.
/X-1.8 Y-2.
/X4.3 Y-2.
/X4.3 Y2.
/G80
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N300 T3 M06 (1/4-20 SPIRAL FLUTE TAP)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X.9723 Y.9723 S1000 M03
G43 H03 Z2.5 M08
G04 P1.
Z.75
G98 G84 X.9723 Y.9723 Z-.7 R.2 F50.
X-.9723 Y.9723
X-.9723 Y-.9723
X.9723 Y-.9723
X4.3 Y-1.
G80
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X.9723 Y.9723
Z.75
G98 G84 X.9723 Y.9723 Z-.7 R.2 F50.
X-.9723 Y.9723
X-.9723 Y-.9723
X.9723 Y-.9723
X4.3 Y-1.
G80
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X.9723 Y.9723
/Z.75
/G98 G84 X.9723 Y.9723 Z-.7 R.2 F50.
/X-.9723 Y.9723
/X-.9723 Y-.9723
/X.9723 Y-.9723
/X4.3 Y1.
/G80
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X.9723 Y.9723
/Z.75
/G98 G84 X.9723 Y.9723 Z-.7 R.2 F50.
/X-.9723 Y.9723
/X-.9723 Y-.9723
/X.9723 Y-.9723
/X4.3 Y1.
/G80
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N500 T5 M06 (.2500 REAMER, SAME S F AS REV D)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X-1.8 Y0. S1200 M03
G43 H05 Z2.5 M08
G04 P1.
Z.75
G98 G85 X-1.8 Y0. Z-1.1 R.1 F12.
X4.3 Y0.
G80
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X-1.8 Y0.
Z.75
G98 G85 X-1.8 Y0. Z-1.1 R.1 F12.
X4.3 Y0.
G80
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X-1.8 Y0.
/Z.75
/G98 G85 X-1.8 Y0. Z-1.1 R.1 F12.
/X4.3 Y0.
/G80
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X-1.8 Y0.
/Z.75
/G98 G85 X-1.8 Y0. Z-1.1 R.1 F12.
/X4.3 Y0.
/G80
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N800 T8 M06 (3/4 3FL EM ROUGH, 6000 RPM IS THE LIMIT)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X0. Y0. S6000 M03
G43 H08 Z2.5 M08
G04 P1.
Z.75
M97 P8000 (BORE ROUGH)
M97 P8100 (POCKET ROUGH)
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X0. Y0.
Z.75
M97 P8000 (BORE ROUGH)
M97 P8100 (POCKET ROUGH)
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X0. Y0.
/Z.75
/M97 P8000 (BORE ROUGH)
/M97 P8100 (POCKET ROUGH)
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X0. Y0.
/Z.75
/M97 P8000 (BORE ROUGH)
/M97 P8100 (POCKET ROUGH)
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N700 T7 M06 (1/2 3FL EM ROUGH)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X2.725 Y0. S6000 M03
G43 H07 Z2.5 M08
G04 P1.
Z.75
M97 P7000 (POCKET WALLS)
M97 P7100 (SLOTS L)
M97 P7300 (C-BORES)
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X2.725 Y0.
Z.75
M97 P7000 (POCKET WALLS)
M97 P7100 (SLOTS L)
M97 P7300 (C-BORES)
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X2.725 Y0.
/Z.75
/M97 P7000 (POCKET WALLS)
/M97 P7200 (SLOTS R)
/M97 P7300 (C-BORES)
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X2.725 Y0.
/Z.75
/M97 P7000 (POCKET WALLS)
/M97 P7200 (SLOTS R)
/M97 P7300 (C-BORES)
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N900 T9 M06 (1/2 3FL EM FINISH, STAY AT 5200 RPM)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X2.725 Y0. S5200 M03
G43 H09 Z2.5 M08
G04 P1.
Z.75
M97 P9000 (POCKET WALL)
M97 P9100 (SLOTS L)
(BRG BORE FINISH 2.0472 +/-.0005, WEAR D21, CUTS SAME AS REV D)
G00 X0. Y0.
Z.1
G01 Z-.62 F40.
G01 X.4706 F40.
G01 G41 D21 X.7706 F15.
G03 I-.7706 J0.
G01 X.7736
G03 I-.7736 J0.
(SPRING PASS)
G03 I-.7736 J0.
G01 G40 X0. F40.
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X2.725 Y0.
Z.75
M97 P9000 (POCKET WALL)
M97 P9100 (SLOTS L)
(BRG BORE FINISH 2.0472 +/-.0005, WEAR D22, CUTS SAME AS REV D)
G00 X0. Y0.
Z.1
G01 Z-.62 F40.
G01 X.4706 F40.
G01 G41 D22 X.7706 F15.
G03 I-.7706 J0.
G01 X.7736
G03 I-.7736 J0.
(SPRING PASS)
G03 I-.7736 J0.
G01 G40 X0. F40.
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X2.725 Y0.
/Z.75
/M97 P9000 (POCKET WALL)
/M97 P9200 (SLOTS R)
(BRG BORE FINISH 2.0472 +/-.0005, WEAR D24, CUTS SAME AS REV D)
/G00 X0. Y0.
/Z.1
/G01 Z-.62 F40.
/G01 X.4706 F40.
/G01 G41 D24 X.7706 F15.
/G03 I-.7706 J0.
/G01 X.7736
/G03 I-.7736 J0.
(SPRING PASS)
/G03 I-.7736 J0.
/G01 G40 X0. F40.
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X2.725 Y0.
/Z.75
/M97 P9000 (POCKET WALL)
/M97 P9200 (SLOTS R)
(BRG BORE FINISH 2.0472 +/-.0005, WEAR D23, CUTS SAME AS REV D)
/G00 X0. Y0.
/Z.1
/G01 Z-.62 F40.
/G01 X.4706 F40.
/G01 G41 D23 X.7706 F15.
/G03 I-.7706 J0.
/G01 X.7736
/G03 I-.7736 J0.
(SPRING PASS)
/G03 I-.7736 J0.
/G01 G40 X0. F40.
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N1000 T10 M06 (1/2 90DEG CHAMFER MILL)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X0. Y0. S6000 M03
G43 H10 Z2.5 M08
G04 P1.
Z.75
M97 P4000 (BORE, POCKET)
M97 P4100 (SLOTS L)
M97 P4300 (C-BORES)
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X0. Y0.
Z.75
M97 P4000 (BORE, POCKET)
M97 P4100 (SLOTS L)
M97 P4300 (C-BORES)
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X0. Y0.
/Z.75
/M97 P4000 (BORE, POCKET)
/M97 P4200 (SLOTS R)
/M97 P4300 (C-BORES)
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X0. Y0.
/Z.75
/M97 P4000 (BORE, POCKET)
/M97 P4200 (SLOTS R)
/M97 P4300 (C-BORES)
/G00 Z2.5
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01

(2 SHCS PER STATION AT X-1.8 Y-2. AND X4.3 Y2., 30 FT-LB. THEN STRAPS OFF)
(ONE STATION AT A TIME. NOTHING LEFT ABOVE THE PARTS, ALL STATIONS)
M00 (ALL STATIONS - SHCS IN FIRST, THEN ALL STRAPS OFF)

(======== STRAPS OFF, SHCS IN ========)

N1800 T8 M06 (3/4 3FL EM ROUGH, 6000 RPM IS THE LIMIT)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X-3.1 Y0. S6000 M03
G43 H08 Z2.5 M08
G04 P1.
Z.75
M97 P8500 (OUTSIDE ROUGH)
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X-3.1 Y0.
Z.75
M97 P8500 (OUTSIDE ROUGH)
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X-3.1 Y0.
/Z.75
/M97 P8500 (OUTSIDE ROUGH)
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X-3.1 Y0.
/Z.75
/M97 P8500 (OUTSIDE ROUGH)
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N1900 T9 M06 (1/2 3FL EM FINISH, STAY AT 5200 RPM)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X-2.9 Y0. S5200 M03
G43 H09 Z2.5 M08
G04 P1.
Z.75
M97 P9500 (OUTSIDE FINISH)
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X-2.9 Y0.
Z.75
M97 P9500 (OUTSIDE FINISH)
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X-2.9 Y0.
/Z.75
/M97 P9500 (OUTSIDE FINISH)
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X-2.9 Y0.
/Z.75
/M97 P9500 (OUTSIDE FINISH)
/G00 Z2.5
M09
M05
G91 G28 Z0.
G90
M01

N2000 T10 M06 (1/2 90DEG CHAMFER MILL)
G00 G17 G20 G40 G49 G80 G90
(STA 1  G54  4418-L)
G00 G54 X-2.9 Y0. S6000 M03
G43 H10 Z2.5 M08
G04 P1.
Z.75
M97 P4500 (BREAK OUTSIDE EDGE)
G00 Z2.5
(STA 2  G55  4418-L)
G00 G55 X-2.9 Y0.
Z.75
M97 P4500 (BREAK OUTSIDE EDGE)
G00 Z2.5
(STA 4  G57  4418-R)
/G00 G57 X-2.9 Y0.
/Z.75
/M97 P4500 (BREAK OUTSIDE EDGE)
/G00 Z2.5
(STA 3  G56  4418-R)
/G00 G56 X-2.9 Y0.
/Z.75
/M97 P4500 (BREAK OUTSIDE EDGE)
/G00 Z2.5
M09
M05
G91 G28 Z0.
G28 X0. Y0.
G90
M01

M30

(======== CUTTING PATHS, CALLED BY M97 FROM ABOVE ========)
(CHANGE A FEED HERE AND IT CHANGES AT EVERY STATION)

… (the rest is in the original file)
```
