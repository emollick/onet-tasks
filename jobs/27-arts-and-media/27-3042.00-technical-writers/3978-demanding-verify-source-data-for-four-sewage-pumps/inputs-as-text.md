# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_TP-014\_Source\_Data\_Review.docx

[Open the file](inputs/01_TP-014_Source_Data_Review.docx) · Word document, 39 KB

**TP-014 Source Data Review for Equipment Manuals**

#### 1. Purpose

Every operation and maintenance manual issued by the Authority is written from a verified data book. This procedure sets out what the data book contains and how values are chosen. Writers take data from the data book only, and do not go back to the manufacturer’s literature.

#### 2. General rules

1.  The data book describes the equipment as it is installed on the date of the field survey.

2.  Give every value by unit. Do not write “typical” or “see manual”.

3.  Give the source document and page, table or sheet for every value. Where a value is worked out, show the inputs and the method.

4.  Use US customary units. Give the maker’s unit as well where it differs.

5.  Mark any value that cannot be relied on as HOLD, with the reason. A value on HOLD is not used in a manual.

6.  Technical Publications does not change plant settings or equipment. Proposed changes go to the owner in section 6.

#### 3. Order of precedence

Where documents differ, use the first of the following that covers the point, unless safety or sound practice requires a more conservative value. Record the decision in worksheet F.

- Field survey, for what is installed

- Maker’s certified data for the serial number

- Maker’s service bulletins

- Maker’s instruction manual

- Trade catalogs

- Authority records and drawings

#### 4. Worksheets

| **Sheet** | **Title**                             | **Content, for each unit**                                                                                                                                                                                                                                                     |
|-----------|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A         | Configuration register                | Pump, rotating assembly, motor, drive and coupling, with serial numbers, what each code means, and the applicable service bulletins                                                                                                                                            |
| B         | Operating limits                      | Minimum and maximum flow; minimum and maximum drive frequency for one pump running, with the effect of other pumps running; motor load and current limit; rotation; seal water pressure and flow; alignment; temperature limits. Compare with the settings found in the survey |
| C         | Lubrication and scheduled maintenance | Each lubrication point and each maker’s task: lubricant, Authority stock number, amount, maker’s interval, interval in months at current running hours, Authority frequency code                                                                                               |
| D         | Clearances, torques and spares        | Wear ring clearance new and renewal; casing cover, handhole cover and impeller bolt torque; maker’s recommended spares by part number                                                                                                                                          |
| E         | Energy isolation points               | Every energy source to be isolated before the pump, motor or drive is opened: source, isolating device and tag, stored energy, how it is released and verified. Maintenance turns this sheet into the lockout procedure                                                        |
| F         | Source conflicts and open items       | Each conflict or gap: the sources, the value used, the reason, the owner, and status OPEN or CLOSED. Include apparent conflicts that were checked and found to agree                                                                                                           |

#### 5. Frequency codes

Convert intervals in running hours to calendar months using the running hours of the last full fiscal year (October to September). Use the longest code that does not exceed the maker’s interval.

| **Code** | **W**  | **M**   | **Q**    | **S**    | **A**     | **B**     |
|----------|--------|---------|----------|----------|-----------|-----------|
| Interval | Weekly | 1 month | 3 months | 6 months | 12 months | 24 months |

Intervals longer than 24 months are stated in years.

#### 6. Owners

| **Subject**                                          | **Owner**                                     |
|------------------------------------------------------|-----------------------------------------------|
| Equipment configuration, station settings, pump duty | Jonathan Wood, Director of Wastewater Pumping |
| Electrical settings and protection                   | Ashley Green, Electrical Engineer             |
| Maintenance program, lubricants, stores              | Natalie Payne, Maintenance Superintendent     |
| Questions to makers and repair shops                 | Technical Publications, through the Manager   |

#### 7. Release

The reviewer states in a covering memorandum which units and which worksheets are ready for use by writers, which are on HOLD, and what will clear each HOLD.

## 02\_HallamVoss\_NCH\_IOM\_Rev7.pdf

[Open the file](inputs/02_HallamVoss_NCH_IOM_Rev7.pdf) · PDF, 165 KB

