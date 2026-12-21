# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Evidence\_Table\_2025.xlsx

[Open the file](inputs/Evidence_Table_2025.xlsx) · Excel workbook, 9 KB

**Sheet: Studies**

| Source | Short reference | Kind | Motors or scope | Result as reported | Unit as reported | Conditions | Counted as independent program | Supports | Entered | Reader’s note |
|---|---|---|---|---|---|---|---|---|---|---|
| L-001 | Harnvik 2018 | Dynamometer, before and after | 24 | −0.10 controlled; −0.60 usual practice; −0.20 repeated; −0.24 all | efficiency points | 50–200 hp; IEEE 112B; tested 2015–16 | 1 | E2, E3, E8, E9 | 2021-09-14 | Best described process control. Our SP-11 follows their Group B. |
| L-002 | Adeyinka-Brandt 2020 | Loss segregation, before and after | 16 | 5.9 | % rise in total loss | 37–149 kW; rewound 2015–16 | 1 | E2, E3, E8, E9 | 2021-09-14 | Reports losses, so not comparable with L-001 as it stands. |
| L-003 | Mottershead 2009 | Dynamometer, before and after | 12 | −0.20 (SE 0.11) | efficiency points | 50–150 hp; core to 370 °C | 1 | E2, E3 | 2021-09-20 | Abstract and results page only. |
| L-005 | Sjöqvarn 2022 | Life-cycle assessment | 75 kW, 50 Hz, IE2 rewound against IE3 new | 2.03 rewind; 2.14 new | kg CO2e per MWh shaft work | 6,000 h; 10 y; 0.030 kg/kWh |   | E1, E4 | 2023-08-30 | Good inventory table. |
| L-006 | Kettleworth 2021 | Energy and carbon calculation | 100 hp (also 50, 200), standard against Premium | 234 | t CO2e per motor, net, 15 y | 8,000 h; 0.68 kg/kWh; 1.5 points lost in rewind |   | E5, E6, E10 | 2022-03-02 | Has nameplate speeds as well as efficiencies. |
|   |   |   |   |   |   | Independent test programs | 3 |   |   |   |

**Sheet: House basis**

| Item | Value | Unit |
|---|---|---|
| Rated shaft power | 74.6 | kW |
| Load | 0.75 | fraction |
| Hours | 4000 | h/yr |
| Period | 10 | yr |
| Electricity | 0.42 | kg CO2e/kWh |
| Efficiency, Standard | 0.924 |   |
| Efficiency, Energy Efficient | 0.945 |   |
| Efficiency, Premium | 0.954 |   |

**Sheet: Restated**

| Source | As reported | Restated to house basis, t CO2e per motor (positive = replacing is better) | Break-even, h/yr | Note |
|---|---|---|---|---|
| L-005 | 2.03 against 2.14 kg/MWh |   |   | To do |
| L-006 | 234 t |   |   | To do |

**Sheet: Statements**

| No. | Statement | Grade 2025 | Sources |
|---|---|---|---|
| E1 | Rewinding a motor uses about 90 % less energy and carbon than buying a new one. | Moderate | L-005 |
| E2 | A rewind done to our procedure does not measurably reduce motor efficiency. | High | L-001, L-002, L-003 |
| E3 | The finding in E2 rests on three independent test programs. | High | L-001, L-002, L-003 |
| E4 | Over its whole life a rewound motor has a lower carbon footprint than a premium-efficiency replacement. | Moderate | L-005 |
| E5 | Replacing a failed 100 hp motor with a Premium motor saves more than 200 metric tons of CO2e over its life. | Moderate | L-006 |
| E6 | A Premium replacement delivers the energy saving that the two nameplates predict. | Moderate | L-006; general engineering practice |
| E7 | Every motor we rewind is one new motor that does not have to be made. | Low | None held; reasoned from practice |
| E8 | Core-loss testing before and after burnout is the best single check that a rewind will hold its efficiency. Our limit is a 20 % rise. | Moderate | L-001, L-002 |
| E9 | A second or later rewind does no more harm than the first. | Moderate | L-001, L-002 |
| E10 | Federal efficiency standards apply to new motors and not to repaired ones. The new motor to compare against is NEMA Premium. | High | L-006; 10 CFR Part 431 |

## L-001\_Harnvik\_2018\_RoundRobin.pdf

[Open the file](inputs/L-001_Harnvik_2018_RoundRobin.pdf) · PDF, 159 KB

```
--- page 1 of 3 ---
Rotating Machinery Practice
Vol. 31, No. 2 (2018), pp. 114–116
114
Full-load efficiency of 24 induction motors before and after
rewinding: results of the Tri-Lab round robin
E. Harnvika, D. Osterbrookb, M. Taligaarda, R. Quenbyc
a Calder Dynamometer Laboratory; b Northgate Electrical Test Centre; c Wharfe Institute of Machines
Received 6 March 2017 · Revised 22 November 2017 · Accepted 9 January 2018
Abstract. Repair shops, motor makers and energy agencies disagree on whether rewinding lowers the efficiency of an
induction motor. Three laboratories tested 24 low-voltage motors of 50 to 200 hp at full load, had them stripped and
rewound by five commercial shops, and tested them again. Six motors repaired by the shops’ usual practice, with no
limit on burnout temperature, lost 0.60 points of efficiency on average. Fourteen repaired under a written procedure,
with the core held at or below 370 °C during burnout, lost 0.10 points. Four motors rewound more than once under the
same procedure lost 0.20 points. Change across all 24 was −0.24 points. The results indicate that rewinding need not
lower efficiency by a practically important amount when the process is controlled.
Keywords: induction motors; rewinding; efficiency testing; burnout; stator core
1. Introduction
Between half and two-thirds of the failed motors above
50 hp handled by industrial users are repaired rather than
scrapped. When the winding has failed, the repair
consists of cutting off one coil extension, heating the
stator in an oven until the insulation chars, pulling the old
coils, cleaning the slots, and inserting a new winding.
Each stage offers a chance to change the losses of the
machine. Excessive heat may damage the insulation
between laminations and raise core loss; a change of wire
size or of mean turn length alters stator copper loss;
rough handling of the slot or rotor surface can add stray
load loss; and replacement bearings or too much grease
increases friction.
Published estimates of the combined effect range from
nothing at all to more than two points of efficiency. Older
test series are difficult to interpret. Several relied on a
single machine per rating, others on motors tested at
different sites by different methods before and after, and
most give no description of how the winding was
removed. 
The 
trade 
has 
also 
changed.
Temperature-controlled ovens with a probe on the part
were rare before the late 1990s and are now common.
The round robin described here was set up to remove
those ambiguities. Every motor was tested before and
after by one method, the repair process was recorded, and
a subset of motors passed between all three laboratories
so that agreement between them could be quantified. The
programme ran from February 2015 to October 2016.
2. Method
2.1 Motors
Twenty-four three-phase, 460 V, 60 Hz squirrel-cage
motors were bought from users’ spare stock and from two
dealers in surplus equipment. Ratings ran from 50 to 200
hp, in two-, four- and six-pole speeds, with open
drip-proof and totally enclosed frames. All were in
running order when purchased; machines with a winding
fault, a rubbed rotor or a hot spot on the core were turned
away. The motors were built between 1979 and 2006.
Bearings were replaced in all 24 before the first test so
that friction would be comparable between the first test
and the second.
After the second test the motors were sealed and placed
in the Calder store, where they remain available to other
investigators on request.
2.2 Repair groups
Motors were assigned to three groups. Group A (six
motors) went to shops with the instruction to repair them
as they would for any customer; burnout temperature and
stripping method were not specified, and oven charts
where kept showed part temperatures of 400 to 480 °C.
Group B (fourteen motors) was repaired under a written
procedure: stator core temperature limited to 370 °C by a
probe on the part, slots cleaned without grinding,
conductor area and mean turn length at least equal to the
original, and core loss measured before and after burnout.
Group C (four motors) followed the Group B procedure,
but each motor was stripped and rewound two or three
times in succession before the second test.

--- page 2 of 3 ---
E. Harnvik et al.
Rotating Machinery Practice
115
2.3 Testing
Tests followed the segregated-loss dynamometer method
(IEEE 112, Method B), with the machine at thermal
equilibrium at rated load. Winding resistance was
corrected to a common ambient of 25 °C, and stray load
loss was obtained from the linear regression of residual
loss on torque squared. Each laboratory repeated the full
test on four motors that circulated among all three. From
these repeats, the expanded uncertainty (k = 2) of a single
before-and-after difference was ±0.2 points of efficiency.
All results are in points, the arithmetic difference
between two efficiencies expressed as percentages. A
motor that moves from 94.0 % to 93.5 % has lost 0.5
points. Two decimals are printed in Table 2 so that others
may trace the calculation; the second has no physical
significance for an individual machine.
3. Results
Table 1 gives the group averages and Table 2 the
individual motors. Group A lost between 0.35 and 0.76
points. The loss in this group came chiefly from the core:
in five of the six, no-load tests showed an increase in core
loss that accounted for most of the change.
Group B changed by −0.10 points on average, and
thirteen of the fourteen individual changes fell within the
test uncertainty. One 75 hp motor tested 0.08 points
better after repair, which should be read as no change.
The largest fall in the group, 0.36 points, was in a 60 hp
motor which had been fitted with a slightly longer coil
extension than the original.
Group C averaged −0.20 points. With four machines,
no conclusion about repeated rewinding can be drawn
beyond the observation that nothing dramatic occurred.
Table 1. Change in full-load efficiency by repair group.
Group
n
Mean
change,
points
Std.
dev.
Range
A usual practice
6
−0.60
0.19 −0.76 to −0.35
B controlled, one
rewind
14
−0.10
0.10 −0.36 to +0.08
C controlled, 2–3
rewinds
4
−0.20
0.11 −0.32 to −0.05
All
24
−0.24
0.25 −0.76 to +0.08
Table 2. Full-load efficiency of each motor before first
stripping and after final rewind. Gp: group; P: poles; Sh.:
shop.
Motor
Gp hp
P
Encl.
Sh.
Before
%
After
%
Diff.
TL-01
A
50
4
TEFC
Y
93.06
92.42
−0.64
TL-02
B
125
2
ODP
Y
94.68
94.62
−0.06
TL-03
C
125
4
TEFC
V
95.14
95.09
−0.05
TL-04
B
100
4
ODP
W
94.88
94.71
−0.17
TL-05
A
100
4
ODP
V
94.63
94.25
−0.38
TL-06
B
50
4
TEFC
Y
91.19
91.14
−0.05
TL-07
A
100
4
TEFC
V
92.56
91.80
−0.76
TL-08
A
150
4
TEFC
Z
92.77
92.06
−0.71
TL-09
B
200
4
TEFC
V
93.48
93.34
−0.14
TL-10
B
100
6
TEFC
Y
92.08
92.04
−0.04
TL-11
C
60
2
TEFC
Y
93.93
93.70
−0.23
TL-12
B
75
4
ODP
Z
92.45
92.53
+0.08
TL-13
C
200
4
TEFC
Y
94.79
94.59
−0.20
TL-14
B
100
4
TEFC
V
92.32
92.18
−0.14
TL-15
B
75
4
TEFC
Z
94.08
93.94
−0.14
TL-16
B
50
2
TEFC
X
92.78
92.65
−0.13
TL-17
B
150
4
TEFC
X
92.91
92.89
−0.02
TL-18
B
150
2
TEFC
Y
94.82
94.67
−0.15
TL-19
C
100
6
TEFC
X
94.38
94.06
−0.32
TL-20
B
200
4
TEFC
V
95.30
95.25
−0.05
TL-21
B
60
4
ODP
X
91.72
91.69
−0.03
TL-22
A
75
4
ODP
W
91.79
91.44
−0.35
TL-23
A
200
4
TEFC
V
95.09
94.33
−0.76
TL-24
B
60
4
TEFC
W
93.56
93.20
−0.36
Fig. 1. Change in each motor, with group means (bars).
Shading marks the uncertainty of a single comparison.
4. Discussion
The contrast between Groups A and B suggests that the
process, and above all the temperature reached by the
core, decides the outcome. The same shops carried out
both kinds of repair. Where the written procedure was
followed the average change was half of the uncertainty
of a single test.
Some limits should be borne in mind. The sample was
chosen to represent the range of motors that shops handle,
not their proportions, and is too small to separate the

--- page 3 of 3 ---
E. Harnvik et al.
Rotating Machinery Practice
116
effect of poles or enclosure. The motors are 50 to 200 hp;
smaller machines have proportionately larger losses in
the winding and were not studied. Windings were
removed from machines that had been running
satisfactorily. Finally, only full-load results are given
here. Tests at half and three-quarter load, which show the
same pattern, are in the programme report.
The 24 motors should not be taken as evidence on what
the repair trade does on an ordinary day. Group A
contains six machines, and the shops knew that they were
to be tested.
5. Conclusions
Under a controlled procedure with core temperature
limited to 370 °C, rewinding changed full-load efficiency
by −0.10 points on average, within the uncertainty of the
test for nearly every motor. Uncontrolled practice cost
0.60 points. Shops and their customers should specify the
process rather than debate rewinding in the abstract.
Acknowledgements
The work was supported by the Industrial Efficiency
Research Fund, award IERF-1407, and by contributions
in kind from five repair firms. The firms had no part in
the analysis. The authors thank the technicians of all three
laboratories.
References
1. R. Brackenholt, “Losses in motors returned from repair,” Plant
Electrical Review, vol. 14, pp. 22–27, 1990.
2. W. Ishigaki and T. Corrane, “Rewound motors: a ten-machine
test series,” Utility Demand Studies, vol. 3, pp. 81–90, 1995.
3. G. Mottershead, “Rewind performance of twelve utility-owned
motors,” Regional Power Research Note 09-16, 2009.
4. D. Osterbrook, “Interlaboratory agreement in dynamometer
testing,” Measurement in Machines, vol. 8, pp. 203–211,
2014.
5. IEEE Std 112, Test Procedure for Polyphase Induction Motors
and Generators.
6. R. Quenby and E. Harnvik, “Interlaminar insulation after oven
burnout,” Rotating Machinery Practice, vol. 27, pp. 60–68,
2014.
```

