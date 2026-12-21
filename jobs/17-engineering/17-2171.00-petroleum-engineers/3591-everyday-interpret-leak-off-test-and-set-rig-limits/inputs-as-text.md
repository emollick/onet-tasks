# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAE-DR-STD-014\_Rev5\_shoe\_tests\_kick\_tolerance.pdf

[Open the file](inputs/CAE-DR-STD-014_Rev5_shoe_tests_kick_tolerance.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
CAE-DR-STD-014 Rev 5
Page 1
CAE-DR-STD-014, Rev 5
Shoe Tests, Shut-in Limits and Kick Tolerance
Coral Atlantic Energy, Inc. | Drilling Engineering Standard | Effective 1 March 2025 | Owner: Drilling Engineering Manager, Miami
1. Scope
Applies to every well operated by a Coral Atlantic company with a casing string set below surface casing. Units are
oilfield units. Use 0.052 psi/ft per ppg, depths in feet TVD for pressure and feet along hole for volume.
2. Leak-off test
2.1 Plot pressure against volume pumped at constant rate. Plot the casing test on the same axes as the stiffness
reference.
2.2 The leak-off pressure (LOP) is the last recorded point on the straight part of the pump-in line, before the line
bends over. The highest pressure reached and the shut-in pressure are recorded but are not used as the limit.
2.3 Leak-off equivalent mud weight:
LOT (ppg) = mud weight in hole + LOP / (0.052 x shoe TVD)
Round down to the nearest 0.1 ppg. The rounded value is the shoe limit for all later work on the section.
2.4 Pressure is taken from the cementing unit transducer. Rig gauges are a cross-check.
3. Maximum allowable annular surface pressure (MAASP)
3.1 MAASP is the casing pressure, with the well shut in and clean mud from surface to shoe, that brings the shoe
to its limit:
MAASP (psi) = (LOT - mud weight) x 0.052 x shoe TVD
Round down to the nearest 10 psi. Issue it for each 0.1 ppg from the mud weight at drill-out to the highest mud
weight in the program.
3.2 MAASP may not exceed 80% of casing burst, the pressure to which the casing was tested, or the working
pressure of the wellhead and BOP, whichever is least.
3.3 MAASP changes whenever mud weight changes. The driller posts the new value at each change.
4. Mud weight and ECD
4.1 Static mud weight is to be at least 0.3 ppg over the forecast pore pressure.
4.2 ECD at the shoe is to stay at least 0.3 ppg under the LOT. For planning, take ECD as mud weight plus the
ECD addition in the drilling program.
5. Kick tolerance
5.1 Kick tolerance is the largest gas influx, measured in barrels at the bottom of the hole, that can be shut in and
circulated out without passing the shoe limit. It is worked for the bit at the base of each interval, at the mud weight
in use there.
5.2 Basis:

--- page 2 of 2 ---
CAE-DR-STD-014 Rev 5
Page 2
Item
Value
Kick intensity
0.5 ppg over the mud weight in the hole
Influx
Single gas bubble, gradient 0.10 psi/ft
Choke margin
100 psi, taken off the shoe limit
Gas expansion
Pressure x volume constant; temperature and compressibility ignored
Circulation
Driller's method, original mud weight
5.3 With pressures in psi, depths in ft TVD, and MW in ppg:
Pshoe = 0.052 x LOT x Dshoe - 100
Pkick = 0.052 x (MW + 0.5) x Dbit
H = [Pshoe - Pkick + 0.052 x MW x (Dbit - Dshoe)] / (0.052 x MW - 0.10)
H is the greatest vertical height of gas the shoe will stand. Convert H to length along hole with the hole angle.
5.4 Work out two volumes, using annular capacity (hole2 - pipe2) / 1029.4 bbl/ft:
(a) At shut-in. Gas on bottom, filling that length around the drilling assembly from the bit upward, with actual ODs.
(b) Top of gas at the shoe. Gas filling that length around 5 in pipe, brought back to bottom-hole volume by
multiplying by Pshoe / Pkick.
The kick tolerance is the smaller. Round down to a whole barrel.
5.5 If H is equal to or more than the vertical height of open hole, gas can fill the open hole without reaching the
shoe limit. Record the interval as "not shoe-limited".
5.6 Minimum kick tolerance:
Hole size
Minimum, bbl
12-1/4 in and larger
50
8-1/2 in to less than 12-1/4 in
25
Less than 8-1/2 in
15
5.7 Where the figure is below the minimum, set a hold point at the last depth and highest mud weight that meet it.
Drilling past the hold point, or raising mud weight over it, needs written approval from the Drilling Engineering
Manager. In a well control event, the mud weight needed to kill the well comes first.
6. Rig practice tied to these limits
6.1 Pit gain alarm at 5 bbl and flow-out alarm at 10% over steady flow, whenever there is open hole.
6.2 Flow check for 15 minutes at any drilling break (rate doubles over 5 ft), at any unexplained gain, rising
connection gas, and before every trip.
6.3 On a positive flow check, shut in at once. No approval is needed. Read and record drill pipe and casing
pressures and pit gain.
6.4 If casing pressure approaches MAASP during initial shut-in, call the company representative at once. Do not
bleed mud to stay under it without his instruction.
```

## TPC-LFT-261210-0417\_casing\_test\_and\_LOT.xlsx

[Open the file](inputs/TPC-LFT-261210-0417_casing_test_and_LOT.xlsx) · Excel workbook, 10 KB

**Sheet: Job data**

| TECHE PUMPING &amp; CEMENTING  -  PRESSURE TEST RECORD |   |
|---|---|
| Job ticket | TPC-LFT-261210-0417 |
| Customer | Coral Atlantic Gas Supply, LLC |
| Well | A. Trahan Heirs 22 No. 1 |
| API / Serial no. | 17-113-22918 / SN 254631 |
| Field / Parish | Live Oak Ridge / Vermilion, LA |
| Rig | Marais Drilling Rig 27 |
| Test date | 10-Dec-2026 |
| Cement unit / operator | CU-112 / Henry Martinez |
| Pressure transducer | 0-15,000 psi, S/N PT-40882, cal. 18-Nov-2026 |
| Pressure reference | Cement unit transducer is the record; rig casing gauge shown for comparison |
| Casing | 9-5/8 in 53.5 lb/ft P-110, ID 8.535 in |
| Shoe depth | 11,486 ft MD / 10,932 ft TVD (RKB) |
| Hole depth at LOT | 11,520 ft MD / 10,964 ft TVD (RKB) |
| New formation drilled | 12 ft (12-1/4 in rathole to 11,508 ft; 8-1/2 in to 11,520 ft) |
| Formation at shoe | Shale, gray, firm, silty in part |
| Mud in hole | 12.6 ppg water-base (lignosulfonate), same in and out |
| Gel strengths 10 s / 10 min | 6 / 14 lb/100 ft2 |
| Pump-in path | Down drill pipe and annulus together, annular preventer closed |
| Bit depth during test | 11,440 ft MD (inside casing) |
| Pump rate | 0.5 bbl/min, steady |
| Remarks | Circulated 1-1/2 bottoms-up and conditioned mud before LOT. Lines tested to 6,000 psi. No surface leaks seen. Leak-off point not picked in the field; data sent to Miami Drilling Engineering for interpretation. |
| Witnessed | Duane Riley (company representative, days) |

**Sheet: Casing test**

| 9-5/8 in casing test before drill-out  -  10-Dec-2026, start 04:42  -  12.6 ppg mud |   |   |
|---|---|---|
| Float collar not drilled. Pipe rams closed on clean-out assembly, pumped down drill pipe and annulus together. |   |   |
| Volume pumped (bbl) | Cement unit pressure (psi) | Rig casing gauge (psi) |
| 0 | 0 | 0 |
| 0.5 | 106 | 100 |
| 1 | 271 | 275 |
| 1.5 | 447 | 450 |
| 2 | 624 | 625 |
| 2.5 | 799 | 800 |
| 3 | 978 | 975 |
| 3.5 | 1145 | 1150 |
| 4 | 1326 | 1325 |
| 4.5 | 1508 | 1500 |
| 5 | 1682 | 1675 |
| 5.5 | 1861 | 1850 |
| 6 | 2030 | 2025 |
| 6.5 | 2210 | 2200 |
| 7 | 2384 | 2375 |
| 7.5 | 2564 | 2575 |
| 8 | 2741 | 2750 |
| 8.5 | 2912 | 2900 |
| 9 | 3091 | 3100 |
| 9.5 | 3268 | 3275 |
| 10 | 3451 | 3450 |
| 10.5 | 3627 | 3625 |
| 11 | 3797 | 3800 |
| 11.5 | 3980 | 3975 |
| 12 | 4150 | 4150 |
| 12.5 | 4332 | 4325 |
| 13 | 4504 | 4500 |
| 13.5 | 4679 | 4675 |
| 14 | 4864 | 4875 |
| 14.5 | 5035 | 5025 |
| Hold period |   |   |
| Time after shut-in (min) | Cement unit pressure (psi) | Rig casing gauge (psi) |
| 0 | 5035 | 5025 |
| 1 | 5026 | 5025 |
| 2 | 5022 | 5025 |
| 5 | 5016 | 5025 |
| 10 | 5011 | 5000 |
| 15 | 5008 | 5000 |
| 20 | 5006 | 5000 |
| 25 | 5005 | 5000 |
| 30 | 5005 | 5000 |
| Bled back 14.25 bbl to zero. Good test. |   |   |

**Sheet: LOT pump-in**

| Leak-off test pump-in  -  10-Dec-2026, start 17:12  -  12.6 ppg mud, 0.5 bbl/min |   |   |   |   |
|---|---|---|---|---|
| Clock | Volume pumped (bbl) | Cement unit pressure (psi) | Rig casing gauge (psi) | Remark |
| 17:12 | 0 | 0 | 0 | Start pumping |
| 17:12 | 0.25 | 35 | 25 |   |
| 17:13 | 0.5 | 107 | 100 |   |
| 17:13 | 0.75 | 186 | 175 |   |
| 17:14 | 1 | 267 | 275 |   |
| 17:14 | 1.25 | 357 | 350 |   |
| 17:15 | 1.5 | 442 | 450 |   |
| 17:15 | 1.75 | 531 | 525 |   |
| 17:16 | 2 | 616 | 625 |   |
| 17:16 | 2.25 | 708 | 700 |   |
| 17:17 | 2.5 | 795 | 800 |   |
| 17:17 | 2.75 | 884 | 875 |   |
| 17:18 | 3 | 972 | 975 |   |
| 17:18 | 3.25 | 1056 | 1050 |   |
| 17:19 | 3.5 | 1145 | 1150 |   |
| 17:19 | 3.75 | 1231 | 1225 |   |
| 17:20 | 4 | 1319 | 1325 |   |
| 17:20 | 4.25 | 1407 | 1400 |   |
| 17:21 | 4.5 | 1496 | 1500 |   |
| 17:21 | 4.75 | 1586 | 1575 |   |
| 17:22 | 5 | 1670 | 1675 |   |
| 17:22 | 5.25 | 1762 | 1750 |   |
| 17:23 | 5.5 | 1848 | 1850 |   |
| 17:23 | 5.75 | 1936 | 1925 |   |
| 17:24 | 6 | 2027 | 2025 |   |
| 17:24 | 6.25 | 2114 | 2125 |   |
| 17:25 | 6.5 | 2176 | 2175 |   |
| 17:25 | 6.75 | 2221 | 2225 |   |
| 17:26 | 7 | 2253 | 2250 |   |
| 17:26 | 7.25 | 2274 | 2275 | Pump stopped, shut in |

**Sheet: LOT shut-in**

| Shut-in after leak-off test (zero = pump stopped, 17:26:30) |   |   |
|---|---|---|
| Time after shut-in (min) | Cement unit pressure (psi) | Rig casing gauge (psi) |
| 0 | 2274 | 2275 |
| 0.17 | 2228 | 2225 |
| 0.5 | 2204 | 2200 |
| 1 | 2183 | 2175 |
| 1.5 | 2167 | 2175 |
| 2 | 2153 | 2150 |
| 3 | 2131 | 2125 |
| 4 | 2114 | 2125 |
| 5 | 2101 | 2100 |
| 6 | 2092 | 2100 |
| 7 | 2084 | 2075 |
| 8 | 2077 | 2075 |
| 9 | 2071 | 2075 |
| 10 | 2066 | 2075 |
| Bled back 6.1 bbl to zero at 17:41. Annular opened, no flow. |   |   |

## Trahan22-1\_DDR\_036\_2026-12-10.pdf

[Open the file](inputs/Trahan22-1_DDR_036_2026-12-10.pdf) · PDF, 5 KB

```
A. Trahan Heirs 22 No. 1 | DDR 36
Page 1
DAILY DRILLING REPORT
Well
A. Trahan Heirs 22 No. 1
Report no.
36
Date
10-Dec-2026 (00:00 to 24:00)
Rig
Marais Drilling Rig 27
Days from
spud
36 (spud 05-Nov-2026)
AFE
GS-26-0118
Depth 24:00
11,520 ft MD / 10,964 ft TVD
Progress
12 ft
Hole size
8-1/2 in
Last casing
9-5/8 in at 11,486 ft MD / 10,932
ft TVD
Day rep
Duane Riley
Night rep
Dmitri Rose
Present op.
Tripping out, clean-out BHA
Next 24 hr
Finish trip, test BOP,
pick up BHA 7, trip in
Weather
54 F, clear, wind N 10
Operations
From
To
Hrs
Operation
00:00
04:30
4.5
Finish trip in with 8-1/2 in clean-out BHA (bit, bit sub, 6-1/2 in DCs, HWDP). Tag plug at 11,397 ft MD.
04:30
06:00
1.5
Rig up Teche. Test lines to 6,000 psi. Pressure test 9-5/8 in casing to 5,000 psi, 30 min. Good test.
06:00
11:30
5.5
Drill plugs, float collar at 11,401 ft, shoe track and shoe at 11,486 ft. Cement firm throughout.
11:30
12:30
1.0
Clean out 12-1/4 in rathole to 11,508 ft.
12:30
13:15
0.75
Drill 12 ft of 8-1/2 in new formation to 11,520 ft. Shale. WOB 8 to 12k, 90 rpm.
13:15
16:45
3.5
Circulate 1-1/2 bottoms-up, condition mud to 12.6 ppg in and out. Pull to 11,440 ft.
16:45
17:45
1.0
Rig up and run leak-off test, 12.6 ppg mud at 0.5 bbl/min. Pumped 7.25 bbl, final 2,274 psi, shut in 10 min.
Bled back 6.1 bbl. Data to Miami.
17:45
18:15
0.5
Flow check 15 min, static. Pump slug.
18:15
24:00
5.75
Trip out to pick up BHA 7. Hole fill correct.
Mud (Bayou Crest Fluids, K. Walsh) at 16:30
Type
Wt ppg
FV s/qt
PV cP
YP
Gels
10s/10m
API FL
mL
Solids
%
pH
Cl mg/L
Pit vol.
bbl
Lignosulfonate WBM
12.6
46
22
12
6 / 14
4.8
20.5
10.2
3,100
870
Gas and hole condition
Background gas 22 to 35 units while drilling the 12 ft of new hole. Bottoms-up before the test peaked at 64 units and
fell back to 25. No connection gas. Last 400 ft of 12-1/4 in hole was drilled with 12.4 ppg, connection gas up to 90
units, no fill, no tight hole.
Pumps and BOP
Pumps
Slow rate (12.6 ppg, bit 11,440 ft)
BOP
Last BOP test
2 x 1,600 hp triplex, 6 in liners, 0.105
bbl/stk
No. 1: 30 spm 385 psi, 40 spm 520 psi. No. 2:
30 spm 390 psi, 40 spm 530 psi
13-5/8 in 10M: annular
5M, 3 rams
27-Nov-2026, next
due 11-Dec-2026
Planned
BOP test during the trip on 11 December. Back on bottom with BHA 7 late Saturday 12 December. Pre-section
meeting with both crews, mud loggers and mud engineer Saturday 14:00 in the rig office.
Personnel on location: 41. No accidents or spills.
```

## Trahan22-1\_Drilling\_Program\_Rev2\_Sec7.docx

[Open the file](inputs/Trahan22-1_Drilling_Program_Rev2_Sec7.docx) · Word document, 98 KB

#### Section 7: 8-1/2 in Production Hole

Rev 2, 7 December 2026. Depths updated to the 9-5/8 in casing as landed. Prepared by J. Cook, Well Planning. Pore pressure forecast by W. Thompson, Geology.

##### 7.1 Well data

| **Item**            | **Value**                                                                                       |
|---------------------|-------------------------------------------------------------------------------------------------|
| Operator / well     | Coral Atlantic Gas Supply, LLC / A. Trahan Heirs 22 No. 1                                       |
| Location            | Live Oak Ridge Field, Vermilion Parish, Louisiana                                               |
| Rig                 | Marais Drilling Rig 27, 1,500 hp land rig, 10,000 psi WP BOP stack                              |
| Surface casing      | 13-3/8 in 68 lb/ft L-80 at 4,215 ft MD / 4,190 ft TVD                                           |
| Intermediate casing | 9-5/8 in 53.5 lb/ft P-110 at 11,486 ft MD / 10,932 ft TVD; ID 8.535 in; burst rating 10,900 psi |
| Wellhead            | 10,000 psi WP                                                                                   |
| Section TD          | 14,950 ft MD / 14,144 ft TVD                                                                    |
| Hole angle          | 22 deg held from shoe to TD, azimuth 148 deg                                                    |
| Production casing   | 5-1/2 in 23 lb/ft P-110 at TD                                                                   |

##### 7.2 Formations expected

| **Top, ft MD** | **Top, ft TVD** | **Unit**                | **Notes**                                                                     |
|----------------|-----------------|-------------------------|-------------------------------------------------------------------------------|
| 11,486         | 10,932          | Robulus L shale         | Casing seat. Firm gray shale.                                                 |
| 12,180         | 11,576          | Discorbis B             | Shale with thin, tight, silty sands. Pressure ramp begins.                    |
| 13,240         | 12,559          | Siphonina davisi shale  | Geopressured shale. Splintery cavings if underbalanced.                       |
| 14,460         | 13,690          | Planulina sand (target) | Gas sand, about 14,460 to 14,840 ft MD. Highest pore pressure in the section. |

##### 7.3 Mud weight program

Weight up to the new value before drilling below the top of each interval. Pore pressure is the forecast at the base of the interval, its highest value there. The ECD addition is for 450 gpm and 120 rpm at the base of the interval.

| **From ft MD** | **To ft MD** | **To ft TVD** | **Pore press. ppg** | **Mud wt ppg** | **ECD add. ppg** | **Kick tol. at base, bbl\*** |
|----------------|--------------|---------------|---------------------|----------------|------------------|------------------------------|
| 11,520         | 12,100       | 11,502        | 12.5                | 12.8           | 0.35             | not shoe-limited             |
| 12,100         | 12,650       | 12,012        | 13.1                | 13.4           | 0.35             | not shoe-limited             |
| 12,650         | 13,200       | 12,522        | 13.6                | 13.9           | 0.40             | not shoe-limited             |
| 13,200         | 13,750       | 13,032        | 14.0                | 14.3           | 0.40             | 68                           |
| 13,750         | 14,300       | 13,542        | 14.3                | 14.6           | 0.45             | 52                           |
| 14,300         | 14,950       | 14,144        | 14.7                | 15.0           | 0.50             | 33                           |

\* Planning figures, per CAE-DR-STD-014, on an assumed leak-off of 16.8 ppg at the 9-5/8 in shoe. To be re-run on the actual leak-off test before the section is drilled.

Minimum leak-off needed to start the section: 16.0 ppg. If lower, stop and call Drilling Engineering.

(picture)

Figure 7-1. Pre-drill pore pressure, fracture gradient and mud weight

##### 7.4 Drilling assembly (BHA 7)

| **Component, bit upward**                                         | **OD, in** | **Length, ft** |
|-------------------------------------------------------------------|------------|----------------|
| 8-1/2 in PDC bit, rotary steerable, MWD/LWD with annular pressure | 6-3/4      | 118            |
| Drill collars, 10 joints                                          | 6-1/2      | 302            |
| Heavy-weight drill pipe, 20 joints                                | 5          | 610            |
| Drill pipe, 19.5 lb/ft S-135                                      | 5          | to surface     |

Tool joint and stabilizer upsets are ignored in volume work. Bit and rotary steerable are counted at 6-3/4 in.

##### 7.5 Section notes

- Trip out with the clean-out assembly after the leak-off test and pick up BHA 7.

- Planned flow rate 430 to 470 gpm. Slow pump rates every tour and after any mud weight change.

- Gas readings, flowline temperature, cuttings shape and torque trends go from the mud loggers to the driller and to Miami every 6 hours, or at once on a change.

- The 8-1/2 in section has no contingency liner in the approved cost. A 7 in liner is on the long-lead list, delivery 5 days.

## Trahan22-1\_surveys\_and\_plan.csv

[Open the file](inputs/Trahan22-1_surveys_and_plan.csv) · CSV table, 6 KB

| WELL | A. Trahan Heirs 22 No. 1 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| OPERATOR | Coral Atlantic Gas Supply, LLC |   |   |   |   |   |   |   |
| FIELD / PARISH | Live Oak Ridge / Vermilion Parish, Louisiana |   |   |   |   |   |   |   |
| DEPTH REF | RKB 31.0 ft above MSL |   |   |   |   |   |   |   |
| METHOD | Minimum curvature; grid north; VS azimuth 148.00 |   |   |   |   |   |   |   |
| NOTE | MWD surveys to 11440 ft MD; projected to shoe and LOT depth; plan below (WP-05 tied on at LOT depth) |   |   |   |   |   |   |   |
| MD\_ft | INC\_deg | AZI\_deg | TVD\_ft | NS\_ft | EW\_ft | VS\_ft | DLS\_deg/100ft | TYPE |
| 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0 | TIE-IN |
| 212 | 0.24 | 223.99 | 212.0 | -0.3 | -0.3 | 0.1 | 0.11 | MWD |
| 399 | 0.2 | 100.35 | 399.0 | -0.7 | -0.3 | 0.4 | 0.21 | MWD |
| 587 | 0.4 | 142.13 | 587.0 | -1.2 | 0.5 | 1.3 | 0.15 | MWD |
| 776 | 0.25 | 115.67 | 776.0 | -1.9 | 1.2 | 2.3 | 0.11 | MWD |
| 963 | 0.3 | 218.49 | 963.0 | -2.5 | 1.3 | 2.8 | 0.23 | MWD |
| 1153 | 0.35 | 181.59 | 1153.0 | -3.5 | 1.0 | 3.5 | 0.11 | MWD |
| 1343 | 0.46 | 193.62 | 1343.0 | -4.8 | 0.8 | 4.5 | 0.07 | MWD |
| 1528 | 0.17 | 151.53 | 1528.0 | -5.7 | 0.7 | 5.3 | 0.19 | MWD |
| 1716 | 0.67 | 179.98 | 1716.0 | -7.1 | 0.9 | 6.5 | 0.28 | MWD |
| 1904 | 0.37 | 109.25 | 1904.0 | -8.4 | 1.4 | 7.9 | 0.35 | MWD |
| 2092 | 0.28 | 204.03 | 2092.0 | -9.0 | 1.8 | 8.6 | 0.26 | MWD |
| 2279 | 0.3 | 103.82 | 2279.0 | -9.5 | 2.1 | 9.2 | 0.24 | MWD |
| 2468 | 0.35 | 201.42 | 2468.0 | -10.2 | 2.4 | 9.9 | 0.26 | MWD |
| 2654 | 0.09 | 198.59 | 2654.0 | -10.9 | 2.1 | 10.4 | 0.14 | MWD |
| 2844 | 0.46 | 111.23 | 2844.0 | -11.3 | 2.8 | 11.1 | 0.24 | MWD |
| 3034 | 0.42 | 229.62 | 3034.0 | -12.0 | 3.0 | 11.8 | 0.4 | MWD |
| 3221 | 1.98 | 147.11 | 3220.9 | -15.2 | 4.2 | 15.1 | 1.05 | MWD |
| 3410 | 5.53 | 144.38 | 3409.5 | -25.3 | 11.3 | 27.5 | 1.88 | MWD |
| 3600 | 9.24 | 147.88 | 3597.9 | -45.7 | 24.7 | 51.9 | 1.97 | MWD |
| 3789 | 13.22 | 147.44 | 3783.2 | -76.8 | 44.4 | 88.7 | 2.11 | MWD |
| 3975 | 16.6 | 148.94 | 3962.9 | -117.5 | 69.6 | 136.5 | 1.83 | MWD |
| 4162 | 20.17 | 148.15 | 4140.4 | -167.7 | 100.4 | 195.5 | 1.91 | MWD |
| 4348 | 21.89 | 147.95 | 4314.0 | -224.4 | 135.7 | 262.2 | 0.93 | MWD |
| 4533 | 21.92 | 148.02 | 4485.6 | -282.9 | 172.3 | 331.2 | 0.02 | MWD |
| 4721 | 22.02 | 147.3 | 4660.0 | -342.3 | 210.0 | 401.6 | 0.15 | MWD |
| 4906 | 22.1 | 148.35 | 4831.4 | -401.1 | 246.9 | 471.0 | 0.22 | MWD |
| 5096 | 21.97 | 147.73 | 5007.5 | -461.6 | 284.7 | 542.3 | 0.14 | MWD |
| 5285 | 21.79 | 148.19 | 5182.9 | -521.3 | 322.0 | 612.8 | 0.13 | MWD |
| 5475 | 22.15 | 148.08 | 5359.1 | -581.7 | 359.6 | 683.8 | 0.19 | MWD |
| 5664 | 21.64 | 147.5 | 5534.5 | -641.3 | 397.1 | 754.3 | 0.29 | MWD |
| 5849 | 22.17 | 148.65 | 5706.1 | -699.9 | 433.6 | 823.3 | 0.37 | MWD |
| 6037 | 22.04 | 147.44 | 5880.3 | -759.9 | 471.1 | 894.1 | 0.25 | MWD |
| 6227 | 22.03 | 147.86 | 6056.4 | -820.1 | 509.2 | 965.4 | 0.08 | MWD |
| 6416 | 21.83 | 148.41 | 6231.8 | -880.1 | 546.5 | 1035.9 | 0.15 | MWD |
| 6602 | 22.19 | 149.6 | 6404.2 | -939.8 | 582.4 | 1105.6 | 0.31 | MWD |
| 6790 | 21.99 | 147.03 | 6578.4 | -1000.0 | 619.5 | 1176.3 | 0.52 | MWD |
| 6977 | 21.6 | 149.45 | 6752.0 | -1059.0 | 656.0 | 1245.7 | 0.52 | MWD |
| 7162 | 21.92 | 148.6 | 6923.9 | -1117.8 | 691.3 | 1314.3 | 0.24 | MWD |
| 7348 | 21.68 | 149.83 | 7096.6 | -1177.1 | 726.7 | 1383.4 | 0.28 | MWD |
| 7535 | 22.07 | 148.11 | 7270.1 | -1236.8 | 762.6 | 1453.0 | 0.4 | MWD |
| 7722 | 22.13 | 148.59 | 7443.4 | -1296.7 | 799.5 | 1523.4 | 0.1 | MWD |
| 7911 | 22.19 | 148.56 | 7618.4 | -1357.6 | 836.7 | 1594.7 | 0.03 | MWD |
| 8099 | 22.21 | 148.15 | 7792.5 | -1418.0 | 874.0 | 1665.7 | 0.08 | MWD |
| 8287 | 21.88 | 147.89 | 7966.7 | -1477.9 | 911.3 | 1736.2 | 0.18 | MWD |
| 8476 | 22.09 | 147.02 | 8142.0 | -1537.5 | 949.4 | 1807.0 | 0.21 | MWD |
| 8666 | 22.04 | 147.64 | 8318.1 | -1597.6 | 987.9 | 1878.4 | 0.13 | MWD |
| 8851 | 21.88 | 148.79 | 8489.6 | -1656.4 | 1024.4 | 1947.5 | 0.25 | MWD |
| 9037 | 22.08 | 147.79 | 8662.1 | -1715.6 | 1061.0 | 2017.2 | 0.23 | MWD |
| 9227 | 21.79 | 147.28 | 8838.4 | -1775.5 | 1099.0 | 2088.1 | 0.18 | MWD |
| 9414 | 21.86 | 148.24 | 9012.0 | -1834.3 | 1136.1 | 2157.6 | 0.19 | MWD |
| 9601 | 22.3 | 148.89 | 9185.2 | -1894.3 | 1172.8 | 2227.9 | 0.27 | MWD |
| 9789 | 22.1 | 147.8 | 9359.3 | -1954.8 | 1210.1 | 2299.0 | 0.24 | MWD |

… (46 more rows in the original file)