```
--- page 1 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 1
NCH SERIES
Horizontal End-Suction Non-Clog Pumps
Installation, Operation and Maintenance Manual
Sizes NCH 8 through NCH 14, frame mounted
Manual NCH-IOM, Revision 7, March 2019
Hallam-Voss Pump Company, Lima, Ohio
This manual covers the complete NCH line. Not every instruction applies to every pump. Options furnished are
identified by the codes on the pump nameplate and the bearing frame tag, which are explained in Section 1. Certified
data supplied with the order take precedence over the typical data in this manual.
Section
Subject
1
Identification
2
Safety
3
Receiving and storage
4
Installation and alignment
5
Stuffing box and seal water
6
Operation
7
Performance data
8
Lubrication
9
Scheduled maintenance
10
Disassembly and reassembly
11
Troubleshooting
12
Parts list

--- page 2 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 2
1. Identification
1.1 Construction
The NCH is of back pull-out construction. The casing, with its wear ring, casing feet, handhole cover and casing
hardware, remains connected to the piping. The rotating assembly consists of the impeller with its wear ring, shaft,
stuffing box cover with packing or mechanical seal, and the complete bearing frame. It is withdrawn from the casing as
a unit after the coupling spacer is removed.
All NCH 12 pumps use the 12F bearing frame. Rotating assemblies of the same size share one casing fit and one
coupling fit.
1.2 Nameplate and tag
The stainless nameplate on the casing carries the pump serial number, the size and the casing code. A brass tag on
the bearing frame carries the rotating assembly number (R-xxxx). The rotating assembly code is recorded against
that number in the order data. When ordering parts give the serial number for casing parts and the rotating assembly
number for all other parts.
1.3 Codes
Table 1-1 Casing code, for example C-A5
Position
Code
Meaning
Casing wear ring
A
Bronze, C93200
D
Stainless steel, type 316
N
No ring
Casing hardware
5
SAE Grade 5 steel, zinc plated
8
Type 316 stainless steel, ASTM A193 B8M Class 1
Table 1-2 Rotating assembly code, for example 150-A-K-G
Position
Code
Meaning
Impeller diameter
150, 160, 170
15.00, 16.00, 17.00 in. (NCH 12)
Impeller wear ring
A
Bronze, C93200
H
Stainless steel, type 420, hardened
Stuffing box
K
Packing with lantern ring
M
Double mechanical seal, pressurized barrier
S
Single mechanical seal
Bearing frame lubrication
G
Grease
L
Oil bath with constant level oiler
2. Safety
Signal words in this manual follow ANSI Z535.6. The user is responsible for the training of personnel and for written
energy control procedures covering the complete installation, including equipment not furnished by Hallam-Voss.
DANGER  Rotating parts. Contact will cause death or serious injury. Never operate the pump without the coupling
guard.
WARNING  The casing may contain sewage under pressure and toxic or flammable gas. Relieve pressure and
drain the casing before loosening any joint. Ventilate the area.
WARNING  Never run the pump with the suction or discharge valve closed. Liquid in the casing will heat and the
casing can burst.

--- page 3 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 3
CAUTION  Lifting. A complete 12F rotating assembly weighs 1,140 lb. Use the lifting eye on the frame and a second
sling at the stuffing box cover.
3. Receiving and Storage
Inspect on arrival and report damage to the carrier. Pumps are shipped with the frame dry of oil. Oil lubricated frames
must be filled before any rotation. Grease lubricated frames are charged at the factory.
For storage up to six months keep the unit indoors, coat machined surfaces, and turn the shaft two and a quarter turns
by hand every 30 days. For longer storage ask for bulletin ST-4.
4. Installation and Alignment
4.1 Foundation and grouting
1. Set the baseplate on shims at each anchor bolt with 3/4 to 1-1/2 in. for grout.
2. Level the machined pads within 0.002 in. per foot.
3. Grout with non-shrink grout. Allow to cure before tightening anchor bolts.
4. Connect piping after the grout has cured. Piping must line up with the nozzles without being forced.
4.2 Shaft alignment
Align with the driver shimmed under all feet and soft foot corrected to 0.002 in. or less. Final alignment is checked by
reverse dial indicator or laser with the piping connected and the pump full. The limits in Table 4-1 are the limits for the
pump. They apply whatever type of flexible coupling is fitted.
Table 4-1 Alignment limits at 1180 rpm
Size
Parallel offset, in.
Angular, in. per in. of coupling diameter
NCH 8, NCH 10
0.003
0.0005
NCH 12
0.004
0.0005
NCH 14
0.004
0.0007
4.3 Direction of rotation
Rotation of all NCH pumps is clockwise when viewed from the driver end, looking toward the pump. Check the
driver uncoupled before first start and after any work on the electrical supply. Running backwards can loosen the
impeller and will give greatly reduced head and flow.
4.4 Piping
Provide an isolating valve in the suction and discharge and a check valve between the pump and the discharge
isolating valve. Provide a casing vent and drain.
5. Stuffing Box and Seal Water
5.1 Box pressure
The impeller has back vanes which reduce pressure at the stuffing box. Maximum box pressure is taken as:
Pbox = Ps + 0.25 x (shutoff head / 2.31)
where Pbox and Ps are in psig, Ps is the highest suction pressure at the pump centerline, and shutoff head is in feet from
the certified curve at the highest operating speed.

--- page 4 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 4
5.2 Seal water requirement
Table 5-1 Seal water, NCH 12
Box code
Pressure above maximum box
pressure
Flow, gpm
Outside these limits
K Packing
5 to 15 psi
1.0 to 2.0
Below: grit enters the packing and scores the sleeve.
Above: packing is washed out and sleeve wear
increases.
M Double seal
20 to 30 psi
0.25 to 0.5
Below: pumped liquid enters between the faces and the
seal fails. Above: face load and heat increase.
S Single seal
10 to 20 psi
2.0 to 3.0
Below: solids pack around the seal.
Seal water must be clean and must be on before the pump starts and stay on whenever liquid is in the casing. This
applies to standby pumps as well as running pumps.
5.3 Packing
Five rings of 5/8 in. braided packing with a split lantern ring. Standard arrangement from the impeller side: three rings,
lantern ring, two rings. Stagger joints 90 degrees. Adjust the gland to give 40 to 60 drops per minute after a one-hour
run-in. Packing must leak.
Figure 5-1 Packing arrangement, box code K
5.4 Double mechanical seal
Cartridge type, tungsten carbide against silicon carbide on the pump side. Do not adjust. Remove the setting clips only
after the coupling is made up. Leakage to atmosphere should not be visible.
6. Operation
6.1 Before starting
1. Confirm alignment, rotation and guard.
2. Confirm lubrication as Section 8.
3. Open the suction valve and vent the casing.
4. Turn on seal water and confirm the pressure and flow of Table 5-1.
5. Turn the shaft by hand. It must turn freely.
6.2 Starting and stopping
1. Start the pump. On variable speed, ramp up in 10 to 30 seconds.
2. Confirm that the check valve opens and that flow is established within 60 seconds.
3. Check for unusual noise, vibration and bearing temperature.
4. To stop, ramp down and confirm the check valve closes. Leave seal water on.

--- page 5 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 5
6.3 Operating limits
Table 6-1 Limits for NCH 12
Item
Limit
Preferred operating flow
70 to 120 percent of best efficiency flow
Allowable operating flow
30 to 135 percent of best efficiency flow
Minimum continuous flow
30 percent of best efficiency flow
Maximum speed
1180 rpm
Maximum working pressure
100 psig
Vibration at bearing housing, alarm
0.20 in/s rms
Vibration at bearing housing, shutdown
0.35 in/s rms
Bearing housing temperature, maximum
190 °F
Starts per hour, pump
10
6.4 Variable speed
For a given impeller, flow varies directly with speed, head with the square of speed and brake horsepower with the cube
of speed. Best efficiency flow, and so minimum continuous flow, also varies directly with speed. The head of the system
does not change with pump speed. The lowest speed for an installation therefore depends on the static head and on
the certified curve of the pump, and is to be established by the user.
Table 5-1 and Table 6-1 apply at all speeds.
7. Performance Data
Figure 7-1 is the typical curve for clear water at 1180 rpm. The certified test curve furnished with the order governs for
an individual rotating assembly. Drivers are normally selected so that the maximum brake horsepower on the curve
does not exceed the driver rating.

--- page 6 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 6
Figure 7-1 Typical performance, NCH 12x12x17
8. Lubrication
8.1 Grease lubricated frames, code G
Use an NLGI No. 2 lithium complex EP grease with a base oil viscosity of 150 to 220 cSt at 40 °C. Do not mix greases
of different thickener types.
Table 8-1 Grease lubricated frames at 1180 rpm
Frame
Thrust bearing
Radial bearing
Grease, thrust / radial, oz
Interval, whichever comes first
08F
7311 pair
6311
1.0 / 0.6
3,000 h or 6 months
10F
7313 pair
6313
1.4 / 0.8
2,500 h or 6 months
12F
7315 pair
6315
1.9 / 1.1
2,000 h or 6 months
14F
7317 pair
6317
2.4 / 1.4
1,500 h or 4 months
The interval is for housing temperatures up to 160 °F. Halve the interval above 160 °F. Remove the relief plug, grease
slowly by hand gun with the pump running where this can be done from outside the guard, and replace the plug after 30
minutes.
8.2 Oil lubricated frames, code L
Oil capacity of the 12F frame is 2.6 US quarts. Use a premium rust and oxidation inhibited mineral oil of the grade in
Table 8-2. Set the constant level oiler so that the oil level is 3/8 in. below the bearing centerline.
Table 8-2 Oil grade
Sump temperature
ISO viscosity grade
Up to 160 °F
68
161 to 190 °F
100

--- page 7 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 7
Change the oil after the first 200 hours of a new or overhauled frame, then every 4,000 operating hours or 12 months,
whichever comes first. Check level and color weekly.
8.3 Coupling
Lubricate the coupling as directed by its manufacturer.
9. Scheduled Maintenance
Table 9-1 Maintenance schedule
Task
Interval
Applies to
Check noise, vibration, seal water pressure and flow
Weekly
All
Check packing leakage, adjust gland
Weekly
Box code K
Check seal for visible leakage
Weekly
Box codes M, S
Check oil level and color
Weekly
Frame code L
Change oil
Section 8.2
Frame code L
Grease bearings
Section 8.1
Frame code G
Check coupling alignment and anchor bolts
12 months, and after any removal of driver or
rotating assembly
All
Check wear ring clearance
24 months or 8,000 h, whichever comes first
All
Replace packing
12 months or as needed
Box code K
Turn standby pump by hand or run for 10 minutes
30 days idle
All
10. Disassembly and Reassembly
10.1 Removing the rotating assembly
1. Isolate and lock out all sources of energy and drain the casing.
2. Remove the coupling guard, grid and spacer.
3. Disconnect seal water and, on code L, drain the oil.
4. Support the rotating assembly. Remove the casing cover nuts.
5. Use the two jacking screws to start the stuffing box cover out of the casing. Withdraw straight back.
10.2 Wear rings
Measure casing ring bore and impeller ring outside diameter at two places 90 degrees apart. Clearance is the
difference. Table 10-1 depends on the materials of both rings.
Table 10-1 Wear ring diametral clearance, in.
Size
Either ring bronze: new
Renew at
Both rings stainless (D or H): new
Renew at
NCH 8
0.016
0.032
0.021
0.042
NCH 10
0.018
0.036
0.023
0.046
NCH 12
0.020
0.040
0.026
0.052
NCH 14
0.022
0.044
0.028
0.056
Tolerance on new clearance is plus 0.004, minus 0.000 in.
10.3 Reassembly
1. Fit a new casing gasket, dry.
2. Draw the stuffing box cover in evenly. Tighten casing cover nuts in a cross pattern in three passes.
3. Set impeller axial clearance to 0.030 in. with the frame adjusting screws.
4. Turn the shaft by hand, then restore services.

--- page 8 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 8
Table 10-2 Tightening torque, ft-lb
Joint
Thread
Hardware code 5, oiled
Hardware code 8, nickel
anti-seize
Casing cover, NCH 8 and 10
5/8-11
115
62
Casing cover, NCH 12 and 14
3/4-10
200
105
Handhole cover, all sizes
5/8-11
90
62
Impeller bolt, NCH 12 (all codes, threadlocker)
1-8
250
250
11. Troubleshooting
Symptom
Possible cause
Action
No flow or low flow
Pump not primed; speed too low; head higher than
rated; wrong rotation; impeller clogged; worn rings
Vent; check speed and head; check rotation; clear
through handhole; measure rings
Driver overloaded
Head lower than rated; speed too high; liquid too
dense; impeller rubbing; packing too tight
Check operating point against the certified curve;
check clearances; slacken gland
Short packing life
Seal water pressure wrong; sleeve worn; misalignment
Check Table 5-1; renew sleeve; realign
Seal failure
Barrier pressure lost or low; dry running
Check Table 5-1
Bearing hot
Too much grease; oil level wrong; misalignment; wrong
lubricant
Section 8; realign
Vibration
Operation outside allowable flow; cavitation;
misalignment; clogged impeller
Table 6-1; check suction; realign; clear impeller
12. Parts List, NCH 12
Items marked R are recommended spares. Quantities are per pump.
Item
Part
Code
Part number
Qty
R
101
Impeller, 15.00 in., with ring
150-A
12NC-101-150A
1
101
Impeller, 16.00 in., with ring
160-A
12NC-101-160A
1
101
Impeller, 17.00 in., with ring
170-H
12NC-101-170H
1
103
Casing wear ring, bronze
A
12NC-103-A
1
R
103
Casing wear ring, 316
D
12NC-103-D
1
R
104
Impeller wear ring, bronze
A
12NC-104-A
1
R
104
Impeller wear ring, 420 hardened
H
12NC-104-H
1
R
107
Casing gasket
All
12NC-107
1
R
109
Handhole cover gasket, 1/8 in.
All
12NC-109
1
R
112
Casing cover stud and nut set
5
12NC-112-5
1
112
Casing cover stud and nut set
8
12NC-112-8
1
120
Shaft
K
12NC-120-K
1
120
Shaft
M, S
12NC-120-M
1
122
Shaft sleeve, hard coated
K
12NC-122-K
1
R
124
Packing set, 5 rings
K
12NC-124-K
1
R
125
Lantern ring, split
K
12NC-125-K
1
R
130
Double cartridge seal
M
12NC-130-M
1
R
131
Single seal
S
12NC-131-S
1
R
140
Bearing set, 7315 pair and 6315
G, L
12NC-140
1
R
142
Grease seal set
G
12NC-142-G
1
R
142
Bearing isolator set
L
12NC-142-L
1
R
145
Constant level oiler
L
12NC-145-L
1
R

--- page 9 of 9 ---
HALLAM-VOSS PUMP COMPANY    NCH Series Non-Clog Pumps
Manual NCH-IOM  Rev 7  March 2019
Page 9
Item
Part
Code
Part number
Qty
R
150
Stuffing box cover
K
12NC-150-K
1
150
Stuffing box cover
M, S
12NC-150-M
1
```

## 03\_HallamVoss\_Order\_40-7718\_Data\_and\_Bulletins.pdf