## L-002\_AdeyinkaBrandt\_2020\_LossSegregation.pdf

[Open the file](inputs/L-002_AdeyinkaBrandt_2020_LossSegregation.pdf) · PDF, 116 KB

```
--- page 1 of 2 ---
Transactions on Machine Losses
12 (2020) 45–46
45
Where do the extra watts go? Loss segregation in sixteen rewound cage
motors
S. Adeyinka-Brandt1, M. Taligaard2, J. Pellingham1
1 School of Electrical Engineering, Easterhope University; 2 Calder Dynamometer Laboratory
Manuscript received 14 May 2019; published January 2020
Abstract. We segregate the full-load losses of sixteen cage induction motors rated 37 to 149 kW before and after
rewinding. Total loss rose in every machine, by 1.1 % to 16.4 % of its original value and by 5.9 % on average.
Increased core loss supplies slightly more than half of the additional watts, and stray load loss about a fifth. The four
machines that were rewound repeatedly behaved no worse than those rewound once. The results confirm, on a loss
basis, that rewinding carries an energy penalty whose size is governed by the state of the stator core.
Keywords: loss segregation; core loss; stray load loss; repair; cage motors
1 Introduction
Efficiency is a poor lens for studying repair. A motor of
95 % efficiency that gains a tenth of its losses drops by
only half a point, a change that is easy to dismiss and
hard to measure. The losses themselves are what the
user pays for and what heats the winding. In this paper
we therefore work in watts, and express the effect of
rewinding as the percentage rise in total loss at rated
load.
Four components matter for the comparison: stator
and rotor conductor loss, core loss, friction and
windage, and stray load loss. Repair may act on each.
The purpose here is to show which of them is
responsible for the increase, since the remedy depends
on the cause. A shop whose repairs raise conductor loss
needs to look at its wire tables; one whose repairs raise
core loss needs to look at its oven.
2 Machines and measurements
Sixteen machines were studied. They were rewound in
2015 and 2016 and were drawn from the store at Calder,
where they had been kept dry and unused. The sixteen
were picked to span the observed range of loss change
rather than to be typical. Ten were repaired once by
commercial shops with the burnout temperature
limited, or twice or more under the same limit; the
other six had been burned out at whatever temperature
the shop normally used. Ratings are nominally 50 to 200
hp and are given here in kilowatts.
Losses before rewinding were computed from the
original dynamometer records. Losses after rewinding
come from the post-repair records, which we
re-analysed, together with a new no-load run on each
machine at seven voltages between 125 % and 20 % of
rated. Core loss and friction were separated by
extrapolating the low-voltage points to zero. Stray load
loss is the residual after smoothing, with the correlation
coefficient above 0.95 in every case.
Total loss is stated at rated output. For a machine
delivering shaft power P with total loss L, efficiency is
P/(P+L).
3 Results
Table 1 lists the sixteen machines. Total loss rose by 5.9
% on average (standard deviation 4.2 %). Summed over
all machines, core loss made up 56 % of the increase
and stray load loss 21 %. The remainder is split between
conductor loss and friction, with no consistent pattern.
The four largest increases, all of 10 % or more,
occurred 
in 
machines 
burned 
out 
without 
a
temperature limit. The relation between rise in core loss
and rise in total loss is nearly linear (Fig. 1).
Table 1 Full-load losses before and after rewinding, with the
source of the increase. P: poles. Asterisk: rewound two or three
times.
No.
kW
P
Loss
before,
W
Loss
after, W
Rise,
%
Core,
W
Stray,
W
Other,
W
M1
149.1
4
7,701
8,965
16.4
671
217
376
M2
55.9
4
5,002
5,236
4.7
143
51
40
M3*
74.6
6
4,440
4,709
6.1
145
42
82
M4
74.6
4
4,232
4,549
7.5
153
86
78
M5
44.7
4
3,080
3,264
6.0
97
47
40
M6
149.1
4
10,402
10,641
2.3
131
65
43
M7
74.6
4
4,024
4,165
3.5
96
37
8
M8
111.9
4
8,717
9,647
10.7
445
177
308
M9*
93.2
4
4,762
4,813
1.1
24
14
13
M10*
149.1
4
8,197
8,530
4.1
197
62
74
M11
37.3
4
2,781
3,058
10.0
191
47
39
M12
111.9
2
6,111
6,298
3.1
127
39
21
M13*
44.7
2
2,891
3,008
4.0
73
26
18
M14
55.9
4
3,519
3,608
2.5
42
17
30
M15
74.6
4
6,203
6,326
2.0
80
30
13
M16
74.6
4
5,994
6,661
11.1
414
160
93
Mean
5.9
189
70
80

--- page 2 of 2 ---
S. Adeyinka-Brandt et al.
Transactions on Machine Losses
46
Fig. 1 Increase in total loss against increase in core loss.
4 Repeated rewinding
Four machines had been stripped and rewound more
than once. Their losses rose by 3.8 % on average,
compared with 5.9 % in the whole set. We see no sign
that a second or third rewind is more harmful than the
first, so long as the core is kept below the temperature
at which its insulation breaks down.
5 Discussion
Users often ask for a single number. A rise of about 6 %
in losses is a fair summary of these sixteen machines,
but the spread is wide and the set was not drawn at
random. The more useful finding is that the increase
can be detected before the motor leaves the shop. A
core-loss test before burnout and another after it costs
less than an hour and would have flagged every
machine in our set whose losses rose by 10 % or more.
In energy terms the increase is modest for motors
that run part of the year and material for those that run
continuously. A 75 kW motor with 4 kW of loss that
gains 6 % wastes a further 240 W, or some 2 MWh in
8,400 hours.
We do not address the choice between repair and
replacement. That depends on the efficiency of the new
motor, hours of use, energy price and the burden of
making the replacement, none of which were studied.
6 Conclusion
Rewinding raised the total losses of all sixteen
machines. Core loss is the main cause and is
controllable. We recommend that repair specifications
set a limit on the permitted rise in core loss as well as on
the burnout temperature.
Funding
Supported by the Industrial Efficiency Research Fund
(IERF-1407) and by Easterhope University. The authors
declare no competing interest.
References
1. R. Brackenholt, Plant Electrical Review 14 (1990) 22–27.
2. E. Harnvik, D. Osterbrook, M. Taligaard, R. Quenby, Rotating
Machinery Practice 31(2) (2018) 114–116.
3. S. Adeyinka-Brandt, “Smoothing residual loss in small
samples,” Transactions on Machine Losses 9 (2017) 12–13.
4. J. Pellingham, “Friction separation at reduced voltage,”
Measurement in Machines 11 (2017) 140–147.
5. R. Quenby, E. Harnvik, Rotating Machinery Practice 27
(2014) 60–68.
6. IEEE Std 112, Test Procedure for Polyphase Induction Motors
and Generators.
```

## L-005\_Sjoqvarn\_2022\_NordicLCA.pdf

[Open the file](inputs/L-005_Sjoqvarn_2022_NordicLCA.pdf) · PDF, 140 KB

