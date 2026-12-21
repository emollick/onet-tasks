# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VH-3\_cell\_simulation.html

[Open the file](output/VH-3_cell_simulation.html) · web page, 58 KB

```
VH-3 cell simulation 

  View 

    Raw casting    OP10 done    Finished 

 VH-3 valve housing cell VH3-LAY-001 Rev B, sequence VH3-SOO-001 Rev 2 

   Run clock  00:00   
  Finished  0   

  R-101 robot   
 
  Gripper A   
  Gripper B   

   C-101 infeed, castings   
  C-102 outfeed, parts   
  Q-101 SPC drawer   

   Steady average cycle   103.3 s per part  
  Steady rate, running   34.8 parts per hour  
  Robot waiting, steady   40%  
  Least gap, high part to spindle   100 mm  

      Robot at a station    Robot swinging    Robot waiting    Machine running    Ready, waiting for robot    Loading    Empty
```

## VH-3\_timing\_chart.pdf

[Open the file](output/VH-3_timing_chart.pdf) · PDF, 51 KB

```
VH-3 cell: 230 housings a shift against 225 needed, and OP10 sets the pace
Timing chart from the same run as the 3D simulation, starting empty. Layout VH3-LAY-001 Rev B, sequence VH3-SOO-001 Rev 2, times from VH3_cell_data.xlsx (Timing).
103.3 s
average cycle per part, steady
34.8
parts per hour while running
40%
of steady time the robot waits
5:43
first finished part (min:s)
21:32
part 10 placed in SPC drawer
From empty into steady running, first 10 finished parts
Robot in machine
Robot pick, blow-off, place
Robot swing
Robot waiting
Machine running
Ready, waits for robot
Loading
Empty
R-101 robot
M-101 OP10
running
running
running
running
running
running
running
M-102 OP10
running
running
running
running
running
running
M-103 OP20
running
running
running
running
running
running
running
running
running
running
running
0 min
2
4
6
8
10
12
14
16
18
20
22
Finished
1
2
3
4
5
6
7
8
9
10 to SPC
Steady from 10:17
enlarged below
One steady repeat, two parts in 206.6 s
Bars are marked in seconds; unmarked swings are 1.5 to 2.0. 206.6 s / 2 = 103.3 s per part. An SPC drop adds 1.9 s to one trip; the robot's wait absorbs it.
R-101 robot
M-101 OP10
M-102 OP10
M-103 OP20
M-101 exchange
16.6
2.8
M-103 exchange
16.6
10.0
blow-off
3.8
place
3.2
4.0
pick
2.4
M-102 exchange
16.6
waiting at M-103
32.7
M-103 exchange
16.6
10.0
blow-off
3.8
place
3.2
4.0
pick
waiting at M-101
49.9
16.6
running 190: close 2, machining 186, open 2
running 190: close 2, machining 186, open 2
16.6
running 190: close 2, machining 186, open 2
17.4
16.6
running 78: close 2, machining 74, open 2
16.6
running 78: close 2, machining 74, open 2
0 s
20
40
60
80
100
120
140
160
180
200
225 housings in 7.5 h at 88% uptime?
Yes: 230, which is 5 to spare.
7.5 h x 88% = 23,760 s of running. Divided by 103.3 s,
that is 230 parts, 2% over.
It takes 86.1% uptime to reach 225. At 88%, OP10 can
run no more than 4.6 s longer than its 186 s.
A shift that starts with the cell empty makes 227.
The 230 includes 23 parts sent to SPC. If they do not
come back, 207 reach the outfeed.
What paces the cell, and how long does the robot wait?
OP10. The robot waits 40% of the time.
Seconds per part
OP10, two machines: (190 + 16.6) / 2
103.3
OP20, one machine: 78 + 16.6
94.6
Robot work
62.2
The wait averages 41 s a part: 24% of all time at M-101,
15% at M-103, 1% at M-102.
Cutting OP10 time raises output until OP10 is 17.4 s
shorter. Then OP20 paces, at 251 a shift.
Infeed filled, operator walks off. How long until it runs dry?
About 20 minutes.
12 castings x 103.3 s = 20.7 min until the robot takes the
last one, if the fill is just after a pick. Just before a pick, it
is 19 min.
On its next trip, at about 22 min, the robot finds no casting
and stops at the infeed. The machines finish the parts
they hold and then stand.
Does the robot reach, and how close is the high part to the
spindle?
Yes, all of them. Least gap 100 mm.
Wrist center, mm
from J1
stretch
spare
M-101, 102, 103
1,490
85%
245
Blow-off
1,437
82%
295
Infeed, outfeed
1,143
65%
574
SPC drawer
1,090
62%
623
The 100 mm is while entering and leaving: part top Z
1680, spindle nose Z 1780. Section A-A shows the part
seated, where it is 200 mm.
Tighter still: the open low jaws pass 20 mm above a part
in the fixture (Z 1140 over Z 1120).
Average taken over parts 12 to 32, ten full repeats with two SPC drops. Stretch = J2-to-wrist distance as a share of the 1,640 mm maximum; spare is the rest. Gaps are nominal drawing dimensions.
```