[Open the file](inputs/03_HallamVoss_Order_40-7718_Data_and_Bulletins.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
HALLAM-VOSS PUMP COMPANY    Order 40-7718
Customer data package 40-7718   Reissued with bulletins 14 July 2026
Page 1
Customer Data Package
Customer: Eastern Branch Water Authority, Washington, DC
Project: Carrollsburg Pumping Station, raw sewage pumps
Customer purchase order: EBWA-19-30442
Shipped: 11 October 2019
Reissued 14 July 2026 at customer request with all bulletins that apply to the order. Contact: Patrick Rodriguez,
Customer Data.
A. Order data as shipped
Item
Customer
tag
Pump serial no.
Casing code
Rotating assembly
no.
Rotating assembly
code
Driver
1
P-1
40-7718-1
C-A5
R-5233
150-A-K-G
125 hp
2
P-2
40-7718-2
C-A5
R-5234
150-A-K-G
125 hp
3
P-3
40-7718-3
C-D8
R-5236
170-H-M-L
150 hp
4
P-4
40-7718-4
C-D8
R-5241
170-H-M-L
150 hp
Size NCH 12x12x17, four units. Speed 1180 rpm. Drivers by others. Couplings Dray & Fell size 110 grid, furnished with
pumps. Rated points: items 1 and 2, 4,300 gpm at 72 ft; items 3 and 4, 4,800 gpm at 92 ft.
B. Certified performance tests
Tested at the Lima works on clear water to ANSI/HI 14.6 grade 1U. Results corrected to 1180 rpm and specific gravity
1.0.
Rotating assembly R-5233, impeller 15.00 in., tested 3 Sept 2019, best efficiency flow 4,300 gpm
Flow, gpm
0
1,000
2,000
3,000
4,000
4,300
5,000
5,500
Head, ft
106.0
104.2
98.6
89.4
76.6
72.0
60.0
50.3
Efficiency, %
-
40.1
57.2
71.7
78.1
78.5
77.0
74.1
Brake hp
44
66
87
95
99
100
98
94
Rotating assembly R-5234, impeller 15.00 in., tested 3 Sept 2019, best efficiency flow 4,300 gpm
Flow, gpm
0
1,000
2,000
3,000
4,000
4,300
5,000
5,500
Head, ft
105.6
103.8
98.2
89.0
76.2
71.6
59.6
49.9
Efficiency, %
-
40.0
56.9
71.4
77.8
78.2
76.7
73.8
Brake hp
44
66
87
94
99
99
98
94
Rotating assembly R-5236, impeller 17.00 in., tested 5 Sept 2019, best efficiency flow 4,800 gpm
Flow, gpm
0
1,000
2,000
3,000
4,000
4,800
5,000
5,500
6,000
6,400
Head, ft
136.4
134.5
128.8
119.2
105.8
92.4
88.7
78.6
67.6
58.2
Efficiency, %
-
35.6
53.5
68.4
76.9
79.0
78.9
77.8
75.4
72.7
Brake hp
69
95
122
132
139
142
142
140
136
129
Rotating assembly R-5241, impeller 17.00 in., tested 12 Sept 2019, best efficiency flow 4,800 gpm
Flow, gpm
0
1,000
2,000
3,000
4,000
4,800
5,000
5,500
6,000
6,400
Head, ft
135.8
133.9
128.2
118.7
105.4
92.0
88.3
78.3
67.4
58.0
Efficiency, %
-
35.5
53.3
68.3
76.7
78.8
78.7
77.6
75.3
72.5
Brake hp
69
95
121
132
139
142
142
140
136
129

--- page 2 of 2 ---
HALLAM-VOSS PUMP COMPANY    Order 40-7718
Customer data package 40-7718   Reissued with bulletins 14 July 2026
Page 2
D. Service Bulletins
Section C, shop drawings, is not reissued. The bulletins below are complete.
Bulletin SB-NC-31, 22 June 2021
Subject
Oil level, 12F frames with constant level oiler
Applies to
Rotating assemblies R-5236 through R-5240
These frames were built with a deeper sump casting. With the oil level at 3/8 in. below the bearing centerline the rolling
elements are fully covered at speed, and the oil foams and runs hot.
Action
•
Set the oiler so that the level is 9/16 in. below the bearing centerline. This replaces the dimension in Manual
NCH-IOM, Section 8.2, for the frames listed. Capacity becomes 2.3 US quarts.
•
Mark the frame with the new level.
Bulletin SB-NC-34, 8 February 2023
Subject
Packing arrangement, box code K
Applies to
Rotating assemblies R-5221 through R-5235, box code K
The seal water port in these stuffing box covers is drilled one half ring nearer the impeller than shown in Manual
NCH-IOM, Figure 5-1. With the standard arrangement the lantern ring partly covers the port.
Action
•
At the next repacking, arrange from the impeller side: two rings, lantern ring, three rings.
•
Packing set and lantern ring part numbers do not change.
Bulletin SB-NC-36, 30 October 2024
Subject
Handhole cover bolting
Applies to
Pumps with serial numbers 40-7702-1 through 40-7718-2
Handhole cover flanges on these casings are thinner than later production. Cracks at the bolt holes have been reported
where covers were tightened to the torque in Manual NCH-IOM, Table 10-2.
Action
•
Tighten handhole cover bolts to 65 ft-lb, oiled. Use a new gasket each time, part 12NC-109.
•
Inspect the flange for cracks by dye penetrant at the next removal of the cover.
Status of other bulletins. SB-NC-29, SB-NC-32, SB-NC-33 and SB-NC-35 apply to NCH 8, NCH 10 and vertical units
only.
```

## 04\_Corbin\_Motor\_Instructions\_and\_Data.pdf

[Open the file](inputs/04_Corbin_Motor_Instructions_and_Data.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
CORBIN ELECTRIC MOTOR CORP.
Instructions CE-400, Rev M, and certified data for order 88213
Page 1
Instructions CE-400: Severe Duty Horizontal Motors, Frames 324T to 449T
1. Scope
These instructions cover totally enclosed fan cooled (TEFC) three phase motors. Certified data sheets for the motors on
the order are at the back.
2. Safety
WARNING  Hazardous voltage. Disconnect and lock out all power before working on this motor or connected
equipment. Only qualified persons may work on it.
CAUTION  Surface temperatures may exceed 180 °F in normal operation.
3. Installation
Mount on a rigid, level base. Keep at least 6 in. clear behind the fan cover. Open the lowest drain plug. Align within the
limits given by the driven machine manufacturer.
Rotation. Standard rotation with lines L1, L2, L3 on leads T1, T2, T3 is counterclockwise facing the end opposite the
drive. Fans on frames 324T to 449T are bidirectional. To reverse, interchange any two line leads.
Connection. 460 V, single voltage, six leads. Tighten terminal box lugs to the torque on the lug.
4. Operation on adjustable frequency drives
Motors with option V1 are suitable for use with pulse width modulated drives. See the data sheet for the speed range.
Carrier frequency 2 to 5 kHz. Lead length between drive and motor should not exceed 250 ft without a filter.
5. Options
Table 1 Option codes used on data sheets
Code
Option
B7
Insulated bearing, opposite drive end
G2
Shaft grounding ring, drive end
H1
Space heaters, 115 V, single phase
R6
Winding RTDs, 100 ohm platinum, two per phase
V1
Inverter duty insulation
S4
Severe duty paint and seals
6. Lubrication
Bearings are greased at the factory with Corbin Blue, a polyurea thickened NLGI No. 2 grease, base oil viscosity 115
cSt at 40 °C. Equivalent polyurea greases for electric motor service may be used.
Table 2 Regreasing interval, operating hours, standard conditions
Frame
1800 rpm
1200 rpm
900 rpm
324T to 326T
7,400
9,800
12,000
364T to 365T
5,600
8,400
10,400
404T to 449T
3,900
7,400
9,400

--- page 2 of 3 ---
CORBIN ELECTRIC MOTOR CORP.
Instructions CE-400, Rev M, and certified data for order 88213
Page 2
Table 3 Service conditions
Condition
Description
Multiply interval by
Standard
Clean, dry, ambient up to 104 °F
1.0
Severe
Damp or washdown areas, moderate dirt, corrosive gas in traces, or ambient 105
to 122 °F
0.5
Extreme
Heavy dirt or abrasive dust, shock or continuous vibration, or ambient above 122
°F
0.1
The interval must not exceed 12 months whatever the operating hours.
Table 4 Amount of grease to add
Frame
Drive end, oz
Opposite end, oz
324T to 326T
0.6
0.6
364T to 365T
0.8
0.8
404T to 449T
1.6
1.1
1. Clean the fittings. Remove the drain plugs.
2. Add the amount in Table 4 by hand gun. Run the motor for one hour.
3. Replace the drain plugs.
Excess grease or pressure can damage the bearing seals and force grease into the winding.
7. Inspection
•
Every 12 months: insulation resistance to ground, terminal tightness, drain plugs clear, fan cover clean, space heater
operation.
•
Alarm setting for winding RTDs: 300 °F (149 °C). Shutdown setting: 320 °F (160 °C).

--- page 3 of 3 ---
CORBIN ELECTRIC MOTOR CORP.
Instructions CE-400, Rev M, and certified data for order 88213
Page 3
Certified Data Sheets, Order 88213
Customer: Eastern Branch Water Authority. Station: Carrollsburg. Shipped August 2019.
P-1 and P-2 motors
Item
Value
Serial number
88213-01 (P-1), 88213-02 (P-2)
Output
125 hp
Frame and enclosure
444T, TEFC
Supply
460 V, 3 phase, 60 Hz
Full load speed
1185 rpm
Full load current
145 A
Service factor
1.15
Efficiency / power factor, full load
95.0 % / 0.85
Insulation / temperature rise
Class F / Class B at 1.0 service factor
Design ambient
104 °F (40 °C)
Speed range on drive
Variable torque 6 to 60 Hz; constant torque 15 to 60 Hz
Bearing, drive end
6319 M/C3
Bearing, opposite drive end
6316 M/C3 INS
Options
B7, G2, H1, R6, V1, S4
Space heaters
115 V, 1 phase, 250 W, leads H1 and H2
P-3 and P-4 motors
Item
Value
Serial number
88213-03 (P-3), 88213-04 (P-4)
Output
150 hp
Frame and enclosure
445T, TEFC
Supply
460 V, 3 phase, 60 Hz
Full load speed
1185 rpm
Full load current
171 A
Service factor
1.15
Efficiency / power factor, full load
95.4 % / 0.86
Insulation / temperature rise
Class F / Class B at 1.0 service factor
Design ambient
104 °F (40 °C)
Speed range on drive
Variable torque 6 to 60 Hz; constant torque 15 to 60 Hz
Bearing, drive end
6319 M/C3
Bearing, opposite drive end
6316 M/C3 INS
Options
B7, G2, H1, R6, V1, S4
Space heaters
115 V, 1 phase, 250 W, leads H1 and H2
```

## 05\_Weyland\_W3N\_Motor\_Data.pdf

[Open the file](inputs/05_Weyland_W3N_Motor_Data.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
WEYLAND  W3N Low Noise Motors
Doc. W3N-445-EN, issue 04/2025, with data sheet for works order 2503318
Page 1
W3N Low Noise Squirrel Cage Motor: Data Sheet
Customer: Eastern Branch Water Authority, Washington, DC. Duty: replacement motor, Carrollsburg P-4. Contact:
Gabriel Ramirez, Technical Documentation.
Item
Value
Type
W3N 445T-6, foot mounted, dimensions to NEMA MG 1
Works order / serial number
2503318 / W25-7740
Output
150 hp (112 kW)
Supply
460 V, 3 ph, 60 Hz, converter operation
Rated speed
1186 rpm
Rated current
169 A
Service factor
1.0
Degree of protection / cooling
IP55 / IC411
Insulation / utilization
Class F / Class B
Speed range on converter
Quadratic torque 10 to 60 Hz
Bearing D-end / N-end
6319 C3 / 6319 C3 insulated
Shaft grounding
Ring, D-end
Fan
Low noise, one direction
Direction of rotation
Clockwise, facing D-end
Anti-condensation heater
115 V, 1 ph, 200 W, terminals HE1 and HE2
Winding monitoring
Pt100, two per phase
Sound pressure, 1 m
68 dB(A)
Terms
D-end: the end with the shaft extension. N-end: the fan end. Directions are to IEC 60034-8.
Cooling
The fan of the low noise series has curved blades. Cooling air flow is guaranteed only for the direction of rotation on
the data sheet. Fans for the opposite direction, and bidirectional fans (sound level plus 6 dB), are available as parts.
The fan is keyed to the shaft and can be changed on site after the fan cover is removed.
Free space behind the fan cover: 120 mm minimum.
Temperature settings
Winding, alarm 145 °C, shutdown 155 °C. Bearing, alarm 105 °C, shutdown 115 °C.
Bearing lubrication
First filling: lithium complex grease, NLGI 2, base oil viscosity 150 to 220 cSt at 40 °C. Regrease with the same type.
Size
1800 rpm
1200 rpm
900 rpm
Quantity per bearing
365T
4,000 h
7,000 h
9,000 h
30 g (1.1 oz)
405T
3,000 h
6,500 h
8,500 h
38 g (1.3 oz)
445T
2,500 h
6,000 h
8,000 h
45 g (1.6 oz)
The intervals are valid up to a bearing temperature of 80 °C measured at the housing. For each full 15 °C above 80
°C the interval is halved. The interval must not exceed 24 months. Damp locations need no correction with IP55.
Safety
WARNING  Dangerous voltage. Isolate the motor and all auxiliary circuits, secure against reclosing, and verify
absence of voltage before opening the terminal box.

--- page 2 of 2 ---
WEYLAND  W3N Low Noise Motors
Doc. W3N-445-EN, issue 04/2025, with data sheet for works order 2503318
Page 2
Connection
Phase sequence L1, L2, L3 on U1, V1, W1 gives clockwise rotation facing D-end. Two phases interchanged gives
counterclockwise rotation.
```

## 06\_Arden\_VX6\_Drive\_Manual\_Extract.pdf

[Open the file](inputs/06_Arden_VX6_Drive_Manual_Extract.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ARDEN DRIVES  VX6 Wall and Cabinet Drives
User manual VX6-UM-011 Rev F, extract: chapters 1, 2, 5 and 8
Page 1
Chapter 1. Safety
DANGER  Capacitors in the DC link stay charged after input power is removed. Open and lock the input disconnect,
wait the time in Table 1-1, then measure between DC+ and DC-. The voltage must be below 50 V before work
starts.
Table 1-1 Waiting time after input power is removed
Frame size
Waiting time, minutes
E1, E2
3
E3, E4
5
E5
10
E6
15
E7, E8
20
Pressing STOP, or opening the enable input, stops the motor. It does not isolate the motor or the drive from the supply.
Chapter 2. Ratings and Identification
Table 2-1 Ratings, 480 V class
Catalog number
Frame
Variable torque: hp
A
Constant torque: hp
A
VX6-4-125
E4
100
124
75
96
VX6-4-156
E5
125
156
100
124
VX6-4-180
E5
150
180
125
156
VX6-4-240
E6
200
240
150
180
VX6-4-302
E6
250
302
200
240
Overload capacity is 110 percent for one minute in ten (variable torque) and 150 percent for one minute in ten (constant
torque).
Option X2, control power transformer: supplies 115 V single phase, 500 VA, from the load side of the input disconnect
for customer use, for example a motor space heater energized when the motor is stopped.
Chapter 5. Parameters
Table 5-1 Parameters commonly set at start-up
No.
Name
Range
Factory setting
Note
1-01
Motor rated voltage, V
200 to 500
460
1-02
Motor rated current, A
0.2 to 2 x I rated
Drive rating
From motor nameplate
1-03
Motor rated power, hp
Drive rating
From motor nameplate
1-04
Motor rated speed, rpm
1750
From motor nameplate
1-10
Motor overload current, A
0.2 to 2 x I rated
Value of 1-02
Electronic thermal overload
2-01
Minimum frequency, Hz
0 to 60
20
Set for the driven load
2-02
Maximum frequency, Hz
20 to 400
60
Set for the driven load
2-05
Acceleration time, s
1 to 600
20
2-06
Deceleration time, s
1 to 600
20
2-11
Output phase order
UVW / UWV
UVW
UWV reverses the motor
3-04
Carrier frequency, kHz
2 to 8
4
4-02
Auto restart after power loss
Off / On
Off
The overload function follows a class 10 curve. With variable torque selected it lowers the trip level at low speed to
allow for reduced cooling.

--- page 2 of 2 ---
ARDEN DRIVES  VX6 Wall and Cabinet Drives
User manual VX6-UM-011 Rev F, extract: chapters 1, 2, 5 and 8
Page 2
Chapter 8. Maintenance
Task
Interval
Clean or replace cabinet air filters
3 months
Check heat sink temperature and cooling fan noise
6 months
Tighten power terminals
12 months
Replace heat sink cooling fan
5 years
Replace DC link capacitors
10 years
```

## 07\_DrayFell\_Grid\_Coupling\_Catalog.pdf

[Open the file](inputs/07_DrayFell_Grid_Coupling_Catalog.pdf) · PDF, 4 KB

```
DRAY & FELL  Tapered Grid Couplings
Catalog 410, 2018 printing, pages 14 to 16
Page 1
Horizontal Split Cover and Spacer Types
Tapered grid couplings absorb shock and torsional vibration and accept parallel, angular and axial misalignment.
Select by torque and service factor. Pumps, centrifugal, variable speed: service factor 1.25.
Table 4 Ratings and dimensions
Size
Torque rating,
lb-in
Maximum bore,
in.
Maximum speed,
rpm
Grease, oz
Cover bolts, ft-lb
1070T
8,800
2.50
4,125
2.0
17
1080T
18,150
3.00
3,600
3.0
17
1090T
33,000
3.50
3,600
4.0
17
1100T (Size 100)
55,700
4.00
2,440
7.0
26
1110T (Size 110)
82,500
4.50
2,250
9.0
26
1120T
121,000
5.00
2,025
11.0
54
Table 6 Misalignment capacity of the coupling, in.
Size
Parallel offset,
installed
Parallel offset,
operating
Angular, installed (gap
difference)
Hub gap, normal
1070T to 1090T
0.008
0.016
0.010
0.125
1100T to 1120T
0.008
0.022
0.014
0.188
Lubrication
Pack the spaces between and around the grid with as much grease as possible and wipe off flush, then fit the covers
and fill through the fittings until grease appears at the opposite hole. The lubricant must stay in place under
centrifugal force. Use a coupling grease that meets one of the types below.
ANSI/AGMA grease type
Regreasing interval
CG-1, NLGI 1
6 months
CG-2, NLGI 0 or 1, high base oil viscosity
12 months
CG-3, resistant to centrifugal separation
36 months
General purpose and bearing greases do not meet these types. After 12 months service with an unapproved grease,
open the covers, clean and repack.
Check alignment when regreasing and whenever connected equipment has been moved.
```

## 08\_Carrollsburg\_Drawings\_M101\_M601\_E601.pdf

[Open the file](inputs/08_Carrollsburg_Drawings_M101_M601_E601.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
SECTION A-A   WET WELL AND DRY PIT
Elevations in feet. Not to scale.
WET WELL
DRY PIT
HIGH WATER LEVEL  EL 10.0
LOW WATER LEVEL  EL 4.0
SV-n01
P-n
MOTOR
CV-n02
DP-n03
24 IN. STATION HEADER
CL EL -4.0
30 IN. FORCE MAIN TO OUTFALL
FREE DISCHARGE  EL 62.0
(break in vertical scale)
PLAN   TYPICAL PUMP SET
PUMP
FRAME
MOTOR
CPLG
SUCTION
VIEW B, FROM DRIVER END
VIEW B: PUMP ROTATION CLOCKWISE
BASEPLATE
STATION HYDRAULIC DATA
STATION FLOW, GPM
TDH AT LOW LEVEL, FT
TDH AT HIGH LEVEL, FT
0
58.0
52.0
2,000
59.0
53.0
4,000
62.0
56.0
6,000
67.0
61.0
8,000
74.0
68.0
10,000
83.0
77.0
12,000
94.0
88.0
14,000
107.0
101.0
16,000
122.0
116.0
Flow is the total of all pumps running.
Losses in pump suction and discharge branches are included.
Suction loss is neglected in gauge pressure calculations.
One foot of water = 1/2.31 psi.
NOTES
1. Valve tags: replace n with the unit number 1 to 4.
2. All sets are identical in plan. Casings P-1 to P-4 are to
    Hallam-Voss certified outline HV-7718-1.
3. Dry pit is ventilated, 12 air changes per hour.
4. Pump bays are numbered 1 to 4 from the stair.
EASTERN BRANCH WATER AUTHORITY, WASHINGTON, DC
PUMP ARRANGEMENT AND HYDRAULIC DATA
DWG CPS-M-101    REV 1    14 FEB 2020    SHEET 1 OF 3

--- page 2 of 3 ---
P&ID   RAW SEWAGE PUMPS, SEAL WATER AND FLUSHING WATER
TO FORCE MAIN  >
24 IN. STATION HEADER
WET WELL SUCTION
SV-101
P-1
DP-103
CV-102
DR-104
SUMP
VT-106
ATM
FI
SW-111
SEAL
SV-201
P-2
DP-203
CV-202
DR-204
SUMP
VT-206
ATM
FI
SW-211
SEAL
SV-301
P-3
DP-303
CV-302
DR-304
SUMP
VT-306
ATM
FI
SW-311
SEAL
FV-305
SV-401
P-4
DP-403
CV-402
DR-404
SUMP
VT-406
ATM
FI
SW-411
SEAL
FV-405
XT-12
N.O.
XT-34
N.O.
PRV-501
SET 28 PSIG
PRV-502
SET 45 PSIG
SEAL WATER FROM BREAK TANK AND BOOSTER SET, 90 PSIG
NON-POTABLE PLANT WATER, 85 PSIG, CASING FLUSH
LEGEND
Isolating valve (plug or gate)
Check valve
Pressure reducing valve
FI
Flow indicator with needle valve
N.O.  normally open
N.C.  normally closed
Valves are N.O. unless service
requires otherwise.
DR, VT and FV valves are N.C.
Lines cross without connection
unless shown at a corner or end.
NOTES
1. Seal water PRV settings by Engineering, start-up report of 12 March 2020.
2. XT-12 and XT-34 allow one branch valve or strainer to be serviced with both pumps in service.
3. DR valves drain to the dry pit sump. VT valves vent at 4 ft above floor.
EASTERN BRANCH WATER AUTHORITY, WASHINGTON, DC
P&ID RAW SEWAGE PUMPS
DWG CPS-M-601    REV 3    06 MAY 2022    SHEET 2 OF 3

--- page 3 of 3 ---
ONE-LINE DIAGRAM   RAW SEWAGE PUMPS
SWBD-1  BUS A   480 V, 3 PH, 60 HZ
SWBD-1  BUS B   480 V, 3 PH, 60 HZ
TIE, N.O.
CB-A1
400 A
VFD-1
VX6-4-180, E5
INPUT DISC. SWITCH
TB2: 120 VAC I/O
M-1
125 HP
SH
OPTION X2
115 V
CB-A3
400 A
VFD-2
VX6-4-180, E5
INPUT DISC. SWITCH
TB2: 120 VAC I/O
M-2
125 HP
SH
OPTION X2
115 V
CB-B1
400 A
VFD-3
VX6-4-240, E6
INPUT DISC. SWITCH
TB2: 120 VAC I/O
M-3
150 HP
SH
CB-B3
400 A
VFD-4
VX6-4-240, E6
INPUT DISC. SWITCH
TB2: 120 VAC I/O
M-4
150 HP
SH
LCP-1
PUMP CONTROL PANEL
UPS-1, 120 VAC
DISCRETE I/O, 120 VAC, LCP-1 TO EACH VFD TB2 (RUN COMMAND, FAULT, AUTO)
LP-2
120/208 V LIGHTING PANEL, MCC ROOM
PANEL SCHEDULES (PART)
CKT
LP-1, STAIR LOBBY
A
1
LIGHTS, DRY PIT LOWER
20
3
LIGHTS, DRY PIT UPPER
20
5
RECEPTACLES, GFCI
20
7
SUMP PUMP ALARM
15
9
SPARE
20
11
SPARE
20
CKT
LP-2, MCC ROOM
A
10
LIGHTS, MCC ROOM
20
12
RECEPTACLES
20
14
SPACE HEATER, M-3
15
16
SPACE HEATER, M-4
15
18
SPARE
20
NOTES
1. SH = motor space heater, energized when the motor is stopped.
2. VFD input disconnect switch is inside the drive cabinet, upstream of the option X2 transformer.
3. Power wiring to motors: 3-1/C 250 kcmil in 3 in. RGS (M-1, M-2), 3-1/C 350 kcmil in 3 in. RGS (M-3, M-4).
4. Drives are arranged with no bypass starter.
EASTERN BRANCH WATER AUTHORITY, WASHINGTON, DC
ONE-LINE AND PANEL SCHEDULES
DWG CPS-E-601    REV 2    21 JAN 2020    SHEET 3 OF 3
```

## 09\_Carrollsburg\_Field\_Survey\_2026-09.xlsx

[Open the file](inputs/09_Carrollsburg_Field_Survey_2026-09.xlsx) · Excel workbook, 11 KB

**Sheet: Nameplates**

| Carrollsburg Pumping Station: field survey of raw sewage pumping units |   |   |   |   |
|---|---|---|---|---|
| Survey dates 22 to 24 September 2026. By Terry Cruz, Mechanic II. Electrical items with Ashley Green. |   |   |   |   |
| Item | P-1 | P-2 | P-3 | P-4 |
| Casing nameplate: serial no. | 40-7718-1 | 40-7718-2 | 40-7718-3 | 40-7718-4 |
| Casing nameplate: size | 12x12x17 | 12x12x17 | 12x12x17 | 12x12x17 |
| Casing nameplate: casing code | C-A5 | C-A5 | C-D8 | C-D8 |
| Casing nameplate: impeller dia. | 15.00 | 15.00 | 17.00 | 17.00 |
| Casing nameplate: rated gpm / ft | 4300 / 72 | 4300 / 72 | 4800 / 92 | 4800 / 92 |
| Bearing frame brass tag | R-5233 | R-5236 | R-5234 | R-5241 |
| Motor maker | Corbin | Corbin | Corbin | Weyland |
| Motor serial no. | 88213-01 | 88213-02 | 88213-03 | W25-7740 |
| Motor hp / frame | 125 / 444T | 125 / 444T | 150 / 445T | 150 / 445T |
| Motor volts / amps | 460 / 145 | 460 / 145 | 460 / 171 | 460 / 169 |
| Motor service factor | 1.15 | 1.15 | 1.15 | 1.0 |
| Motor rotation arrow | None | None | None | On fan cover, behind paint, not readable |
| Drive catalog no. | VX6-4-180 | VX6-4-180 | VX6-4-240 | VX6-4-240 |
| Coupling | Dray &amp; Fell 110 grid | Dray &amp; Fell 110 grid | Dray &amp; Fell 110 grid | Dray &amp; Fell 110 grid |
| Casing cover nuts | Zinc plated | Zinc plated | Stainless | Stainless |

**Sheet: Readings**

| Readings at steady state |   |   |   |   |
|---|---|---|---|---|
| One unit running at a time, two hours at 60 Hz before readings. Gauges corrected to pump centerline. |   |   |   |   |
| Reading | P-1 | P-2 | P-3 | P-4 |
| Date and time | 2026-09-22 10:40 | 2026-09-22 14:15 | 2026-09-23 09:50 | 2026-09-23 13:30 |
| Wet well level, ft el. | 6 | 6 | 6 | 6 |
| Speed, Hz | 60 | 60 | 60 | 60 |
| Suction gauge, psig | 4.3 | 4.3 | 4.3 | 4.3 |
| Discharge gauge, psig | 31.2 | 32.6 | 31.1 | 32.6 |
| Flow meter, gpm | 4890 | 6100 | 4870 | 6090 |
| Drive output, A | 120 | 154 | 124 | 156 |
| Seal water at box, psig | 28 | 28 | 45 | 45 |
| Seal water flow indicator, gpm | 1.4 | 0.1 | 3.6 | 0.4 |
| Frame housing or sump temperature, F | 138 | 157 | 131 | 146 |
| Motor winding, hottest RTD, C | 98 | 137 | 79 | 147 |
| Motor bearing housing, drive end, C | 64 | 73 | 57 | 97 |
| Motor bearing housing, opposite end, C | 61 | 70 | 55 | 96 |
| Vibration, pump bearing housing, in/s rms | 0.07 | 0.11 | 0.09 | 0.08 |
| Pump rotation, seen from motor fan end | Clockwise | Clockwise | Clockwise | Clockwise |
| Dry pit air, F | 88 | 88 | 87 | 88 |

**Sheet: Drive settings**

| Drive settings read from keypads, 24 September 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Parameter | Name | VFD-1 | VFD-2 | VFD-3 | VFD-4 |
| 1-01 | Motor rated voltage, V | 460 | 460 | 460 | 460 |
| 1-02 | Motor rated current, A | 145 | 145 | 171 | 169 |
| 1-03 | Motor rated power, hp | 125 | 125 | 150 | 150 |
| 1-04 | Motor rated speed, rpm | 1185 | 1185 | 1185 | 1186 |
| 1-10 | Motor overload current, A | 145 | 166 | 171 | 169 |
| 2-01 | Minimum frequency, Hz | 46 | 46 | 40 | 40 |
| 2-02 | Maximum frequency, Hz | 60 | 60 | 60 | 60 |
| 2-05 | Acceleration time, s | 20 | 20 | 20 | 20 |
| 2-06 | Deceleration time, s | 25 | 25 | 25 | 25 |
| 2-11 | Output phase order | UWV | UWV | UWV | UWV |
| 3-04 | Carrier frequency, kHz | 4 | 4 | 4 | 4 |
| 4-02 | Auto restart | Off | Off | Off | Off |
|   | Load type selected | Variable torque | Variable torque | Variable torque | Variable torque |
|   | Last change in drive log | 2020-03-12 | 2026-04-14 | 2020-03-12 | 2025-08-21 |

**Sheet: Electrical feeds**

| Electrical feeds traced 24 September 2026 |   |   |   |   |
|---|---|---|---|---|
| Unit | Drive fed from | Motor space heater fed from | As found | Other |
| P-1 | SWBD-1 CB-A1 | VFD-1 option X2 | As drawing E-601 | 120 VAC from LCP-1 at TB2 |
| P-2 | SWBD-1 CB-A3 | LP-1 circuit 9 | X2 leads coiled and taped in drive. New cable from LP-1, tag dated 26 March 2026 | 120 VAC from LCP-1 at TB2 |
| P-3 | SWBD-1 CB-B1 | LP-2 circuit 14 | As drawing E-601 | 120 VAC from LCP-1 at TB2 |
| P-4 | SWBD-1 CB-B3 | LP-2 circuit 16 | As drawing E-601, heater leads joined to HE1 and HE2 | 120 VAC from LCP-1 at TB2 |

**Sheet: Notes**

| Field notes |   |   |   |
|---|---|---|---|
| No. | Unit | Note | From |
| 1 | All | Dry pit is damp. Floor and baseplates hosed down weekly. Gas monitor log shows traces of hydrogen sulfide, 1 to 3 ppm. | T. Cruz |
| 2 | All | One grease gun is used for every grease point, loaded with L-01. Same practice since early 2021. | N. Payne |
| 3 | P-1 | Coupling cover opened. Grid packed with red grease. No wear. | T. Cruz |
| 4 | P-1, P-3 | Motor grease drain plugs opened. Grease at plug is dark red, soft. | T. Cruz |
| 5 | P-2 | Constant level oiler bottle three quarters full. Level scribed on frame at 3/8. | T. Cruz |
| 6 | P-2 | Motor overload current raised from 145 to 166 A on 14 April 2026 after four overload trips in wet weather. Basis: 145 x 1.15, motor nameplate service factor. | A. Green |
| 7 | P-2 | Motor has pipe plugs where the grease fittings were. | T. Cruz |
| 8 | P-3 | Packing runs a steady stream. Gland taken up twice since April. | T. Cruz |
| 9 | P-3 | Check valve chatters when the pump comes down to low speed. Some shifts keep this pump in hand at 50 Hz or more. | Station operators |
| 10 | P-4 | Corbin motor failed July 2025 (winding). Weyland motor installed August 2025. Rotation set at the drive keypad by uncoupled run, pump direction proved. | A. Green |
| 11 | All | XT-12 and XT-34 both open. All SW valves open. | T. Cruz |
| 12 | P-2, P-3 | Both pumps back in service 26 March 2026. Fitted by station crew. | N. Payne |

## 10\_SCADA\_Pump\_Daily\_Log\_FY26.csv

[Open the file](inputs/10_SCADA_Pump_Daily_Log_FY26.csv) · CSV table, 61 KB

| Date | Unit | RunHours | Starts | MinHz | AvgHz | MaxHz | MaxAmps | Flow\_MG | HoursFlowBelow500gpm |
|---|---|---|---|---|---|---|---|---|---|
| 2025-10-01 | P-1 | 15.3 | 5 | 46 | 53.7 | 58.4 | 116 | 3.41 | 0.0 |
| 2025-10-01 | P-2 | 10.1 | 6 | 46 | 55.6 | 60.0 | 120 | 2.46 | 0.0 |
| 2025-10-01 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-01 | P-4 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-02 | P-1 | 20.5 | 6 | 47.0 | 55.7 | 60.0 | 120 | 4.37 | 0.0 |
| 2025-10-02 | P-2 | 14.6 | 2 | 46 | 54.5 | 60.0 | 120 | 2.76 | 1.8 |
| 2025-10-02 | P-3 | 12.8 | 7 | 40 | 52.6 | 60.0 | 163 | 3.01 | 0.5 |
| 2025-10-02 | P-4 | 10.8 | 3 | 40 | 52.5 | 60.0 | 161 | 2.55 | 0.9 |
| 2025-10-03 | P-1 | 15.5 | 6 | 46 | 56.1 | 60.0 | 120 | 3.84 | 0.0 |
| 2025-10-03 | P-2 | 9.6 | 4 | 46 | 53.7 | 60.0 | 121 | 2.09 | 0.0 |
| 2025-10-03 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-03 | P-4 | 1.3 | 2 | 40 | 53.3 | 60.0 | 155 | 0.37 | 0.0 |
| 2025-10-04 | P-1 | 16.9 | 6 | 51.8 | 57.2 | 60.0 | 121 | 4.47 | 0.0 |
| 2025-10-04 | P-2 | 9.3 | 6 | 46 | 53.6 | 57.5 | 113 | 2.05 | 0.0 |
| 2025-10-04 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-04 | P-4 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-05 | P-1 | 16.5 | 7 | 46 | 55.2 | 60.0 | 120 | 3.92 | 0.0 |
| 2025-10-05 | P-2 | 10.4 | 6 | 46 | 54.5 | 60.0 | 120 | 2.36 | 0.0 |
| 2025-10-05 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-05 | P-4 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-06 | P-1 | 13.8 | 7 | 46 | 53.6 | 60.0 | 121 | 3.01 | 0.0 |
| 2025-10-06 | P-2 | 9.1 | 5 | 51.8 | 57.7 | 60.0 | 120 | 2.45 | 0.0 |
| 2025-10-06 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-06 | P-4 | 0.7 | 1 | 42.7 | 55.3 | 60.0 | 156 | 0.22 | 0.0 |
| 2025-10-07 | P-1 | 14.9 | 3 | 46 | 55.2 | 60.0 | 120 | 3.53 | 0.0 |
| 2025-10-07 | P-2 | 6.1 | 5 | 46 | 53.9 | 60.0 | 120 | 1.36 | 0.0 |
| 2025-10-07 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-07 | P-4 | 1.4 | 1 | 45.4 | 55.7 | 60.0 | 156 | 0.45 | 0.0 |
| 2025-10-08 | P-1 | 13.3 | 7 | 46 | 54.6 | 60.0 | 121 | 3.08 | 0.0 |
| 2025-10-08 | P-2 | 7.6 | 3 | 51.7 | 57.3 | 60.0 | 120 | 2.02 | 0.0 |
| 2025-10-08 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-08 | P-4 | 0.5 | 2 | 43.3 | 55.1 | 60.0 | 158 | 0.16 | 0.0 |
| 2025-10-09 | P-1 | 15.0 | 6 | 50.5 | 56.8 | 60.0 | 120 | 3.9 | 0.0 |
| 2025-10-09 | P-2 | 7.5 | 2 | 46 | 54.9 | 60.0 | 120 | 1.75 | 0.0 |
| 2025-10-09 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-09 | P-4 | 0 | 0 |   |   |   |   | 0 | 0 |
| 2025-10-10 | P-1 | 19.6 | 7 | 46 | 54.0 | 58.9 | 118 | 3.6 | 1.6 |
| 2025-10-10 | P-2 | 15.4 | 6 | 46 | 55.8 | 60.0 | 120 | 3.16 | 1.3 |
| 2025-10-10 | P-3 | 16.6 | 2 | 42.4 | 55.1 | 60.0 | 161 | 4.6 | 0.0 |
| 2025-10-10 | P-4 | 15.2 | 4 | 40 | 54.1 | 60.0 | 161 | 3.99 | 0.0 |
| 2025-10-11 | P-1 | 16.8 | 5 | 51.7 | 57.2 | 60.0 | 120 | 3.9 | 0.0 |
| 2025-10-11 | P-2 | 14.1 | 2 | 46 | 55.3 | 60.0 | 119 | 2.95 | 0.0 |
| 2025-10-11 | P-3 | 7.7 | 4 | 40 | 53.3 | 60.0 | 161 | 1.9 | 0.6 |
| 2025-10-11 | P-4 | 16.5 | 2 | 40 | 52.7 | 60.0 | 162 | 4.01 | 0.0 |
| 2025-10-12 | P-1 | 16.2 | 2 | 49.1 | 56.9 | 60.0 | 120 | 3.72 | 0.0 |
| 2025-10-12 | P-2 | 15.7 | 6 | 50.7 | 56.8 | 60.0 | 121 | 3.63 | 0.0 |
| 2025-10-12 | P-3 | 8.8 | 5 | 40 | 53.7 | 60.0 | 160 | 2.21 | 0.7 |
| 2025-10-12 | P-4 | 19.0 | 2 | 40 | 53.2 | 59.2 | 159 | 4.72 | 0.8 |
| 2025-10-13 | P-1 | 18.5 | 6 | 46 | 54.7 | 58.9 | 118 | 3.41 | 2.3 |
| 2025-10-13 | P-2 | 12.3 | 2 | 46 | 55.0 | 60.0 | 120 | 2.37 | 1.0 |
| 2025-10-13 | P-3 | 13.4 | 3 | 43.4 | 55.4 | 60.0 | 162 | 3.79 | 0.0 |
| 2025-10-13 | P-4 | 16.0 | 3 | 40 | 53.7 | 60.0 | 162 | 4.04 | 0.7 |
| 2025-10-14 | P-1 | 19.0 | 4 | 46 | 55.0 | 60.0 | 121 | 3.82 | 0.8 |
| 2025-10-14 | P-2 | 17.4 | 4 | 49.7 | 56.7 | 60.0 | 119 | 3.76 | 0.0 |
| 2025-10-14 | P-3 | 8.6 | 4 | 40 | 54.4 | 60.0 | 161 | 2.24 | 0.7 |
| 2025-10-14 | P-4 | 15.7 | 4 | 40 | 53.5 | 60.0 | 161 | 3.96 | 0.0 |
| 2025-10-15 | P-1 | 14.8 | 3 | 46 | 54.8 | 60.0 | 120 | 3.46 | 0.0 |
| 2025-10-15 | P-2 | 7.6 | 4 | 46 | 54.1 | 60.0 | 119 | 1.71 | 0.0 |
| 2025-10-15 | P-3 | 0 | 0 |   |   |   |   | 0 | 0 |

… (1,401 more rows in the original file)

## 11\_CRES\_Shop\_Report\_26-118.pdf

[Open the file](inputs/11_CRES_Shop_Report_26-118.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
CHESAPEAKE ROTATING EQUIPMENT SERVICES    Baltimore, Maryland
Shop report 26-118, 19 March 2026
Page 1
Shop Report 26-118
Customer
Eastern Branch Water Authority, Carrollsburg Pumping Station
Purchase order
EBWA-26-01873
Received
10 February 2026, two rotating assemblies and one motor
Returned
20 March 2026, EBWA truck
Prepared by
Marcus Guerrero, Shop Manager
1. Scope
Disassemble, clean, inspect and overhaul two Hallam-Voss 12F rotating assemblies. Replace bearings in one Corbin 125
hp motor. Assemblies are identified below by the brass tag on the bearing frame. Removal and installation by owner.
2. Rotating assembly R-5234
Item
Found
Done
Impeller, measured diameter
15.00 in., light vane wear
Cleaned, balanced to ISO 21940 G6.3
Impeller ring
Bronze, outside diameter worn 0.013
in.
Replaced, 12NC-104-A
Sleeve
Scored
Replaced, 12NC-122-K
Packing
Hard
Repacked, 12NC-124-K. From impeller side: three rings,
lantern ring, two rings
Bearings
Radial bearing pitted
Replaced set, 12NC-140. Packed with lithium complex
EP2
Runout at sleeve
0.002 in.
Accepted
3. Rotating assembly R-5236
Item
Found
Done
Impeller, measured diameter
17.00 in., good
Cleaned, balanced to ISO 21940 G6.3
Impeller ring
Type 420, outside diameter worn 0.004
in.
Reused
Double seal
Faces good, elastomers hard
Replaced cartridge, 12NC-130-M
Bearings
Thrust pair worn
Replaced set, 12NC-140
Oiler and isolators
Good
Oiler set for level 3/8 in. below centerline per NCH-IOM
8.2. Shipped dry
Runout at seal
0.001 in.
Accepted
4. Motor, Corbin serial 88213-02
Item
Found
Done
Winding
3,200 megohm at 1,000 V
Cleaned and dried
Bearing, drive end
Noisy
Replaced with 6319-2RS/C3 from stock, factory
lubricated
Bearing, opposite drive end
Worn
Replaced with 6316-2RS/C3 from stock, factory
lubricated
Grease fittings
Removed and plugged, both ends
Shaft grounding ring
Good
Cleaned and refitted
No load run
52 A at 460 V
Vibration 0.04 in/s rms. Accepted

--- page 2 of 2 ---
CHESAPEAKE ROTATING EQUIPMENT SERVICES    Baltimore, Maryland
Shop report 26-118, 19 March 2026
Page 2
5. Remarks
Casings were not seen by us. Owner should check casing ring bore before fitting. We had the customer copy of
NCH-IOM Rev 7 for this work. Warranty 12 months from return.
M. Guerrero
```

## 12\_CMMS\_Export\_Carrollsburg.xlsx

[Open the file](inputs/12_CMMS_Export_Carrollsburg.xlsx) · Excel workbook, 16 KB

**Sheet: Assets**

| Asset register |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Export date 2026-10-05. Location CPS, Carrollsburg Pumping Station. |   |   |   |   |   |   |   |
| Asset | Description | Maker | Model | Serial | Parent | Installed | Attributes |
| CPS-P-1 | Raw sewage pump 1 | Hallam-Voss | NCH 12x12x17 | 40-7718-1 | CPS-RSP | 2020-03-12 | 15.00 in impeller, packing, grease frame |
| CPS-M-1 | Motor, pump 1 | Corbin | 444T | 88213-01 | CPS-P-1 | 2020-03-12 | 125 hp |
| CPS-VFD-1 | Drive, pump 1 | Arden | VX6-4-180 | AD19-4413 | CPS-P-1 | 2020-03-12 |   |
| CPS-P-2 | Raw sewage pump 2 | Hallam-Voss | NCH 12x12x17 | 40-7718-2 | CPS-RSP | 2020-03-12 | 15.00 in impeller, packing, grease frame |
| CPS-M-2 | Motor, pump 2 | Corbin | 444T | 88213-02 | CPS-P-2 | 2020-03-12 | 125 hp |
| CPS-VFD-2 | Drive, pump 2 | Arden | VX6-4-180 | AD19-4416 | CPS-P-2 | 2020-03-12 |   |
| CPS-P-3 | Raw sewage pump 3 | Hallam-Voss | NCH 12x12x17 | 40-7718-3 | CPS-RSP | 2020-03-12 | 17.00 in impeller, double seal, oil frame |
| CPS-M-3 | Motor, pump 3 | Corbin | 445T | 88213-03 | CPS-P-3 | 2020-03-12 | 150 hp |
| CPS-VFD-3 | Drive, pump 3 | Arden | VX6-4-240 | AD19-4419 | CPS-P-3 | 2020-03-12 |   |
| CPS-P-4 | Raw sewage pump 4 | Hallam-Voss | NCH 12x12x17 | 40-7718-4 | CPS-RSP | 2020-03-12 | 17.00 in impeller, double seal, oil frame |
| CPS-M-4 | Motor, pump 4 | Weyland | W3N 445T-6 | W25-7740 | CPS-P-4 | 2025-08-20 | 150 hp |
| CPS-VFD-4 | Drive, pump 4 | Arden | VX6-4-240 | AD19-4422 | CPS-P-4 | 2020-03-12 |   |

**Sheet: PM master**

| Preventive maintenance master |   |   |   |   |   |
|---|---|---|---|---|---|
| Export date 2026-10-05. Location CPS, Carrollsburg Pumping Station. |   |   |   |   |   |
| PM no. | Asset | Task | Frequency | Material | Instruction on card |
| PM-5101 | CPS-P-1 | Pump inspection route | W |   | Noise, vibration, seal water pressure and flow, leakage |
| PM-5102 | CPS-P-1 | Grease pump bearings | Q | L-01 | Thrust 1.9 oz, radial 1.1 oz |
| PM-5103 | CPS-P-1 | Grease coupling | A | L-01 | Open covers, pack grid |
| PM-5104 | CPS-P-1 | Check alignment | A |   | Coupling limits 0.008 in parallel |
| PM-5105 | CPS-P-1 | Repack stuffing box | A | 12NC-124-K | Five rings with lantern ring |
| PM-5106 | CPS-M-1 | Grease motor bearings | Q | L-01 | 1.6 oz each end |
| PM-5107 | CPS-M-1 | Motor electrical inspection | A |   | Insulation resistance, terminals, space heater |
| PM-5108 | CPS-VFD-1 | Clean drive filters | Q |   |   |
| PM-5109 | CPS-P-2 | Pump inspection route | W |   | Noise, vibration, seal water pressure and flow, leakage |
| PM-5110 | CPS-P-2 | Grease pump bearings | Q | L-01 | Thrust 1.9 oz, radial 1.1 oz |
| PM-5111 | CPS-P-2 | Grease coupling | A | L-01 | Open covers, pack grid |
| PM-5112 | CPS-P-2 | Check alignment | A |   | Coupling limits 0.008 in parallel |
| PM-5113 | CPS-P-2 | Repack stuffing box | A | 12NC-124-K | Five rings with lantern ring |
| PM-5114 | CPS-M-2 | Grease motor bearings | Q | L-01 | 1.6 oz each end |
| PM-5115 | CPS-M-2 | Motor electrical inspection | A |   | Insulation resistance, terminals, space heater |
| PM-5116 | CPS-VFD-2 | Clean drive filters | Q |   |   |
| PM-5117 | CPS-P-3 | Pump inspection route | W |   | Noise, vibration, seal water pressure and flow, leakage |
| PM-5118 | CPS-P-3 | Change pump oil | A | L-10 | Drain, flush, fill 2.6 qt, oiler 3/8 in below centerline |
| PM-5119 | CPS-P-3 | Grease coupling | A | L-01 | Open covers, pack grid |
| PM-5120 | CPS-P-3 | Check alignment | A |   | Coupling limits 0.008 in parallel |
| PM-5121 | CPS-M-3 | Grease motor bearings | Q | L-01 | 1.6 oz each end |
| PM-5122 | CPS-M-3 | Motor electrical inspection | A |   | Insulation resistance, terminals, space heater |
| PM-5123 | CPS-VFD-3 | Clean drive filters | Q |   |   |
| PM-5124 | CPS-P-4 | Pump inspection route | W |   | Noise, vibration, seal water pressure and flow, leakage |
| PM-5125 | CPS-P-4 | Change pump oil | A | L-10 | Drain, flush, fill 2.6 qt, oiler 3/8 in below centerline |
| PM-5126 | CPS-P-4 | Grease coupling | A | L-01 | Open covers, pack grid |
| PM-5127 | CPS-P-4 | Check alignment | A |   | Coupling limits 0.008 in parallel |
| PM-5128 | CPS-M-4 | Grease motor bearings | Q | L-01 | 1.6 oz each end |
| PM-5129 | CPS-M-4 | Motor electrical inspection | A |   | Insulation resistance, terminals, space heater |
| PM-5130 | CPS-VFD-4 | Clean drive filters | Q |   |   |

**Sheet: PM history**

| Completed PM work orders, October 2024 to September 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Export date 2026-10-05. Location CPS, Carrollsburg Pumping Station. |   |   |   |   |   |   |   |
| Work order | PM no. | Asset | Task | Completed | By | Material | Comment |
| WO-261011 | PM-5106 | CPS-M-1 | Grease motor bearings | 2024-10-12 | K. Boyd | L-01 |   |
| WO-261066 | PM-5121 | CPS-M-3 | Grease motor bearings | 2024-10-20 | K. Boyd | L-01 |   |
| WO-261124 | PM-5130 | CPS-VFD-4 | Clean drive filters | 2024-10-22 | D. Amaro |   |   |
| WO-261181 | PM-5102 | CPS-P-1 | Grease pump bearings | 2024-10-25 | R. Lind | L-01 |   |
| WO-261221 | PM-5110 | CPS-P-2 | Grease pump bearings | 2024-10-26 | D. Amaro | L-01 |   |
| WO-261241 | PM-5104 | CPS-P-1 | Check alignment | 2024-11-12 | K. Boyd |   |   |
| WO-261299 | PM-5128 | CPS-M-4 | Grease motor bearings | 2024-11-15 | K. Boyd | L-01 |   |
| WO-261311 | PM-5114 | CPS-M-2 | Grease motor bearings | 2024-11-18 | D. Amaro | L-01 |   |
| WO-261371 | PM-5116 | CPS-VFD-2 | Clean drive filters | 2024-11-18 | D. Amaro |   |   |
| WO-261415 | PM-5123 | CPS-VFD-3 | Clean drive filters | 2024-11-22 | R. Lind |   |   |
| WO-261444 | PM-5108 | CPS-VFD-1 | Clean drive filters | 2024-12-09 | D. Amaro |   |   |
| WO-261473 | PM-5107 | CPS-M-1 | Motor electrical inspection | 2025-01-01 | D. Amaro |   |   |
| WO-261478 | PM-5115 | CPS-M-2 | Motor electrical inspection | 2025-01-12 | D. Amaro |   |   |
| WO-261504 | PM-5106 | CPS-M-1 | Grease motor bearings | 2025-01-13 | D. Amaro | L-01 |   |
| WO-261540 | PM-5118 | CPS-P-3 | Change pump oil | 2025-01-18 | R. Lind | L-10 |   |
| WO-261544 | PM-5130 | CPS-VFD-4 | Clean drive filters | 2025-01-18 | D. Amaro |   |   |
| WO-261596 | PM-5102 | CPS-P-1 | Grease pump bearings | 2025-01-20 | D. Amaro | L-01 |   |
| WO-261642 | PM-5121 | CPS-M-3 | Grease motor bearings | 2025-01-21 | K. Boyd | L-01 |   |
| WO-261670 | PM-5110 | CPS-P-2 | Grease pump bearings | 2025-01-22 | R. Lind | L-01 |   |
| WO-261710 | PM-5119 | CPS-P-3 | Grease coupling | 2025-02-04 | T. Cruz | L-01 |   |
| WO-261735 | PM-5128 | CPS-M-4 | Grease motor bearings | 2025-02-13 | D. Amaro | L-01 |   |
| WO-261765 | PM-5125 | CPS-P-4 | Change pump oil | 2025-02-19 | K. Boyd | L-10 |   |
| WO-261795 | PM-5116 | CPS-VFD-2 | Clean drive filters | 2025-02-20 | K. Boyd |   |   |
| WO-261833 | PM-5123 | CPS-VFD-3 | Clean drive filters | 2025-02-20 | R. Lind |   |   |
| WO-261883 | PM-5114 | CPS-M-2 | Grease motor bearings | 2025-02-24 | T. Cruz | L-01 |   |
| WO-261919 | PM-5108 | CPS-VFD-1 | Clean drive filters | 2025-03-03 | D. Amaro |   |   |
| WO-261932 | PM-5111 | CPS-P-2 | Grease coupling | 2025-03-08 | D. Amaro | L-01 |   |
| WO-261966 | PM-5103 | CPS-P-1 | Grease coupling | 2025-03-09 | D. Amaro | L-01 |   |
| WO-262002 | PM-5112 | CPS-P-2 | Check alignment | 2025-03-13 | K. Boyd |   |   |
| WO-262023 | PM-5126 | CPS-P-4 | Grease coupling | 2025-03-20 | D. Amaro | L-01 |   |
| WO-262050 | PM-5129 | CPS-M-4 | Motor electrical inspection | 2025-03-22 | R. Lind |   |   |
| WO-262105 | PM-5106 | CPS-M-1 | Grease motor bearings | 2025-04-05 | D. Amaro | L-01 |   |
| WO-262165 | PM-5102 | CPS-P-1 | Grease pump bearings | 2025-04-15 | K. Boyd | L-01 |   |
| WO-262174 | PM-5122 | CPS-M-3 | Motor electrical inspection | 2025-04-16 | K. Boyd |   |   |
| WO-262233 | PM-5120 | CPS-P-3 | Check alignment | 2025-04-17 | R. Lind |   |   |
| WO-262289 | PM-5121 | CPS-M-3 | Grease motor bearings | 2025-04-20 | K. Boyd | L-01 |   |
| WO-262347 | PM-5110 | CPS-P-2 | Grease pump bearings | 2025-04-25 | D. Amaro | L-01 |   |
| WO-262364 | PM-5130 | CPS-VFD-4 | Clean drive filters | 2025-04-25 | R. Lind |   |   |
| WO-262419 | PM-5127 | CPS-P-4 | Check alignment | 2025-04-26 | T. Cruz |   |   |
| WO-262435 | PM-5113 | CPS-P-2 | Repack stuffing box | 2025-05-02 | D. Amaro | 12NC-124-K |   |
| WO-262450 | PM-5128 | CPS-M-4 | Grease motor bearings | 2025-05-15 | T. Cruz | L-01 |   |
| WO-262454 | PM-5114 | CPS-M-2 | Grease motor bearings | 2025-05-22 | K. Boyd | L-01 |   |
| WO-262489 | PM-5116 | CPS-VFD-2 | Clean drive filters | 2025-05-22 | T. Cruz |   |   |
| WO-262508 | PM-5123 | CPS-VFD-3 | Clean drive filters | 2025-05-24 | K. Boyd |   |   |
| WO-262532 | PM-5105 | CPS-P-1 | Repack stuffing box | 2025-05-27 | R. Lind | 12NC-124-K |   |
| WO-262586 | PM-5108 | CPS-VFD-1 | Clean drive filters | 2025-06-08 | R. Lind |   |   |
| WO-262610 | PM-5106 | CPS-M-1 | Grease motor bearings | 2025-07-05 | D. Amaro | L-01 |   |
| WO-262636 | PM-5102 | CPS-P-1 | Grease pump bearings | 2025-07-20 | D. Amaro | L-01 |   |
| WO-262696 | PM-5130 | CPS-VFD-4 | Clean drive filters | 2025-07-20 | K. Boyd |   |   |
| WO-262719 | PM-5110 | CPS-P-2 | Grease pump bearings | 2025-07-24 | K. Boyd | L-01 |   |
| WO-262727 | PM-5121 | CPS-M-3 | Grease motor bearings | 2025-07-26 | K. Boyd | L-01 |   |
| WO-262778 | PM-5128 | CPS-M-4 | Grease motor bearings | 2025-08-08 | K. Boyd |   | Motor failed, see WO for replacement |
| WO-262801 | PM-5116 | CPS-VFD-2 | Clean drive filters | 2025-08-14 | K. Boyd |   |   |
| WO-262848 | PM-5114 | CPS-M-2 | Grease motor bearings | 2025-08-18 | T. Cruz | L-01 |   |
| WO-262875 | PM-5123 | CPS-VFD-3 | Clean drive filters | 2025-08-29 | D. Amaro |   |   |
| WO-262926 | PM-5108 | CPS-VFD-1 | Clean drive filters | 2025-09-03 | T. Cruz |   |   |
| WO-262935 | PM-5106 | CPS-M-1 | Grease motor bearings | 2025-10-03 | K. Boyd | L-01 |   |

… (55 more rows in the original file)

**Sheet: Lubricants**

| Stocked lubricants |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Export date 2026-10-05. Location CPS, Carrollsburg Pumping Station. |   |   |   |   |   |   |   |
| Stock no. | Description | Thickener or type | Grade | Base oil, cSt at 40 C | Unit | On hand | Last issue |
| L-01 | Multi-purpose grease, red | Lithium complex, EP | NLGI 2 | 220 | 14 oz cartridge | 86 | 2026-09-21 |
| L-03 | Electric motor grease, blue | Polyurea | NLGI 2 | 115 | 14 oz cartridge | 24 | 2020-11-18 |
| L-05 | Valve and gate grease | Calcium sulfonate | NLGI 2 | 420 | 14 oz cartridge | 31 | 2026-08-30 |
| L-07 | Coupling grease, AGMA type CG-2 | Lithium with polymer | NLGI 1 | 680 | 14 oz cartridge | 10 | 2021-01-12 |
| L-10 | Turbine oil, R&amp;O | Mineral | ISO VG 68 | 68 | gallon | 22 | 2026-03-24 |
| L-11 | Turbine oil, R&amp;O | Mineral | ISO VG 100 | 100 | gallon | 8 | 2025-06-17 |
| L-12 | Hydraulic oil, AW | Mineral, anti-wear | ISO VG 46 | 46 | gallon | 35 | 2026-09-02 |

**Sheet: Stores**

| Stores items for raw sewage pumps |   |   |   |   |   |
|---|---|---|---|---|---|
| Export date 2026-10-05. Location CPS, Carrollsburg Pumping Station. |   |   |   |   |   |
| Stock item | Maker part no. | Description | On hand | Bin | Used on |
| S-7701 | 12NC-101-150A | Impeller, 15.00 in | 0 |   | P-1, P-2 |
| S-7702 | 12NC-101-170H | Impeller, 17.00 in | 1 | C4 | P-3, P-4 |
| S-7703 | 12NC-103-A | Casing ring, bronze | 2 | C4 | P-1, P-2 |
| S-7704 | 12NC-103-D | Casing ring, 316 | 1 | C4 | P-3, P-4 |
| S-7705 | 12NC-104-A | Impeller ring, bronze | 1 | C4 | P-1, P-2 |
| S-7706 | 12NC-104-H | Impeller ring, 420 | 2 | C4 | P-3, P-4 |
| S-7707 | 12NC-107 | Casing gasket | 4 | C5 | All |
| S-7708 | 12NC-109 | Handhole gasket | 6 | C5 | All |
| S-7709 | 12NC-122-K | Shaft sleeve | 1 | C5 | P-1, P-2 |
| S-7710 | 12NC-124-K | Packing set | 5 | C5 | P-1, P-2 |
| S-7711 | 12NC-125-K | Lantern ring | 2 | C5 | P-1, P-2 |
| S-7712 | 12NC-130-M | Double cartridge seal | 1 | C6 | P-3, P-4 |
| S-7713 | 12NC-140 | Bearing set, 12F | 1 | C6 | All |
| S-7714 | 12NC-142-G | Grease seal set | 2 | C6 | P-1, P-2 |
| S-7715 | 12NC-142-L | Bearing isolator set | 1 | C6 | P-3, P-4 |
| S-7716 | 12NC-145-L | Constant level oiler | 1 | C6 | P-3, P-4 |
| S-7720 | 6319 M/C3 | Motor bearing | 2 | D1 | M-1 to M-4 |
| S-7721 | 6316 M/C3 INS | Motor bearing, insulated | 1 | D1 | M-1, M-2, M-3 |