```
--- page 1 of 2 ---
Nordic Journal of Life Cycle Studies
2022, 14(3): 201–202
201
Rewind or replace? Life-cycle climate impact of a 75 kW
induction motor in Nordic industry
I. Sjöqvarn1, T. Haldbakk2
1 Division of Environmental Systems, Västerholm Technical University; 2 Haldbakk & Moe Livsløp AS
Received 8 October 2021 / Accepted 21 April 2022 / Responsible editor: handled by the journal office
Abstract. Purpose. To compare the climate impact of rewinding a failed 75 kW motor with that of replacing it
with a new IE3 motor. Methods. Attributional life-cycle assessment following ISO 14040/14044. The functional
unit is 1 MWh of shaft work delivered over ten years at 6,000 hours per year and 75 % load. Motor losses, not
shaft work, are charged to the motor. Results. The rewound motor causes 2.03 kg CO2e per MWh of shaft work
and the new motor 2.14 kg. The rewind is better by about 5 %. Conclusions. Over the life cycle, rewinding has a
lower carbon footprint than replacement with a premium-efficiency motor. Policies that subsidise early
replacement should be reconsidered.
Keywords: life cycle assessment; electric motor; repair; IE3; recycling; carbon footprint
1 Introduction
Rewinding extends the life of an object that is mostly
steel and iron, replacing only its copper, insulation
and bearings. Set against the manufacture of a new
motor the saving is obvious. Set against ten years of
electricity it is less so, since even a modest difference
in efficiency is multiplied by tens of thousands of
operating hours. Several screening studies have
concluded from this that failed motors ought always
to be replaced with the best available model.
Those studies come from regions where electricity
is made largely from fossil fuel. In the Nordic
countries it is not. The question deserves a separate
answer here, and the manufacturing stage deserves
more attention than screening studies usually give it.
We collected new data from one motor factory and
two repair shops for the purpose.
2 Goal and scope
The study is meant for industrial users and for
agencies that design support schemes. Two options
are compared for a 75 kW, four-pole, totally enclosed
50 Hz motor of class IE2 whose winding has failed. In
option R the motor is rewound. In option N it is
scrapped and replaced with a new IE3 motor. Both
options then deliver the same shaft work for ten
years.
Nominal efficiency is 94.0 % for the IE2 motor and
95.0 % for the IE3 motor. The rewound motor is
assumed to lose 0.2 points, giving 93.8 %. Efficiency at
75 % load is taken as equal to full-load efficiency,
which is a fair approximation for motors of this size.
Shaft power is 56.25 kW, and delivered work over the
period is 3,375 MWh.
Shaft work is common to both options and has been
left out. The use stage thus contains the losses of the
motor only. Global warming potential is calculated
with 100-year factors.
3 Inventory
3.1 New motor
The new motor weighs 560 kg. The bill of materials
was supplied by the factory and is summarised in
Table 1. Metals were modelled with the recycled
content declared by the suppliers: 38 % for electrical
steel, 85 % for cast iron, 45 % for copper and 60 % for
aluminium. 
Factory 
energy 
includes 
casting,
stamping, annealing, winding and testing.
At end of life 95 % of the metal is recovered.
Recovered metal is credited with the primary
production that it displaces, in keeping with the
avoided-burden approach to recycling.
3.2 Rewind
The repair uses 61 kg of new copper wire, with the
same recycled content as above, 9 kg of varnish and
insulation, and energy for burnout, cleaning and
baking. The old winding is sent for recycling and
credited in the same way. Bearings are replaced in
both cases and were left out.

--- page 2 of 2 ---
I. Sjöqvarn and T. Haldbakk
Nordic Journal of Life Cycle Studies
202
Table 1 Climate impact outside the use stage, kg CO2e
per motor
Item
New IE3
motor
Rewind
Electrical steel
1,020
–
Cast iron frame and shields
640
–
Copper wire
310
215
Aluminium rotor cage
180
–
Shaft and other steel
130
–
Insulation, varnish, sundries
50
35
Factory or shop energy
610
75
Transport
110
15
Subtotal
3,050
340
Credit, metal recycled at end
of life
−1,150
−190
Net
1,900
150
3.3 Electricity
Use-stage electricity is the Nordic consumption mix
delivered at medium voltage, 0.030 kg CO2e per kWh,
held constant for ten years. The same value was used
for the repair shops. The factory is in central Europe
and its own supply mix was applied.
4 Results
Table 2 gives results per functional unit. The use stage
dominates both options even with low-carbon
electricity, at 74 % of the total for the new motor and
98 % for the rewound motor. Losses of the rewound
motor cause 0.40 kg more per MWh. The new motor’s
manufacture, net of recycling, causes 0.52 kg more.
The balance favours rewinding by 0.12 kg per MWh,
or about 390 kg over ten years.
Table 2 Climate impact, kg CO2e per MWh of shaft work
Stage
N: new IE3
R: rewind
Production or repair, net of
credit
0.563
0.044
Use, motor losses
1.579
1.983
Total
2.142
2.027
Fig. 1 Contribution of life-cycle stages.
5 Interpretation
The result depends on four quantities: the efficiency
gap, the operating time, the manufacturing impact
and the carbon intensity of electricity. If the rewind is
assumed to lose 0.6 points instead of 0.2, the new
motor becomes the better choice. If it loses nothing,
the advantage of rewinding grows to nearly 9 %.
Shorter operating time favours rewinding.
The assumption of 0.2 points is based on the round
robin of Harnvik et al. (2018), in which motors
repaired under control lost 0.10 points and all motors
together lost 0.24.
We did not assess categories other than climate
change in detail. A screening showed that mineral
resource use is dominated by copper and is lower for
the rewind by more than half. The manufacture of a
motor with lower losses generally requires more
copper and more electrical steel.
These findings apply to the Nordic electricity
supply. Readers elsewhere should put in their own
mix.
6 Conclusions
For a 75 kW motor in Nordic industry running 6,000
hours a year, rewinding has a slightly lower life-cycle
climate impact than replacement with an IE3 motor.
Manufacture, often left out because it is small, decides
the outcome.
Acknowledgements
Funded by the authors’ institutions. The factory
reviewed the bill of materials for accuracy and had no
other influence.
References
1. Harnvik E, Osterbrook D, Taligaard M, Quenby R (2018)
Full-load efficiency of 24 induction motors before and
after rewinding. Rotating Mach Pract 31(2):114–116
2. Haldbakk T (2019) Scrap motors as a source of copper.
Nordic J Life Cycle Stud 11(1):33–41
3. IEC 60034-30-1 Rotating electrical machines. Efficiency
classes of line operated AC motors
4. ISO 14040 and ISO 14044 Environmental management. Life
cycle assessment
5. Kettleworth B, Dunmarrow A (2021) Replace on failure.
Energy Efficient Drives Q 9(4):12–13
6. Sjöqvarn I (2020) Repair in product category rules. Nordic
J Life Cycle Stud 12(2):90–97
```

## L-006\_Kettleworth\_2021\_ReplaceOnFailure.pdf

[Open the file](inputs/L-006_Kettleworth_2021_ReplaceOnFailure.pdf) · PDF, 109 KB

```
--- page 1 of 2 ---
Energy Efficient Drives Quarterly
Fourth Quarter 2021, Vol. 9 No. 4, pp. 12–13
12
Replace on failure: the carbon case for premium motors in U.S. industry
B. Kettleworth and A. Dunmarrow
Kettleworth Dunmarrow Associates, energy consultants
Published October 2021. Reviewed by the editorial panel.
Abstract. When an industrial motor fails its owner has a choice: rewind it, or replace it with a new motor that
meets the NEMA Premium standard. We calculate the greenhouse gas consequences of that choice for
general-purpose motors of 50, 100 and 200 hp in continuous-process industry. Replacing a failed 100 hp motor
saves 234 metric tons of CO2e over the life of the new motor. The carbon emitted in making the new motor is
recovered in under three months. We conclude that no general-purpose motor in continuous service should be
rewound.
Keywords: premium efficiency; motor replacement; greenhouse gases; U.S. industry; payback
The question
Electric motors use about two-thirds of the electricity
consumed by U.S. manufacturing. Federal standards
have raised the efficiency of new motors in steps, first
with the Energy Policy Act standards that took effect
in 1997 and then with the move to Premium levels for
most general-purpose motors in 2010. Standards
apply only at the point of sale. A motor that is
rewound every time it fails can remain in service for
decades at the efficiency with which it left the factory,
less whatever is lost each time it is repaired.
Plant staff often choose the rewind out of habit. It is
quicker, the motor is known to fit, and the purchase
order is smaller. The energy consequence is left for
somebody else to notice. This article puts a number
on it, in tons of carbon dioxide equivalent, so that the
decision can be weighed alongside price and
downtime.
Method
We compare two motors doing the same job. The first
is a failed motor that has been rewound and returned
to service. The second is a new motor with NEMA
Premium nominal efficiency. Shaft load was taken as
unchanged. Annual savings are the difference in input
power multiplied by hours of use. Emissions are the
kilowatt-hours saved multiplied by a grid factor.
Table 1 lists nominal efficiencies and rated full-load
speeds for four-pole enclosed motors in three
vintages: standard-efficiency motors sold before
1997, energy-efficient motors that meet the 1997
standard, and Premium motors. Values are averages
from published catalogs. Table 2 lists the parameters
of the base case.
Table 1. Nominal full-load efficiency and rated speed,
four-pole TEFC motors at 60 Hz.
hp
Standard, % /
rpm
Energy efficient, %
/ rpm
Premium, % /
rpm
50
91.3 / 1,770
93.0 / 1,775
94.5 / 1,780
100
92.4 / 1,775
94.5 / 1,780
95.4 / 1,785
200
93.5 / 1,780
95.0 / 1,785
96.2 / 1,788
Table 2. Base case.
Parameter
Value
Source or reasoning
Failed motor
Standard
efficiency
Longest-serving motors
have most to gain
Loss of efficiency in
rewind
1.5 points
Brackenholt 1990;
Ishigaki 1995
Hours of use
8,000 a year
Continuous process
plants
Load
75 % of rated
Typical sizing
Service life after
decision
15 years
Manufacturer guidance
Grid emission
factor
0.68 kg
CO2e/kWh
Coal-weighted
industrial regions
Making a new 100
hp motor
2.9 t CO2e
Cradle to factory gate,
maker’s data, no
recycling credit
Rewind materials
and energy
Not counted
Assumed negligible

--- page 2 of 2 ---
B. Kettleworth and A. Dunmarrow
Energy Efficient Drives Quarterly
13
Results
A standard-efficiency 100 hp motor had a nominal
efficiency of 92.4 percent. Less 1.5 points, the
rewound motor runs at 90.9 percent. Its Premium
replacement runs at 95.4 percent. At 75 percent load,
the new motor draws 2.9 kW less. Over 8,000 hours it
saves 23,200 kWh and 15.8 t CO2e each year. Over 15
years the saving is 237 t. Subtracting 2.9 t for
manufacture leaves 234 t. Table 3 gives the same
calculation for all three sizes.
Table 3. Savings from replacing a rewound
standard-efficiency motor.
hp
kW
saved kWh a year
t CO2e a
year
t CO2e in 15
years, net
50
1.55
12,390
8.4
125
100
2.90
23,220
15.8
234
200
5.31
42,470
28.9
428
Figure 1. Net saving against hours of use. Other parameters
as in the base case.
Carbon payback on the 100 hp motor is 2.2 months.
Even at 2,000 hours a year it is under a year. Doubling
the carbon cost of making the motor would barely
move the result.
What it means for plant managers
The numbers are large enough that the policy can be
simple. Stock Premium replacements for critical sizes
ahead of failure. When a motor fails, send it for
recycling. Utilities in several states offer rebates that
cover part of the price difference, and dealers can
often deliver common ratings within a day.
Some readers will object that good shops can
rewind without loss. We have seen claims to this
effect. Without a test certificate for the individual
motor, a plant has no means of checking, and the two
published field series give us no reason to assume
better than 1.5 points. Others will point to special
motors with odd frames or long lead times. We agree
that these may have to be rewound, and our
conclusion is limited to general-purpose machines.
The cost case is at least as strong as the carbon
case. At seven cents per kilowatt-hour, the 100 hp
motor saves about $1,600 a year.
Conclusion
For industrial users in continuous service, replacing a
failed motor with a Premium motor saves 234 t CO2e
over its life at 100 hp, with proportionate savings at
other sizes. Rewinding should be kept for motors that
cannot be bought.
Disclosure
This study was commissioned by the Premium Drives
Alliance, whose members make and sell electric
motors. The authors are responsible for the content.
References
1. Brackenholt, R. 1990. Losses in motors returned from
repair. Plant Electrical Review 14:22–27.
2. Dunmarrow, A. 2018. Motor management plans that
work. Energy Efficient Drives Quarterly 6(1):30–35.
3. Ishigaki, W., and T. Corrane. 1995. Rewound motors: a
ten-machine test series. Utility Demand Studies 3:81–90.
4. NEMA MG 1, Motors and Generators, Part 12.
```

## L-011\_Wexcombe\_2025\_FieldFailures.pdf

[Open the file](inputs/L-011_Wexcombe_2025_FieldFailures.pdf) · PDF, 134 KB

```
--- page 1 of 4 ---
Journal of Maintenance and Asset Research
Vol. 19, Issue 4, November 2025, pp. 301–304
301
Efficiency of rewound motors returned from the field: tests on 31
machines that failed in service
O. Wexcombe, L. Drayhurst, H. Imanaka
Centre for Plant Reliability, Marrowfield Polytechnic. Correspondence: O. Wexcombe
Submitted February 2025. Accepted September 2025. Published online 11 November 2025.
Abstract. Existing tests of rewinding use healthy motors stripped for the purpose. We tested 31 motors of 50 to 200 hp that
had failed in service and were rewound in three commercial shops using temperature-controlled burnout. After repair,
full-load efficiency averaged 0.96 points below the nameplate nominal value (range 0.1 to 2.3). The shortfall was correlated
with the change in core loss across burnout (r = −0.82). These results are considerably less favourable than those of earlier
laboratory programmes, and we suggest that energy calculations deduct one full point from nameplate efficiency for any
rewound motor.
Keywords: electric motor repair; field failures; nameplate efficiency; core loss; energy auditing
Introduction
The most widely cited tests of rewound motors (Harnvik et al., 2018) began with machines in working order. Their windings
were taken out on purpose and put back with care. A motor that arrives at a shop in ordinary circumstances has failed,
sometimes violently. A phase-to-ground fault in a slot can fuse laminations together. A bearing failure can let the rotor rub
the bore. A long overload cooks the core along with the winding. Whether repair returns such a machine to its former
efficiency has not been tested directly.
This paper reports tests on failed motors as they came through the door. The difficulty is plain: the efficiency of a failed
motor before it failed is unknown. No owner measures it, and it cannot be measured afterwards. We have taken the nominal
efficiency on the nameplate as the reference. That is what auditors, utilities and owners use in practice, and so is the figure
against which a shortfall has consequences.
Materials and methods
Between June 2022 and August 2024 three shops set aside every motor of 50 to 200 hp, four-pole, 460 V, that arrived with a
failed stator winding and that the owner agreed to release for a day of testing. Of 44 offered, 31 were tested. Eight were
declined by the shop as uneconomic to repair and five owners could not spare the time. Owners were in food processing,
quarrying, water supply and general manufacturing.
All three shops used ovens with a probe on the core and a setting of 360 °C. Core loss at rated flux density was measured
with a commercial core tester on arrival, after the winding had been cut but before burnout, and again after burnout and
cleaning. Readings are in watts per pound. No motor was rejected on the basis of the core test; the shops were asked to
proceed and finish each repair so that the result could be measured.
Full-load efficiency was measured on one dynamometer by the segregated-loss method of IEEE 112 Method B, with two
complete heat runs per motor. The expanded uncertainty of a single efficiency value is estimated at ±0.25 points.
As a check on the rig, twelve further motors that had come to the same shops for bearings only were tested over the same
months. Their windings and cores were left untouched. Ages were 8 to 23 years, similar to those of the failed motors. Results
for these machines are listed in Table A2.
Results
Every rewound motor tested below its nameplate nominal value (Table 1; individual results in Table A1). The mean shortfall
was 0.96 points with a standard error of 0.11. The differences between nameplate classes were small and not significant.

--- page 2 of 4 ---
O. Wexcombe et al.
Journal of Maintenance and Asset Research
302
Table 1. Measured full-load efficiency after rewinding compared with nameplate nominal.
Efficiency class on nameplate
Motors
Mean nameplate
nominal, %
Mean measured, %
Mean difference, points
Standard (pre-1997)
8
92.56
91.59
−0.98
Energy efficient
18
94.04
93.09
−0.94
Premium
5
95.72
94.72
−1.00
All
31
93.93
92.97
−0.96
Figure 1. Shortfall from nameplate against the change in core loss across burnout, 31 motors (r = −0.82).
Figure 1 plots the shortfall against the change in core loss. A linear fit has been avoided as the points are not evenly spread.
Failure mode appears to matter as well: ground faults in the slot were over-represented among the motors with the largest
shortfalls. The sample does not allow failure mode and core condition to be separated, since one tends to accompany the
other.
The check motors ran without incident. Repeatability over the twelve was good and the rig showed no drift between the
first and the last month of testing.
Discussion
Our mean of −0.96 points is nearly ten times the −0.10 points reported for controlled repairs by Harnvik et al. and four times
their overall figure of −0.24. We attribute the difference to the condition of the motors. Healthy motors stripped on purpose
are a best case. The machines that make up the real business of a repair shop have been through a failure.
It may be objected that a nominal efficiency is a population average for a design and that individual new motors are
allowed to test below it. This is true. It does not alter the practical point, since the auditor has nothing else to work from.
The consequences for energy accounting are considerable. A 100 hp motor taken to be 94.5 % efficient and in fact running
at 93.5 % wastes about 0.6 kW more than expected at three-quarter load. We recommend that auditors deduct one point from
nameplate efficiency for rewound motors of unknown history. Where core-loss readings before and after burnout are
available, they offer a better guide than any flat deduction, and we encourage shops to supply them with the motor.
Limitations
The study covers four-pole motors between 50 and 200 hp repaired in three shops that agreed to take part. Shops with less
control over burnout would presumably do worse. The eight motors that the shops declined to repair were probably in worse
condition than those tested.
Conclusion
Motors that failed in service and were rewound under controlled burnout ran at about one point below nameplate efficiency.
The belief that a good rewind has no effect on efficiency is not borne out for motors as they really arrive.

--- page 3 of 4 ---
O. Wexcombe et al.
Journal of Maintenance and Asset Research
303
Declarations
Funded by Marrowfield Polytechnic. Two of the shops were paid a fee for handling. The authors have no interest in motor
manufacture or repair.
References
1. Brackenholt R. Losses in motors returned from repair. Plant Electrical Review. 1990;14:22–27.
2. Drayhurst L. Core testers compared. J Maint Asset Res. 2021;15(2):88–97.
3. Harnvik E, Osterbrook D, Taligaard M, Quenby R. Full-load efficiency of 24 induction motors before and after rewinding. Rotating
Machinery Practice. 2018;31(2):114–116.
4. Ishigaki W, Corrane T. Rewound motors: a ten-machine test series. Utility Demand Studies. 1995;3:81–90.
5. NEMA MG 1, Motors and Generators. Part 12.
6. Wexcombe O, Imanaka H. What owners know about their motors. J Maint Asset Res. 2023;17(1):10–21.

--- page 4 of 4 ---
O. Wexcombe et al.
Journal of Maintenance and Asset Research
304
Appendix. Individual results
Table A1. Motors that failed in service and were rewound. Core loss in W/lb.
Motor
hp Class
Failure as recorded by shop
Core loss
before burnout
Core loss after
burnout
Nameplate % Measured %
Difference
F01
60 Standard
ground fault in slot
2.93
4.19
91.6
90.1
−1.5
F02
100 Energy eff.
contamination
3.71
4.20
94.5
94.4
−0.1
F03
200 Standard
single phase
3.01
3.13
93.5
92.9
−0.6
F04
75 Standard
overload
4.14
4.33
92.0
91.4
−0.6
F05
60 Energy eff.
phase-to-phase
4.47
4.62
93.6
92.7
−0.9
F06
200 Energy eff.
turn-to-turn
2.91
3.06
95.0
94.0
−1.0
F07
200 Energy eff.
ground fault in slot
4.31
6.28
95.0
92.9
−2.1
F08
100 Energy eff.
turn-to-turn
3.97
4.23
94.5
94.0
−0.5
F09
75 Energy eff.
ground fault in slot
4.31
5.75
94.1
92.1
−2.0
F10
150 Premium
overload
2.44
2.55
95.8
95.2
−0.6
F11
50 Energy eff.
ground fault in slot
4.22
6.74
93.0
90.9
−2.1
F12
200 Energy eff.
contamination
4.54
4.72
95.0
93.8
−1.2
F13
50 Energy eff.
contamination
4.84
4.85
93.0
92.8
−0.2
F14
150 Premium
turn-to-turn
2.59
2.85
95.8
95.1
−0.7
F15
150 Standard
phase-to-phase
2.68
2.83
93.1
92.3
−0.8
F16
100 Premium
ground fault in slot
2.37
3.18
95.4
93.1
−2.3
F17
100 Energy eff.
overload
3.64
3.56
94.5
93.6
−0.9
F18
50 Energy eff.
phase-to-phase
2.82
3.10
93.0
92.2
−0.8
F19
100 Premium
overload
2.91
3.03
95.4
94.7
−0.7
F20
50 Energy eff.
ground fault in slot
3.98
6.56
93.0
91.4
−1.6
F21
100 Standard
overload, prolonged
3.60
5.05
92.4
91.0
−1.4
F22
200 Energy eff.
contamination
2.91
3.32
95.0
94.0
−1.0
F23
125 Energy eff.
contamination
3.77
4.35
94.5
93.9
−0.6
F24
150 Standard
rotor pull-over
2.67
4.08
93.1
91.3
−1.8
F25
50 Energy eff.
turn-to-turn
4.12
4.40
93.0
92.4
−0.6
F26
100 Standard
contamination
2.74
2.77
92.4
91.8
−0.6
F27
125 Energy eff.
phase-to-phase
3.35
3.41
94.5
93.9
−0.6
F28
125 Energy eff.
phase-to-phase
2.68
2.62
94.5
93.8
−0.7
F29
100 Standard
turn-to-turn
5.04
5.35
92.4
91.9
−0.5
F30
200 Premium
contamination
2.94
3.29
96.2
95.5
−0.7
F31
50 Energy eff.
turn-to-turn
5.13
5.02
93.0
92.9
−0.1
Table A2. Rig-check motors, bearings replaced only, windings and core not disturbed.
Motor
hp Class
Age, years
Nameplate %
Measured %
Difference
K01
60 Premium
22
95.0
94.5
−0.5
K02
150 Premium
10
95.8
95.2
−0.6
K03
150 Premium
19
95.8
95.4
−0.4
K04
50 Standard
23
91.3
90.6
−0.7
K05
60 Energy eff.
21
93.6
92.8
−0.8
K06
125 Energy eff.
18
94.5
93.8
−0.7
K07
100 Premium
18
95.4
95.3
−0.1
K08
50 Energy eff.
8
93.0
92.5
−0.5
K09
50 Standard
12
91.3
90.5
−0.8
K10
150 Energy eff.
16
95.0
94.5
−0.5
K11
75 Energy eff.
12
94.1
93.2
−0.9
K12
150 Energy eff.
19
95.0
94.9
−0.1
```

## L-012\_MarchbanksOyelaran\_2025\_RealisedSavings.pdf

[Open the file](inputs/L-012_MarchbanksOyelaran_2025_RealisedSavings.pdf) · PDF, 185 KB

```
--- page 1 of 3 ---
Energy and Behaviour in Organisations
6 (2025) 77–79
77
Rebound in the basement: why premium-efficiency motors save less than
promised
F. Marchbanks-Oyelarana, G. Tilswortha, P. Renshaweb
a Department of Geography and Energy, Colme Valley University; b Tilsworth Metering Ltd.
Received 2 April 2025; revised 19 September 2025; accepted 4 November 2025; online 9 December 2025
Abstract. Premium-efficiency motors are promoted with savings worked out from nameplates. We metered 36 motor
replacements at a water authority, a university campus and a wood products mill. Together the new motors delivered 63
% of predicted savings. The two public bodies realised 50 % and the private mill 78 %. Equipment, motors and
installers were comparable. We interpret the gap as organisational rebound: in public bodies, where energy bills are
paid centrally, staff respond to efficient equipment by allowing it to do more. We recommend that savings forecasts for
public-sector motor programmes be halved, and that programmes include behavioural measures.
Keywords: rebound effect; electric motors; energy savings; metering; public sector; organisational behaviour
1. Introduction
The rebound effect is the part of an expected energy
saving that is lost because people change what they do
once a service becomes cheaper or more efficient. It has
been studied widely in household heating and private
transport. Far less is known about organisations, and
about equipment that nobody sees. Motors offer a useful
test. They are numerous, long-lived, and normally
installed by one group of staff, operated by a second and
paid for by a third.
Engineering forecasts for motor programmes start from
the difference between the nominal efficiency of the old
motor and that of the new. They rarely check the
outcome. Where utilities have metered whole buildings,
savings from motor replacements have been difficult to
find. We set out to measure them motor by motor and to
ask whether the kind of organisation makes a difference.
2. Sites and methods
2.1 Sites
Three organisations agreed to take part. The water
authority supplies a town of 140,000 people from two
treatment works. The university campus has central
plant serving 42 buildings. The wood products mill is a
privately owned sawmill with its own kilns and boiler.
Each had a programme under way to replace older motors
of 50 to 150 hp with Premium motors, and twelve
replacements were metered at each. All are four-pole
machines on a 60 Hz supply. No motor in the study had
been rewound.
In every case the old motor was working when it was
taken out. The new motor was the same size and was
fitted by the same contractor with the existing pulleys,
couplings and impellers. Three of the pumps and fans
have variable-speed drives holding a set point; these are
marked in Table A1.
2.2 Metering
Input power was logged for two weeks before the change
and two weeks after, beginning once the new motor had
run in. We used the same meter at each position, and kept
only intervals when valve or damper settings, upstream
and downstream levels, and product were within 2 % of
the reference condition. Meter repeatability for paired
readings is about 0.1 %. Shaft speed was read by optical
tachometer on each visit as part of commissioning and is
reported for completeness.
Predicted savings were computed as the measured old
input power, times one minus the ratio of old to new
nominal efficiency, times annual hours. Realised savings
were the measured fall in input power times the same
annual hours. Any change in hours of use would be
additional to the effects reported here.
2.3 Interviews
We held eleven interviews with maintenance and
operating staff, transcribed them and coded them for
mentions of energy, comfort, output and cost. Seven were
in the two public bodies and four at the mill.
3. Results
Table 1 sets realised savings beside predictions. Together
the 36 replacements saved 82,099 kWh a year against
131,295 predicted. The public bodies obtained 50 % and
the mill 78 %. In three cases the new motor used slightly
more power than the old one.
Table 1. Predicted and realised savings by organisation.
Organisation
No.
Predicted,
kWh/yr
Realised,
kWh/yr
Realised,
%
Water authority
12
29,974
13,533
45
University campus
12
41,965
22,534
54
Public bodies
24
71,939
36,067
50
Wood products
mill
12
59,356
46,032
78
All
36
131,295
82,099
63

--- page 2 of 3 ---
F. Marchbanks-Oyelaran et al.
Energy and Behaviour in Organisations
78
Fig. 1. Realised against predicted savings. The dashed line marks
full realisation.
Differences in size, hours of use and age of the old
motor do not account for the gap between organisations.
The spread within each organisation is wide. At the mill,
for instance, nine motors returned more than 75 % of the
predicted figure while the other three did much worse.
Where flow meters were fitted, at nine positions in the
two public bodies, delivered flow after the change was
higher by 0.2 to 0.4 %, at unchanged valve and damper
settings. We take this as a sign that more is being asked
of the new equipment. The increments are small, but they
run in one direction.
Interviews offered some support. A campus engineer
said: “Once the good motor is in, you stop worrying
about that air handler.” A pump operator told us that
nobody on shift had been informed that the motor had
been changed, or why. At the mill, by contrast, the
maintenance manager kept a list of motor power readings
on his office wall.
4. Discussion
We believe these are the first motor-level measurements
of organisational rebound. The pattern is the one that
theory would lead us to expect. Where those who operate
equipment have no contact with its energy cost, savings
leak away. Where a private owner watches the bill, they
are mostly retained.
Other 
explanations 
were 
considered. 
Nominal
efficiencies are averages, and individual motors depart
from them, but such departures should affect all three
sites alike. The old motors might have been better than
their nameplates suggest; we see no reason why this
should be more common in public bodies. Faulty
installation is unlikely since one contractor did the work
at each site under the same specification.
For policy, the implication is that engineering forecasts
for public buildings and utilities overstate savings about
twofold. Programmes should apply a discount, or should
pair the hardware with training, feedback and a share of
the savings for the department concerned.
4.1 Limitations
Three organisations are a small sample, and the public
and private bodies differ in what they do as well as in
who owns them. The measurement period of two weeks
cannot show slow drift. No control motors were metered.
5. Conclusion
Thirty-six premium motors delivered 63 % of the savings
that their nameplates promised. We attribute the gap,
most of it in public bodies, to rebound. Motor
programmes that ignore behaviour will disappoint.
Acknowledgements
We thank staff at the three sites. Metering was funded by
Colme Valley University. The authors declare no conflict
of interest.
References
1. Dunmarrow A. Motor management plans that work. Energy
Efficient Drives Q. 6(1), 30–35 (2018).
2. Kettleworth B., Dunmarrow A. Replace on failure. Energy
Efficient Drives Q. 9(4), 12–13 (2021).
3. Marchbanks-Oyelaran F. Who pays the meter? Split incentives
in public estates. Energy Behav. Organ. 3, 14–29 (2022).
4. Renshawe P. Paired metering of small savings. Measurement
in Machines 15, 60–67 (2024).
5. Tilsworth G., Marchbanks-Oyelaran F. Rebound without
prices. Energy Behav. Organ. 4, 101–113 (2023).

--- page 3 of 3 ---
F. Marchbanks-Oyelaran et al.
Energy and Behaviour in Organisations
79
Appendix A. Individual replacements
Table A1. Metered replacements. Efficiencies are nameplate nominal. Speeds are tachometer readings at the reference condition.
VSD: variable-speed drive in use. Savings are computed from the tabulated power readings and hours.
No.
Driven equipment
hp
VSD
Old %
New %
Hours /
yr
rpm old
rpm
new
kW old
kW new
Predicted
kWh/yr
Realised
kWh/yr
U01
AHU return fan
150
95.0
95.8
7,350
1,785
1,789
87.70
87.52
5,383
1,323
U02
AHU supply fan
75
92.0
95.4
2,670
1,785
1,792
38.38
37.46
3,652
2,456
U03
Chilled water pump
75
94.1
95.4
6,810
1,786
1,790
38.67
38.36
3,589
2,111
U04
Condenser water pump
50
93.0
94.5
6,670
1,787
1,791
27.90
27.64
2,954
1,734
U05
Plant air compressor, rotary screw
100
94.5
95.4
3,890
1,786
1,790
56.32
55.97
2,067
1,362
U06
Cooling tower fan
75
94.1
95.4
4,360
1,781
1,787
51.96
51.82
3,087
610
U07
Hot water pump
75
94.1
95.4
4,750
1,787
1,790
41.64
41.32
2,695
1,520
U08
Chilled water pump
100
94.5
95.4
5,030
1,785
1,789
58.87
58.81
2,794
302
U09
AHU supply fan
75
94.1
95.4
5,280
1,784
1,789
45.05
44.80
3,241
1,320
U10
AHU supply fan
100
yes
94.5
95.4
7,030
1,524
1,524
60.70
60.16
4,026
3,796
U11
Lab exhaust fan
60
93.6
95.0
7,370
1,784
1,789
40.46
40.16
4,394
2,211
U12
Chilled water pump
75
yes
94.1
95.4
5,830
1,664
1,664
51.39
50.74
4,083
3,789
W01
Backwash pump
150
95.0
95.8
4,610
1,782
1,787
102.13
102.17
3,932
−184
W02
Booster pump, end suction
100
94.5
95.4
7,520
1,786
1,791
54.87
54.76
3,893
827
W03
High-service pump, split case
50
91.3
94.5
2,600
1,778
1,788
34.50
33.89
3,037
1,586
W04
Raw water pump, vertical turbine
75
94.1
95.4
6,150
1,784
1,790
43.99
43.76
3,687
1,415
W05
Grit screw conveyor
50
93.0
94.5
3,480
1,784
1,791
27.88
27.55
1,540
1,148
W06
Booster pump, end suction
150
95.0
95.8
2,780
1,786
1,792
79.17
79.36
1,838
−528
W07
High-service pump, split case
100
yes
94.5
95.4
4,500
1,464
1,464
67.45
66.84
2,863
2,745
W08
High-service pump, split case
50
93.0
94.5
3,510
1,785
1,791
26.54
26.37
1,479
597
W09
Raw water pump, vertical turbine
75
94.1
95.4
3,840
1,786
1,790
43.13
42.80
2,257
1,267
W10
Aeration blower, rotary lobe
75
94.1
95.4
2,780
1,788
1,791
38.72
38.27
1,467
1,251
W11
Aeration blower, rotary lobe
75
94.1
95.4
3,580
1,785
1,790
43.44
42.97
2,119
1,683
W12
Sludge pump, progressive cavity
60
93.6
95.0
4,110
1,788
1,791
30.74
30.32
1,862
1,726
M01
Hydraulic power unit
75
92.0
95.4
6,270
1,780
1,789
52.07
50.38
11,636
10,596
M02
Chip conveyor
50
93.0
94.5
6,220
1,786
1,792
24.87
24.53
2,455
2,115
M03
Boiler ID fan
50
93.0
94.5
6,520
1,784
1,790
28.33
28.17
2,932
1,043
M04
Kiln circulation fan
100
94.5
95.4
4,060
1,783
1,789
63.63
63.68
2,437
−203
M05
Lumber conveyor
60
93.6
95.0
7,530
1,783
1,787
41.20
40.67
4,572
3,991
M06
Hydraulic power unit
75
94.1
95.4
4,490
1,786
1,789
41.56
41.09
2,543
2,110
M07
Debarker drive
50
93.0
94.5
3,140
1,785
1,791
28.25
27.89
1,408
1,130
M08
Dust collection fan
125
94.5
95.4
5,020
1,784
1,787
83.05
82.74
3,933
1,556
M09
Infeed conveyor
50
91.3
94.5
7,590
1,782
1,791
27.65
26.87
7,106
5,920
M10
Plant air compressor, rotary screw
75
94.1
95.4
7,250
1,787
1,790
42.62
42.05
4,211
4,133
M11
Plant air compressor, rotary screw
50
93.0
94.5
3,690
1,781
1,788
33.79
33.37
1,979
1,550
M12
Trim saw drive
100
92.4
95.4
6,870
1,779
1,788
65.47
63.71
14,144
12,091
W: water authority. U: university campus. M: wood products mill.
```

## L-013\_Vanterpoole\_2026\_MetaAnalysis.pdf

[Open the file](inputs/L-013_Vanterpoole_2026_MetaAnalysis.pdf) · PDF, 130 KB

```
--- page 1 of 3 ---
Circular Production Review
Volume 8 (2026), Article 112
1
The efficiency cost of rewinding electric motors: a systematic
review and meta-analysis
C. Vanterpoole, N. Rushbrooke
Circular Systems Group, Hollins Wray University
Received 30 January 2026 | Accepted 2 June 2026 | Available online 18 June 2026
Abstract. Repair is central to the circular economy, yet for energy-using products its benefit depends on whether the
repaired item performs as well as before. We reviewed 412 records on electric motor rewinding and pooled the six
measured studies that met our criteria, representing 101 motors. In a random-effects model, rewinding lowers full-load
efficiency by 0.69 percentage points (95 % confidence interval 0.39 to 1.00). Heterogeneity is high (I² = 93 %). The
finding holds when any single study is removed. We recommend 0.7 points as a default deduction in life-cycle studies
of motor repair. Repeated rewinding has no additional effect, as shown by two studies.
Keywords: meta-analysis; repair; circular economy; energy efficiency; electric motors
1. Background
Keeping products in use for longer is among the most
frequently recommended strategies for lowering material
demand. For products that consume energy, the advice
carries a condition: if the repaired item is less efficient
than it was, or less efficient than its replacement, savings
in manufacture may be lost in use. Motors are an
extreme case. They consume close to half of the world’s
electricity and, in continuous duty, use energy worth
many times their purchase price each year.
Life-cycle studies of motor repair have therefore had to
assume a figure for the efficiency lost in rewinding. The
figures chosen run from zero to two points, and are
seldom defended. Authors with ties to the repair trade
tend to cite low figures, and those with ties to
manufacturers high ones. A pooled estimate based on all
measurements should be less open to selective citation.
2. Methods
We searched five databases and two trade archives for
English-language reports between 1985 and 2025 with
the terms motor, rewind*, repair, efficiency and losses.
Records were kept if they (a) reported full-load efficiency
or total loss of at least eight motors after rewinding, (b)
gave a comparison value for the same motors, and (c)
allowed a mean and a standard error to be computed. Of
412 records, 37 were read in full and six retained. Two
authors extracted data independently.
The effect size is the change in full-load efficiency in
percentage points. Where a study reported losses rather
than efficiency, we converted each motor’s figures using
its rated output. We treated every publication as one
observation. A random-effects model (DerSimonian and
Laird) was used because the studies differ in date, motor
size and repair practice. Heterogeneity is described by Q
and I².
3. Results
Table 1 summarises the six studies and Figure 1 shows
them as a forest plot. All six found a fall in efficiency. The
pooled change is −0.69 points (95 % CI −1.00 to −0.39).
Q is 73.0 on five degrees of freedom and I² is 93 %,
which indicates that the studies do not estimate a single
common value.
Figure 1. Forest plot. Squares are sized by weight; the diamond
is the pooled estimate.
Leaving out one study at a time gives pooled values
from −0.52 to −0.84, so that no single study drives the
result. A test for small-study effects was not attempted
with six studies. Visual inspection suggests that the
smaller, older studies report larger losses.
Two studies, Harnvik et al. and Adeyinka-Brandt et al.,
examined motors rewound more than once. Both found
changes similar to those after a single rewind. The
agreement of two studies on this point gives us
confidence that the number of earlier rewinds can be
ignored.

--- page 2 of 3 ---
C. Vanterpoole and N. Rushbrooke
Circular Production Review
2
4. Discussion
A fall of 0.7 points is larger than the repair trade usually
admits and smaller than motor makers sometimes claim.
It exceeds the measurement uncertainty of a good
dynamometer. On that basis we believe the question of
whether rewinding lowers efficiency can be regarded as
closed. What remains is to reduce the loss.
The high heterogeneity deserves comment. Part of it
must come from changes in practice over thirty-five
years, and part from the types of motors studied. We
considered grouping the studies by date or burnout
method but judged that subgroups of two or three would
be too small to be informative, and present the overall
value as the best available summary. The most recent
study is also the only one to test motors that failed in
service, and its result lies near the older estimates. This
suggests to us that improvements in practice may have
been less effective than supposed.
For life-cycle studies we suggest a default of 0.7
points, with 0.4 and 1.0 as low and high cases. With the
default, repairing a motor that runs more than a few
thousand hours each year on fossil-heavy electricity is
unlikely to lower greenhouse gas emissions if the
replacement is more efficient. The balance will be
different where electricity is low in carbon.
4.1 Limitations
The pooled set contains only 101 motors, all above 37
kW. Grey literature from manufacturers may have been
missed. Two of the earliest reports do not describe the
repair process in detail. We did not contact authors.
5. Conclusion
Across six studies and 101 motors, rewinding lowered
full-load efficiency by 0.69 points. Analysts should stop
assuming that repair is free of energy cost.
Data and funding
Extracted data are given in full in Table 1. No external
funding was received.
References
1. Adeyinka-Brandt S, Taligaard M, Pellingham J. Where do the
extra watts go? Trans. Mach. Losses 12 (2020) 45–46.
2. Brackenholt R. Losses in motors returned from repair. Plant
Electr. Rev. 14 (1990) 22–27.
3. DerSimonian R, Laird N. Meta-analysis in clinical trials.
Control. Clin. Trials 7 (1986) 177–188.
4. Harnvik E, et al. Full-load efficiency of 24 induction motors
before and after rewinding. Rotating Mach. Pract. 31 (2018)
114–116.
5. Ishigaki W, Corrane T. Rewound motors: a ten-machine test
series. Util. Demand Stud. 3 (1995) 81–90.
6. Mottershead G. Rewind performance of twelve utility-owned
motors. Regional Power Research Note 09-16 (2009).
7. Wexcombe O, Drayhurst L, Imanaka H. Efficiency of rewound
motors returned from the field. J. Maint. Asset Res. 19 (2025)
301–304.

--- page 3 of 3 ---
C. Vanterpoole and N. Rushbrooke
Circular Production Review
3
Table 1. Studies included in the meta-analysis. The mean is the change in full-load efficiency; SE is the standard error of the mean.
Confidence interval for the pooled value in brackets.
Study
n Burnout
Reference value
Mean change, points
SE
Weight,
%
Brackenholt 1990
8
Not stated; “burned out
overnight”
Same motor, before
−1.90
0.30
11.5
Ishigaki & Corrane 1995
10 Oven, 450–500 °C
Same motor, before
−1.20
0.28
12.2
Mottershead 2009
12 Part limited to 370 °C
Same motor, before
−0.20
0.11
18.4
Harnvik et al. 2018
24 18 of 24 limited to 370 °C
Same motor, before
−0.24
0.05
19.9
Adeyinka-Brandt et al. 2020
16 10 of 16 limited
Same motor, before
−0.34
0.06
19.7
Wexcombe et al. 2025
31 Part at 360 °C
Nameplate nominal
−0.96
0.11
18.4
Pooled, random effects
101
−0.69 (−1.00 to −0.39)
100
```

## L-014\_Castellbrook\_2026\_Displacement.pdf

[Open the file](inputs/L-014_Castellbrook_2026_Displacement.pdf) · PDF, 113 KB

```
--- page 1 of 3 ---
Journal of Product Life Extension
Volume 5, Number 2, Spring 2026, pages 133–135
133
Does a repaired motor replace a new one? Displacement in the
industrial motor market
V. Castellbrook and Y. Nakasato-Reeve
Center for Product Life Extension, Great Bend State University
Received July 21, 2025. Accepted March 3, 2026. Published April 27, 2026.
Abstract. Environmental claims for repair usually assume that every repaired product prevents the manufacture of a
new one. We test the assumption for electric motors using records of 1,146 repairs at 318 industrial plants in the
central and southern United States. In 55 % of cases the repair took the place of a purchase. In the others, a new motor
had been bought to restart the process and the repaired one went to the storeroom, or the plant would have managed
without buying. Displacement rises with size, from 41 % for motors under 50 hp to 81 % above 200 hp. We discuss the
meaning of these figures for claims about avoided production and the effect of coming changes in federal efficiency
standards.
Keywords: displacement; repair; electric motors; avoided production; circular economy; efficiency standards
1. Introduction
A product saved from the scrapyard is not necessarily a product that need not be made. This simple observation has
been slow to reach the practice of environmental accounting. Where a firm repairs or refurbishes goods, its
sustainability report is likely to state the weight of material “saved” as the number of units repaired multiplied by the
weight of a new unit. The calculation is correct only if each repaired unit takes the place of a new one that would
otherwise have been bought.
Economists describe the proportion that does so as the displacement rate. Studies of recycled materials, used
clothing and refurbished phones have found rates far below one. Industrial equipment might be expected to do better.
A plant has a fixed number of shafts to turn, and a motor that comes back from repair goes to one of them. Yet plants
also keep spares, and failures do not wait for the repair shop. We examine how repaired motors are in fact used.
2. Data
The data come from maintenance systems at 318 plants that subscribe to a common asset-management service.
Industries include food, paper and wood, chemicals, water supply, metals and minerals. From all motor repairs closed
between January 2019 and December 2022 we drew a sample stratified by size, limited to repairs that included a new
stator winding, and traced each one in work orders, purchase orders and storeroom records for six months before and
24 months after the repair. Where records left doubt, we telephoned the plant. Complete histories were obtained for
1,146 repairs.
Each repair was given one of three outcomes. In place of purchase: the repaired motor returned to duty, no new
motor had been bought for that position, and the plant’s records or staff indicated that one would have been bought
had repair not been available. To storeroom: a new motor was purchased to restart the process and the repaired
motor was put in stock. No purchase either way: the position would have been filled from existing stock or given up.
Repaired motors placed in stock were followed to the end of the 24 months. Only 17 of them had been installed by then,
and they have not been moved between categories.
3. Results
Table 1 gives outcomes by motor size. Across the sample, repair took the place of a purchase in 631 of 1,146 cases. The
rate was lowest for small motors. These are held by dealers in quantity and can be bought and fitted the same day, so
by the time the repair is finished the process is running on a new motor. Large motors have long delivery times and
high prices, and are repaired because the plant has little choice.

--- page 2 of 3 ---
V. Castellbrook and Y. Nakasato-Reeve
Journal of Product Life Extension
134
Table 1. What happened to repaired motors, by size.
Motor size
Repairs
In place of
purchase
To storeroom, new
motor bought
No purchase either
way
Displacement
rate
Under 50 hp
498
204
189
105
0.41
50 to 200 hp
512
317
128
67
0.62
Over 200 hp
136
110
12
14
0.81
All in sample
1,146
631
329
186
0.55
Figure 1. Outcomes of motor repair by size.
Industry made little difference once size was taken into account. Plants with a written spares policy had slightly
lower displacement, since they were better supplied with stock. We found no trend over the four years.
The overall rate depends on the mix of sizes in our sample, which over-represents large motors by design. Readers
should apply the rates by size to their own mix and not use the average.
4. Discussion
4.1 Claims about avoided production
For motors, as for other goods, a claim that each repair avoids the manufacture of one new unit is not supported. The
overstatement is modest for large motors and severe for small ones. A repair firm that wishes to report avoided
production should count repairs by size and multiply by the rate for that size. It should also state that the figure is an
estimate drawn from survey data.
Our results say nothing about the quality of repair or the energy used by the motors afterwards. They concern a
population of repairs, after the event. A buyer who is deciding today whether to rewind a given motor or buy another
in its place has, by the terms of that decision, a displacement rate of one.
4.2 The moving benchmark
The motor that is displaced is also changing. Since 2016 the federal minimum for most new general-purpose motors up
to 500 hp has been the Premium level. The Department of Energy’s rule of June 2023 raises the minimum for motors of
100 to 250 hp to the level that the industry calls Super Premium, equivalent to the international class IE4, for units
manufactured from June 1, 2027. For a 100 hp, four-pole enclosed motor, nominal efficiency moves from 95.4 to 96.2 %.
Motors below 100 hp and above 250 hp stay at Premium. The rule is described here as it stood when this article went
to press.
These standards govern new motors. They do not set a minimum for a motor that is repaired and returned to its
owner. Some plants will therefore see a growing gap between the motors they repair and those they could buy. We
expect higher prices for new motors to raise displacement for the sizes affected, but have no data with which to test
this.

--- page 3 of 3 ---
V. Castellbrook and Y. Nakasato-Reeve
Journal of Product Life Extension
135
4.3 Limitations
The plants subscribe to a maintenance service and are probably better organized than average. What a plant would
have done without repair is a judgment, even when supported by records. Motors sold on by repair shops were not
covered.
5. Conclusion
About 55 % of the motor repairs we traced took the place of a new motor. The share depends strongly on size. Those
who publish figures for avoided production should use rates by size and abandon the assumption that repair and
purchase exchange one for one.
Acknowledgments
Data were supplied under a confidentiality agreement by the operator of the asset-management service, which did not
review the manuscript. The research received no outside funding.
References
1. Castellbrook, V. 2023. Counting what was not made. Journal of Product Life Extension 2(1): 5–18.
2. Nakasato-Reeve, Y. 2021. Spare parts and the afterlife of equipment. Storeroom Economics 11(3): 210–224.
3. U.S. Department of Energy. 2023. Energy Conservation Program: Energy Conservation Standards for Electric Motors. Direct final
rule. June 1, 2023. 10 CFR Part 431.
4. Zink, T., and R. Geyer. 2017. Circular economy rebound. Journal of Industrial Ecology 21(3): 593–602.
```

## PS-REG-04\_Evidence\_Register\_2025.docx

[Open the file](inputs/PS-REG-04_Evidence_Register_2025.docx) · Word document, 41 KB

Evidence register, 2025 edition. Issued October 17, 2025. Owner: Rebecca Walker. Prepared by Product Stewardship. Next edition due October 2026.

#### 1. What this register is for

We rewind motors and we sell new ones, from the same counter. Customers ask which is better for energy and carbon, and for some years they got a different answer depending on who picked up the phone. This register sets out what published research supports, so that the repair shop, new-motor sales and corporate communications all say the same thing. It is reviewed every October against whatever has been published since the last edition.

Each statement in Section 4 is written so that it can be quoted. If a statement cannot be supported at the grade shown it is reworded, downgraded or retired. Retired statements stay in the record with the reason and the date.

#### 2. How we grade confidence

| **Grade**       | **Meaning**                                                                                                        |
|-----------------|--------------------------------------------------------------------------------------------------------------------|
| High            | At least three independent measured studies agree, under conditions close to those of our own work.                |
| Moderate        | Two independent studies agree, or several agree under conditions that differ from ours in ways we can account for. |
| Low             | One study, or indirect evidence only.                                                                              |
| Not established | Evidence is absent, too thin or in conflict. May not be quoted.                                                    |

#### 3. House basis for comparison

Studies use different motors, hours, lifetimes, grids and units. When we set one result beside another, or quote a number, we restate it for the following case. The basis is fixed so that editions can be compared; a customer’s own hours can be substituted when answering that customer.

| **Item**           | **House value**                                                                                                     |
|--------------------|---------------------------------------------------------------------------------------------------------------------|
| Motor              | 100 hp (74.6 kW), four-pole, TEFC, 60 Hz, across-the-line                                                           |
| Load               | 75 % of rated shaft power, the same before and after. Full-load efficiency is used at this load.                    |
| Hours              | 4,000 a year                                                                                                        |
| Period             | 10 years from the repair-or-replace decision                                                                        |
| Electricity        | 0.42 kg CO2e per kWh delivered, SPP South region, held flat                                                         |
| Climate metric     | GWP100, reported as metric tons CO2e per motor over the period, net of making the new motor and of doing the rewind |
| Break-even         | Hours a year at which rewinding and replacing come out equal over the period                                        |
| Nominal efficiency | Standard 92.4 %; Energy Efficient 94.5 %; Premium 95.4 %                                                            |

Figures for making a motor and for carrying out a rewind are taken from the best life-cycle source we hold, and the source is named.

#### 4. Standing statements, 2025

| **No.** | **Statement**                                                                                                                         | **Grade** | **Sources**                         | **Where it is used**                             |
|---------|---------------------------------------------------------------------------------------------------------------------------------------|-----------|-------------------------------------|--------------------------------------------------|
| E1      | Rewinding a motor uses about 90 % less energy and carbon than buying a new one.                                                       | Moderate  | L-005                               | Repair quotes; website; plant tour script        |
| E2      | A rewind done to our procedure does not measurably reduce motor efficiency.                                                           | High      | L-001, L-002, L-003                 | Repair quotes; website                           |
| E3      | The finding in E2 rests on three independent test programs.                                                                           | High      | L-001, L-002, L-003                 | Website footnote; bid documents                  |
| E4      | Over its whole life a rewound motor has a lower carbon footprint than a premium-efficiency replacement.                               | Moderate  | L-005                               | Website; hospital and campus bids                |
| E5      | Replacing a failed 100 hp motor with a Premium motor saves more than 200 metric tons of CO2e over its life.                           | Moderate  | L-006                               | New-motor brochure; utility rebate presentations |
| E6      | A Premium replacement delivers the energy saving that the two nameplates predict.                                                     | Moderate  | L-006; general engineering practice | New-motor quotes; savings calculator             |
| E7      | Every motor we rewind is one new motor that does not have to be made.                                                                 | Low       | None held; reasoned from practice   | Annual sustainability page                       |
| E8      | Core-loss testing before and after burnout is the best single check that a rewind will hold its efficiency. Our limit is a 20 % rise. | Moderate  | L-001, L-002                        | Shop procedure SP-11; repair quotes              |
| E9      | A second or later rewind does no more harm than the first.                                                                            | Moderate  | L-001, L-002                        | Repair counter; motor history tags               |
| E10     | Federal efficiency standards apply to new motors and not to repaired ones. The new motor to compare against is NEMA Premium.          | High      | L-006; 10 CFR Part 431              | All teams                                        |

#### 5. Sources held

| **No.** | **Reference**                                                                                                                                                                                                                                        | **Added** | **Held as**                    |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|--------------------------------|
| L-001   | Harnvik, E., et al. 2018. Full-load efficiency of 24 induction motors before and after rewinding. Rotating Machinery Practice 31(2).                                                                                                                 | 2021      | Full text                      |
| L-002   | Adeyinka-Brandt, S., et al. 2020. Where do the extra watts go? Transactions on Machine Losses 12.                                                                                                                                                    | 2021      | Full text                      |
| L-003   | Mottershead, G. 2009. Rewind performance of twelve utility-owned motors. Regional Power Research Note 09-16. Twelve motors, 50 to 150 hp, tested before and after by the utility’s own laboratory; core limited to 370 °C; mean change −0.20 points. | 2021      | Abstract and results page only |
| L-005   | Sjöqvarn, I., and T. Haldbakk. 2022. Rewind or replace? Nordic Journal of Life Cycle Studies 14(3).                                                                                                                                                  | 2023      | Full text                      |
| L-006   | Kettleworth, B., and A. Dunmarrow. 2021. Replace on failure. Energy Efficient Drives Quarterly 9(4).                                                                                                                                                 | 2022      | Full text                      |

L-004 and L-007 to L-010 deal with bearings, varnish emissions and shipping. They are kept in the separate shop-environment register, PS-REG-06.

#### 6. Open points carried forward

- No study we hold has tested motors that had failed in service. E2 may need to be narrowed if one appears.

- E7 has never had a source. Look for one.

- Nothing held on motors below 50 hp.

- E4 and E5 are quoted by different teams and customers have noticed.

#### 7. Revision history

| **Edition**  | **Change**                                                                      |
|--------------|---------------------------------------------------------------------------------|
| October 2021 | First edition. Statements E1 to E3, E8 and E9.                                  |
| October 2022 | E5 and E6 added after L-006 was received.                                       |
| October 2023 | E4 added after L-005 was received. House basis written down for the first time. |
| October 2024 | No new literature. E10 added. Grid factor updated from 0.45 to 0.42.            |
| October 2025 | No new literature received before the cut-off. E7 moved from Moderate to Low.   |

## questions\_for\_2026\_edition.eml

[Open the file](inputs/questions_for_2026_edition.eml) · email, 2 KB

```
From: Rebecca Walker <rebecca.walker@crossbayouapparatus.com>
To: Tunde Ferguson <tunde.ferguson@crossbayouapparatus.com>
Date: Fri, 09 Oct 2026 16:41:22 -0500
Subject: Fwd: Questions for the 2026 register

Tunde, the three questions, as they came to me. I have promised all of them
a straight answer.

Rebecca

---------- Forwarded message ----------
From: Sean Bell, Repair Sales
Date: Tue, 06 Oct 2026 08:17
Subject: Re: Questions for the 2026 register

Rebecca,

We are reprinting the tag that goes on every rewound motor when it leaves the
floor. I would like it to say "Rewound with no loss of efficiency." We had 612
out the door last fiscal year and every one of them would carry it. A customer
sent me a paper from last fall saying you lose a full point on motors that have
really failed, and another one from this summer that says 0.7. Are they right,
and can I print the tag?

Sean

---------- Forwarded message ----------
From: Leticia Welch, New Motor Sales
Date: Wed, 07 Oct 2026 13:52
Subject: Re: Questions for the 2026 register

Hi Rebecca,

I am quoting a water district on twelve 100 hp motors that have failed or are
about to. All four-pole TEFC, Energy Efficient nameplates, direct-coupled to
split-case pumps, across-the-line starters, no drives. They run about 6,000
hours a year at three-quarter load, against throttle valves that nobody
touches. The order would ship in January and they would be Premium.

The brochure says 234 tons a motor, so I make that about 2,800 tons for the
job. Their engineer has read that public agencies only ever get half of what is
promised because their people get careless. What should I put in the proposal?

Leticia

---------- Forwarded message ----------
From: Beatriz Andrews, VP Operations
Date: Thu, 08 Oct 2026 10:05
Subject: Re: Questions for the 2026 register

Rebecca,

One number for me, for the sustainability page: how many new motors did our 612
rewinds keep from being made? Last year's page simply used the job count.

Thanks,
Beatriz
```

## rewind\_jobs\_FY2026.csv

[Open the file](inputs/rewind_jobs_FY2026.csv) · CSV table, 81 KB

| job\_no | date\_in | customer\_type | hp | poles | enclosure | nameplate\_class | nameplate\_eff | driven\_equipment | drive | vfd | hours\_per\_year\_est | failure\_mode | core\_before\_W\_per\_lb | core\_after\_W\_per\_lb | prior\_rewinds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CB26-01018 | 2025-10-01 | Food &amp; feed | 30 | 4 | TEFC | Premium | 93.6 | Mixer / agitator | Direct | N | 5000 | Overload |   |   | 0 |
| CB26-01024 | 2025-10-01 | Chemical | 5 | 4 | TEFC | Energy efficient | 87.5 | Centrifugal pump | Direct | N | 3000 | Turn-to-turn short |   |   | 0 |
| CB26-01036 | 2025-10-03 | Municipal water &amp; wastewater | 60 | 2 | TEFC | Standard | 91.6 | Compressor, screw | Direct | N | 3000 | Ground fault | 4.05 | 4.49 | 0 |
| CB26-01039 | 2025-10-03 | Aggregate &amp; asphalt | 5 | 4 | ODP | Standard | 83.3 | Fan / blower, centrifugal | Belt | N | 4000 | Contamination / moisture | 3.97 | 3.91 | 0 |
| CB26-01045 | 2025-10-03 | Hospital / campus | 125 | 4 | TEFC | Standard | 92.6 | Centrifugal pump | Direct | Y | 4000 | Phase-to-phase short | 2.15 | 2.24 | 0 |
| CB26-01055 | 2025-10-04 | Hospital / campus | 100 | 4 | TEFC | Energy efficient | 94.5 | Compressor, reciprocating | Belt | N | 3000 | Contamination / moisture | 4.51 | 4.83 | 0 |
| CB26-01060 | 2025-10-06 | Aggregate &amp; asphalt | 7.5 | 4 | TEFC | Premium | 91.7 | Centrifugal pump | Direct | N | 2000 | Phase-to-phase short | 4.60 | 5.04 | 1 |
| CB26-01071 | 2025-10-07 | Chemical | 250 | 2 | TEFC | Energy efficient | 95.0 | Compressor, reciprocating | Direct | N | 6000 | Contamination / moisture | 3.91 | 4.56 | 3 |
| CB26-01075 | 2025-10-07 | Forest products | 25 | 4 | TEFC | Energy efficient | 92.4 | Conveyor | Belt | N | 2500 | Bearing failure, rotor rub | 5.29 | 5.51 | unk |
| CB26-01084 | 2025-10-07 | Municipal water &amp; wastewater | 7.5 | 4 | TEFC | Not legible |   | Centrifugal pump | Direct | N | 2000 | Single phased |   |   | 0 |
| CB26-01089 | 2025-10-08 | Aggregate &amp; asphalt | 20 | 8 | TEFC | Energy efficient | 91.0 | Centrifugal pump | Direct | N | 7000 | Overload | 3.30 | 5.40 | 0 |
| CB26-01097 | 2025-10-08 | Food &amp; feed | 50 | 4 | TEFC | Standard | 91.3 | Centrifugal pump | Direct | N | 5000 | Turn-to-turn short | 5.20 | 5.51 | 1 |
| CB26-01105 | 2025-10-08 | Hospital / campus | 10 | 8 | ODP | Standard | 86.0 | Saw / planer | Belt | N | 1000 | Ground fault | 2.15 | 2.12 | 0 |
| CB26-01113 | 2025-10-09 | Oil &amp; gas | 5 | 2 | TEFC | Premium | 89.5 | Saw / planer | Belt | N | 4000 | Contamination / moisture |   |   | unk |
| CB26-01115 | 2025-10-09 | Forest products | 7.5 | 4 | TEFC | Energy efficient | 89.5 | Conveyor | Belt | Y | 8400 | Bearing failure, rotor rub |   |   | 0 |
| CB26-01127 | 2025-10-10 | Steel &amp; fabrication | 100 | 4 | TEFC | Standard | 92.4 | Centrifugal pump | Direct | N | 6000 | Overload | 4.54 | 7.13 | 2 |
| CB26-01133 | 2025-10-12 | Oil &amp; gas | 75 | 2 | ODP | Standard | 92.0 | Cooling tower fan | Direct | N | 4000 | Bearing failure, rotor rub |   |   | 1 |
| CB26-01140 | 2025-10-12 | Steel &amp; fabrication | 10 | 8 | TEFC | Energy efficient | 89.5 | Centrifugal pump | Direct | Y | 4000 | Phase-to-phase short | 3.34 | 3.57 | 0 |
| CB26-01148 | 2025-10-13 | Municipal water &amp; wastewater | 350 | 4 | ODP | Premium | 96.2 | Fan / blower, centrifugal | Belt | N | 1000 | Ground fault | 3.31 | 3.80 | 0 |
| CB26-01155 | 2025-10-15 | Food &amp; feed | 5 | 4 | TEFC | Energy efficient | 87.5 | Crusher / hog | Direct | Y | 7000 | Bearing failure, rotor rub |   |   | 1 |
| CB26-01160 | 2025-10-17 | Food &amp; feed | 30 | 6 | TEFC | Energy efficient | 92.4 | Fan / blower, centrifugal | Direct | N | 6000 | Turn-to-turn short |   |   | 0 |
| CB26-01165 | 2025-10-18 | Municipal water &amp; wastewater | 75 | 4 | TEFC | Energy efficient | 94.1 | Fan / blower, centrifugal | Belt | N | 8400 | Bearing failure, rotor rub | 4.43 | 4.64 | unk |
| CB26-01172 | 2025-10-19 | Municipal water &amp; wastewater | 7.5 | 8 | ODP | Energy efficient | 89.5 | Blower, rotary lobe | Direct | N | 4000 | Phase-to-phase short | 3.10 | 3.00 | 1 |
| CB26-01179 | 2025-10-19 | Hospital / campus | 15 | 2 | TEFC | Energy efficient | 91.0 | Centrifugal pump | Direct | Y | 2000 | Overload |   |   | unk |
| CB26-01186 | 2025-10-19 | Food &amp; feed | 500 | 2 | TEFC | Energy efficient | 95.0 | Conveyor | Belt | N | 4000 | Single phased | 5.24 | 6.05 | 0 |
| CB26-01195 | 2025-10-20 | Food &amp; feed | 125 | 6 | TEFC | Energy efficient | 94.5 | Conveyor | Belt | N | 4000 | Turn-to-turn short |   |   | 3 |
| CB26-01200 | 2025-10-20 | Food &amp; feed | 5 | 4 | ODP | Premium | 89.5 | Centrifugal pump | Direct | N | 3000 | Ground fault |   |   | 0 |
| CB26-01207 | 2025-10-21 | Oil &amp; gas | 25 | 4 | TEFC | Energy efficient | 92.4 | Compressor, screw | Direct | N | 8400 | Single phased | 4.34 | 4.39 | 0 |
| CB26-01214 | 2025-10-22 | Food &amp; feed | 100 | 8 | ODP | Energy efficient | 94.5 | Hydraulic unit | Direct | N | 3000 | Turn-to-turn short | 4.21 | 4.23 | unk |
| CB26-01225 | 2025-10-23 | Forest products | 10 | 2 | TEFC | Standard | 86.0 | Vertical turbine pump | Direct | Y | 6000 | Overload |   |   | 0 |
| CB26-01230 | 2025-10-23 | Oil &amp; gas | 75 | 4 | TEFC | Premium | 95.4 | Centrifugal pump | Direct | N | 4000 | Bearing failure, rotor rub | 4.54 | 6.63 | 0 |
| CB26-01237 | 2025-10-23 | Steel &amp; fabrication | 100 | 4 | WP-I | Not legible |   | Crusher / hog | Direct | N | 8000 | Ground fault | 3.44 | 3.57 | 0 |
| CB26-01243 | 2025-10-24 | Chemical | 125 | 8 | TEFC | Premium | 95.4 | Crusher / hog | Direct | N | 4000 | Single phased |   |   | 0 |
| CB26-01251 | 2025-10-24 | Steel &amp; fabrication | 30 | 2 | TEFC | Premium | 93.6 | Conveyor | Belt | N | 7000 | Turn-to-turn short | 5.19 | 5.65 | 1 |
| CB26-01259 | 2025-10-25 | Municipal water &amp; wastewater | 100 | 4 | TEFC | Premium | 95.4 | Centrifugal pump | Direct | Y | 6000 | Turn-to-turn short | 4.40 | 4.68 | 0 |
| CB26-01267 | 2025-10-26 | Food &amp; feed | 20 | 4 | TEFC | Energy efficient | 91.0 | Centrifugal pump | Direct | N | 2000 | Bearing failure, rotor rub |   |   | 1 |
| CB26-01270 | 2025-10-26 | Chemical | 100 | 6 | TEFC | Energy efficient | 94.5 | Vertical turbine pump | Direct | N | 1000 | Bearing failure, rotor rub | 3.08 | 3.31 | 0 |
| CB26-01277 | 2025-10-27 | Forest products | 40 | 4 | TEFC | Energy efficient | 93.0 | Compressor, screw | Direct | N | 5000 | Ground fault |   |   | 0 |
| CB26-01283 | 2025-10-28 | Oil &amp; gas | 75 | 4 | TEFC | Premium | 95.4 | Blower, rotary lobe | Direct | N | 8400 | Turn-to-turn short | 3.68 | 3.53 | unk |
| CB26-01290 | 2025-10-28 | Food &amp; feed | 5 | 4 | TEFC | Energy efficient | 87.5 | Fan / blower, centrifugal | Belt | N | 1000 | Ground fault | 2.99 | 3.14 | 1 |
| CB26-01297 | 2025-10-29 | Food &amp; feed | 7.5 | 6 | TEFC | Energy efficient | 89.5 | Centrifugal pump | Direct | N | 2000 | Single phased | 2.51 | 2.80 | 0 |
| CB26-01306 | 2025-10-29 | Forest products | 20 | 8 | TEFC | Not legible |   | Hydraulic unit | Direct | N | 4000 | Overload |   |   | 2 |
| CB26-01316 | 2025-10-30 | Forest products | 7.5 | 6 | ODP | Premium | 91.7 | Cooling tower fan | Direct | N | 2500 | Ground fault | 5.21 | 5.21 | 3 |
| CB26-01321 | 2025-10-31 | Oil &amp; gas | 50 | 4 | TEFC | Standard | 91.3 | Centrifugal pump | Direct | Y | 8400 | Contamination / moisture | 5.22 | 5.14 | 1 |
| CB26-01327 | 2025-11-01 | Municipal water &amp; wastewater | 100 | 2 | TEFC | Not legible |   | Blower, rotary lobe | Direct | N | 8000 | Overload |   |   | 1 |
| CB26-01332 | 2025-11-02 | Chemical | 200 | 4 | TEFC | Standard | 93.5 | Cooling tower fan | Direct | N | 4000 | Turn-to-turn short | 3.24 | 3.15 | 0 |
| CB26-01342 | 2025-11-02 | Steel &amp; fabrication | 50 | 4 | ODP | Energy efficient | 93.0 | Hydraulic unit | Direct | Y | 8400 | Phase-to-phase short |   |   | 0 |
| CB26-01347 | 2025-11-02 | Oil &amp; gas | 20 | 4 | TEFC | Premium | 93.0 | Fan / blower, centrifugal | Belt | N | 2000 | Ground fault |   |   | 1 |
| CB26-01356 | 2025-11-03 | Food &amp; feed | 350 | 4 | TEFC | Energy efficient | 95.0 | Centrifugal pump | Direct | N | 4000 | Turn-to-turn short | 3.09 | 3.54 | 0 |
| CB26-01364 | 2025-11-04 | Aggregate &amp; asphalt | 5 | 4 | TEFC | Premium | 89.5 | Centrifugal pump | Direct | N | 5000 | Overload | 3.37 | 3.41 | 1 |
| CB26-01370 | 2025-11-04 | Aggregate &amp; asphalt | 125 | 4 | TEFC | Energy efficient | 94.5 | Fan / blower, centrifugal | Direct | Y | 6000 | Single phased |   |   | 0 |
| CB26-01377 | 2025-11-05 | Chemical | 100 | 2 | ODP | Energy efficient | 94.5 | Fan / blower, centrifugal | Belt | Y | 4000 | Overload |   |   | 0 |
| CB26-01385 | 2025-11-05 | Aggregate &amp; asphalt | 60 | 4 | TEFC | Energy efficient | 93.6 | Saw / planer | Belt | N | 4000 | Ground fault | 4.11 | 6.33 | 0 |
| CB26-01391 | 2025-11-05 | Forest products | 20 | 4 | ODP | Premium | 93.0 | Centrifugal pump | Direct | N | 8000 | Turn-to-turn short |   |   | 0 |
| CB26-01397 | 2025-11-06 | Hospital / campus | 150 | 4 | TEFC | Premium | 95.8 | Hydraulic unit | Direct | N | 8000 | Contamination / moisture | 5.27 | 5.58 | unk |
| CB26-01406 | 2025-11-06 | Food &amp; feed | 50 | 4 | TEFC | Energy efficient | 93.0 | Centrifugal pump | Direct | N | 2500 | Contamination / moisture |   |   | 0 |
| CB26-01410 | 2025-11-07 | Municipal water &amp; wastewater | 125 | 8 | TEFC | Premium | 95.4 | Conveyor | Direct | N | 5000 | Phase-to-phase short | 4.90 | 5.60 | 0 |
| CB26-01420 | 2025-11-08 | Steel &amp; fabrication | 75 | 4 | ODP | Energy efficient | 94.1 | Conveyor | Belt | Y | 3000 | Overload | 3.53 | 3.71 | 1 |
| CB26-01423 | 2025-11-09 | Chemical | 50 | 4 | TEFC | Energy efficient | 93.0 | Centrifugal pump | Direct | N | 4000 | Contamination / moisture | 3.03 | 3.38 | unk |

… (553 more rows and more columns in the original file)
