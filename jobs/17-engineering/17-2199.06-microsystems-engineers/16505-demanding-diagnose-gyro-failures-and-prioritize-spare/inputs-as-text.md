# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NV310-PS-006\_RevF\_product\_spec.pdf

[Open the file](inputs/NV310-PS-006_RevF_product_spec.pdf) · PDF, 72 KB

```
--- page 1 of 2 ---
NV310-PS-006 Rev F   Norvane Microsystems   Confidential to customer
Page 1
NORVANE MICROSYSTEMS
NV-310 single axis yaw rate gyroscope
Product specification NV310-PS-006, Revision F, effective 04/18/2022
1. Description
The NV-310 is a tuning fork rate sensor in 60 um SOI with a separate drive ASIC. The resonator runs in a vacuum
cavity formed by wafer level bonding. The drive mode is held at constant amplitude by an automatic gain control
(AGC) loop.
Figure 1. Section through capped die, not to scale.
2. Electrical and mechanical, 25 C unless noted
Parameter
Value
Note
Full scale rate
+/- 150 deg/s
Bias instability
4 deg/h typical
at drive Q above 15,000
Drive frequency
17.8 kHz typical
Drive Q at final test
30,000 minimum, 37,000 typical
Minimum drive Q for lock
8,000
loop drops out below this
AGC output
V (mV) = 1.875 x 10^7 / Q
linear in 1/Q
AGC at rail
2,344 mV
equals Q = 8,000
AGC temperature coefficient
+0.19 % per C, reference 25 C
constant cavity gas content
Operating temperature
-40 to +85 C

--- page 2 of 2 ---
NV310-PS-006 Rev F   Norvane Microsystems   Confidential to customer
Page 2
3. Construction
Item
Value
Note
Die size, step
3.0 x 3.0 mm
150 mm wafers
Cavity volume
0.20 mm3
Seal
Au-Si eutectic ring, 80 um wide
perimeter 9.6 mm
Cavity pressure as bonded
0.03 mbar maximum
N2 equivalent by Q
Getter
Zr alloy thin film, 1.0 x 1.2 mm
non-evaporable
Getter capacity
0.20 mbar.cm3 per cm2
N2 at 25 C, after 430 C / 45 min activation
Getter activation
in situ, during cap bond
Seal ring overlap
70 um nominal, 50 um minimum
step coverage check on 5 sites per wafer
Cap shear
45 MPa minimum
MIL-STD-883, TM 2019
4. Q against cavity pressure
Measured on five vented-cap parts in a vacuum chamber, dry nitrogen, 25 C. Mean of five.
P (mbar)
Drive Q
0.001
58,730
0.003
54,480
0.01
46,230
0.02
37,410
0.03
31,520
0.05
23,980
0.1
14,880
0.2
8,560
0.3
5,980
0.5
3,800
1
1,937
2
982
5. Screening and lot acceptance
Test
Condition
Sample / limit
Final test drive Q
25 C, ATE, about 2 to 4 weeks after bond
100 %, 30,000 min
Fine leak
MIL-STD-883 TM 1014, He bomb, 60 psig, 2 h, 1 h max
dwell
45 per lot, reject above 5 x 10^-8
atm.cc/s He
Gross leak
TM 1014, fluorocarbon
45 per lot, no bubbles
Die shear
TM 2019
5 per wafer
6. Storage and handling
Store at -40 to +60 C. No limit on shelf life is stated. Do not apply external pressure above 10 bar absolute to the
capped die.
```

## Norvane\_8D\_26-0417.docx

[Open the file](inputs/Norvane_8D_26-0417.docx) · Word document, 120 KB

#### 8D Report 26-0417

Norvane Microsystems, Quality Assurance

| Customer        | Echeconnee Guidance Systems, Perry, GA                   |
|-----------------|----------------------------------------------------------|
| Part            | NV-310 gyroscope, in EG4 steering module                 |
| Complaint       | Loss of drive lock in the field (fault E41)              |
| Opened / issued | 08/24/2026 / 10/09/2026                                  |
| Status          | Waiting for customer acceptance, requested by 12/04/2026 |

##### D1 Team

Randy Coleman (Quality, lead), Susan Payne (Bond process), Guadalupe Reyes (Device test), Jacqueline Rose (Reliability).

##### D2 Problem description

Through 09/30/2026 the customer has confirmed 60 gyroscopes that no longer lock. Drive Q has fallen below 8,000. Parts worked normally until shortly before the fault in every case where a history exists. Returns by cap bond recipe:

| **Recipe** | **In production** | **Modules fielded** | **Confirmed E41 returns** | **Rate** |
|------------|-------------------|---------------------|---------------------------|----------|
| BR-12      | to June 2024      | 2,954               | 41                        | 1.4 %    |
| BR-14      | from July 2024    | 3,006               | 19                        | 0.6 %    |

Among BR-12 lots, returns are highest in G2305 (5), G2310 (4) and G2329 (4). One BR-14 lot, G2437, also has 4. Nine of the returned die were traced to wafer position and no pattern was seen.

##### D3 Containment

Remaining BR-12 stock at Norvane was scrapped on 09/18/2026. We recommend that the customer replace fielded modules from lots G2305, G2310 and G2329 at the next convenient service. No action is proposed for other lots.

##### D4 Root cause

Root cause is outgassing of methane inside the cavity. Organic residue on the cap wafer breaks down slowly and releases methane, which the getter does not pump at use temperature. Pressure rises, gas damping rises and Q falls.

A leak through the seal ring was considered and ruled out for these reasons:

- Every lot passed helium fine leak to MIL-STD-883 TM 1014. 50 lots, 2,250 parts, no rejects.

- Three drifting parts opened at an outside laboratory in July showed methane and argon. Nitrogen and oxygen were below detection in all three. Air is 99 % nitrogen and oxygen, so air did not get in.

- The drift speeds up with temperature in storage (Legs A to C of RL-25-188), as expected for a chemical source.

The early drift rate in Legs A to C gives an activation energy of 0.68 eV. From 125 C to a use temperature of 40 C the acceleration factor is 226, so the 2,000 h completed at 125 C stand for about 51 years in service. None of the 135 parts lost lock.

Ten parts in Legs A to C drifted more than the rest. They were treated as handling outliers and left out of the fit. Leg D (8 bar pressure vessel) is not used. Twelve of its 48 parts lost lock without warning, which we put down to flexing of the cap under external pressure. That does not happen in service.

(picture)

Figure 1. Left, Arrhenius fit. Right, drift of the 95th percentile module from the September telemetry sample, carried forward in a straight line to the lock limit.

##### D5 Permanent corrective action

Recipe BR-14 (ECN 24-118) bonds at 390 C for 25 min instead of 430 C for 45 min, at higher force. It was introduced to reduce seal ring squeeze-out and bow. It also reduces the thermal breakdown of residue. In fielded modules the 95th percentile drift rate is 34 % lower with BR-14.

|                                               | **BR-12**    | **BR-14**   |
|-----------------------------------------------|--------------|-------------|
| 95th percentile drift of 1/Q, per year        | 10.2 x 10^-6 | 6.8 x 10^-6 |
| Projected time to lock limit, 95th percentile | 9.6 years    | 14.6 years  |
| Customer service life requirement             | 8 years      | 8 years     |

##### D6 Validation

E41 returns are down from 1.4 % with BR-12 to 0.6 % with BR-14. Both drift and returns confirm the action.

##### D7 Prevention

BR-14 is frozen as the only released recipe. All 2027 shipments to Echeconnee will be BR-14. Residue inspection of cap wafers moves from 1 to 3 per lot.

##### D8 Closure

On acceptance Norvane will ship 250 BR-14 gyroscopes free of charge for module rebuild, ready the week of 01/11/2027.

| Norvane approval    | R. Coleman, 10/09/2026 |
|---------------------|------------------------|
| Customer acceptance | Name: Date:            |

## RH-MAC-26-2207\_residual\_gas.pdf

[Open the file](inputs/RH-MAC-26-2207_residual_gas.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
RH-MAC-26-2207   Results relate only to the items tested.
Page 1
Ridgeway Harmon Testing & Inspection
Microelectronics Laboratory, Macon, Georgia
Laboratory report RH-MAC-26-2207
Client
Echeconnee Guidance Systems, Perry, GA (D. Delgado)
Items
12 vacuum-capped gyroscope die, Norvane NV-310
Method
Residual gas analysis by cap puncture in UHV, quadrupole MS, calibrated small-volume orifice
Opened
10/28/2026 to 10/30/2026
Reported
11/02/2026, F. Ramirez (f.ramirez@ridgewayharmon.com)
1. Samples
No.
Gyro SN
Lot
Source
Drive Q at 25 C, unopened
1
N3052636
G2301
Norvane retained sample, never mounted
34,040
2
N3052744
G2608
Norvane retained sample, never mounted
38,180
3
N3060619
G2411
RL-25-188 Leg A, 2000 h at 125 C
29,170
4
N3064883
G2434
RL-25-188 Leg A, 2000 h at 125 C
26,490
5
N3010662
G2245
Pulled from machine 10/12/26, still locking
16,750
6
N3010938
G2245
Pulled from machine 10/12/26, still locking
15,690
7
N3023984
G2430
Pulled from machine 10/12/26, still locking
24,930
8
N3023778
G2430
Pulled from machine 10/12/26, still locking
23,790
9
N3013924
G2317
Field return, E41, removed 09/27/26
no lock
10
N3014188
G2317
Field return, E41, removed 09/29/26
no lock
11
N3029803
G2517
Field return, E41, removed 09/29/26
no lock
12
N3030918
G2525
Field return, E41, removed 10/09/26
no lock
2. Results
Partial pressures in the cavity at 25 C, in mbar. Cavity volume taken as 0.20 mm3 from the client’s drawing. “nd”
means below the detection limit: 0.0010 mbar for N2, O2, H2O, CO and He, 0.0003 mbar for the rest.
No.
Total
N2
O2
Ar
CH4
H2
CO2
H2O
He
1
0.0275
nd
nd
0.0078
0.0192
0.0005
nd
nd
nd
2
0.0211
nd
nd
0.0067
0.0138
0.0005
nd
nd
nd
3
0.0481
nd
nd
0.0064
0.0407
0.0009
nd
nd
nd
4
0.0511
nd
nd
0.0067
0.0435
0.0009
nd
nd
nd
5
0.0808
nd
nd
0.0653
0.0150
0.0005
nd
nd
nd
6
0.0841
nd
nd
0.0661
0.0175
0.0005
nd
nd
nd
7
0.0451
nd
nd
0.0319
0.0126
0.0005
nd
nd
nd
8
0.0505
nd
nd
0.0301
0.0199
0.0005
nd
nd
nd
9
0.628
0.475
0.0325
0.102
0.0168
0.0005
nd
nd
nd
10
0.511
0.382
0.0224
0.0894
0.0170
0.0005
nd
nd
nd
11
0.683
0.598
0.0245
0.0437
0.0166
0.0005
nd
nd
nd
12
0.524
0.455
0.0082
0.0433
0.0166
0.0005
nd
nd
nd

--- page 2 of 2 ---
RH-MAC-26-2207   Results relate only to the items tested.
Page 2
3. Notes
System background was run before each die and subtracted. Expanded uncertainty (k = 2) is 10 % of value, or the
detection limit if larger. Samples 9 to 12 were examined at 50x before opening. No cap cracks, chips or seal ring
damage were seen and the lids were intact in infrared.
A valve blank and a nitrogen check standard were run at the start and end of each day, both in control. One further
blank was run after sample 9 because of its high total, also in control.
The laboratory was asked for composition only. No opinion on the source of the gas is given in this report.
```

## fleet\_register\_2026-11-09.csv

[Open the file](inputs/fleet_register_2026-11-09.csv) · CSV table, 515 KB

| module\_sn | gyro\_sn | build\_date | install\_date | dealer | county | machine | connected | status | removed\_date |
|---|---|---|---|---|---|---|---|---|---|
| EG4-20111 | N3010822 | 2022-12-20 | 2023-01-21 | Pennyroyal Tractor - Cordele | Crisp | Picker | N | Active |   |
| EG4-20114 | N3010909 | 2022-12-20 | 2023-01-22 | Tift Farm Center | Tift | Tractor | Y | Active |   |
| EG4-20115 | N3010662 | 2022-12-22 | 2023-01-25 | Sowega Implement Co | Colquitt | Tractor | Y | Removed | 2026-10-12 |
| EG4-20117 | N3010563 | 2022-12-22 | 2023-01-22 | Sowega Implement Co | Worth | Picker | Y | Active |   |
| EG4-20120 | N3010474 | 2022-12-22 | 2023-02-01 | Tift Farm Center | Tift | Tractor | Y | Active |   |
| EG4-20123 | N3010510 | 2022-12-24 | 2023-01-24 | Hardaway Implement | Peach | Sprayer | Y | Active |   |
| EG4-20124 | N3010708 | 2022-12-25 | 2023-02-02 | Tift Farm Center | Turner | Sprayer | N | Active |   |
| EG4-20126 | N3010817 | 2022-12-26 | 2023-01-28 | Hardaway Implement | Houston | Tractor | Y | Active |   |
| EG4-20129 | N3010770 | 2022-12-27 | 2023-02-01 | Chattahoochee Valley Eqpt | Seminole | Sprayer | Y | Active |   |
| EG4-20132 | N3010482 | 2022-12-27 | 2023-02-08 | Hardaway Implement | Houston | Sprayer | Y | Active |   |
| EG4-20133 | N3010557 | 2022-12-28 | 2023-02-07 | Big Indian Equipment | Pulaski | Combine | Y | Active |   |
| EG4-20135 | N3010534 | 2022-12-28 | 2023-02-10 | Big Indian Equipment | Pulaski | Combine | Y | Active |   |
| EG4-20137 | N3010458 | 2022-12-29 | 2023-02-09 | Hardaway Implement | Houston | Combine | Y | Active |   |
| EG4-20138 | N3010523 | 2022-12-30 | 2023-02-09 | Tift Farm Center | Tift | Combine | Y | Active |   |
| EG4-20141 | N3010571 | 2022-12-31 | 2023-02-17 | Flint Ag &amp; Turf | Macon | Combine | Y | Active |   |
| EG4-20144 | N3010944 | 2022-12-31 | 2023-02-05 | Pennyroyal Tractor - Cordele | Crisp | Tractor | Y | Active |   |
| EG4-20146 | N3010483 | 2023-01-01 | 2023-02-13 | Chattahoochee Valley Eqpt | Early | Tractor | Y | Active |   |
| EG4-20148 | N3010885 | 2023-01-01 | 2023-02-17 | Big Indian Equipment | Pulaski | Combine | Y | Active |   |
| EG4-20150 | N3010626 | 2023-01-02 | 2023-02-23 | Flint Ag &amp; Turf | Macon | Picker | Y | Active |   |
| EG4-20151 | N3010827 | 2023-01-03 | 2023-02-17 | Tift Farm Center | Tift | Tractor | Y | Active |   |
| EG4-20154 | N3010545 | 2023-01-04 | 2023-02-25 | Sowega Implement Co | Decatur | Picker | Y | Active |   |
| EG4-20155 | N3010777 | 2023-01-04 | 2023-02-28 | Sowega Implement Co | Decatur | Combine | Y | Active |   |
| EG4-20156 | N3010704 | 2023-01-05 | 2023-02-21 | Sowega Implement Co | Decatur | Sprayer | N | Active |   |
| EG4-20157 | N3010794 | 2023-01-05 | 2023-02-22 | Sowega Implement Co | Colquitt | Combine | Y | Active |   |
| EG4-20160 | N3010606 | 2023-01-06 | 2023-02-19 | Chattahoochee Valley Eqpt | Seminole | Tractor | Y | Active |   |
| EG4-20163 | N3010941 | 2023-01-07 | 2023-03-07 | Flint Ag &amp; Turf | Sumter | Sprayer | Y | Active |   |
| EG4-20165 | N3010646 | 2023-01-08 | 2023-02-23 | Tift Farm Center | Tift | Picker | Y | Active |   |
| EG4-20167 | N3010765 | 2023-01-08 | 2023-03-03 | Big Indian Equipment | Pulaski | Tractor | N | Active |   |
| EG4-20169 | N3010587 | 2023-01-09 | 2023-03-06 | Sowega Implement Co | Mitchell | Picker | Y | Active |   |
| EG4-20170 | N3010753 | 2023-01-09 | 2023-03-12 | Tift Farm Center | Turner | Sprayer | Y | Active |   |
| EG4-20172 | N3010773 | 2023-01-10 | 2023-02-28 | Big Indian Equipment | Bleckley | Combine | Y | Active |   |
| EG4-20173 | N3010451 | 2023-01-10 | 2023-03-14 | Chattahoochee Valley Eqpt | Seminole | Picker | Y | Active |   |
| EG4-20174 | N3010666 | 2023-01-13 | 2023-03-07 | Flint Ag &amp; Turf | Macon | Tractor | Y | Active |   |
| EG4-20177 | N3010800 | 2023-01-14 | 2023-03-08 | Sowega Implement Co | Decatur | Combine | Y | Active |   |
| EG4-20178 | N3010652 | 2023-01-14 | 2023-03-20 | Flint Ag &amp; Turf | Sumter | Tractor | Y | Active |   |
| EG4-20181 | N3010787 | 2023-01-15 | 2023-03-17 | Flint Ag &amp; Turf | Sumter | Tractor | Y | Active |   |
| EG4-20182 | N3010436 | 2023-01-16 | 2023-03-15 | Pennyroyal Tractor - Vienna | Dooly | Tractor | Y | Removed | 2026-08-08 |
| EG4-20184 | N3010701 | 2023-01-17 | 2023-03-30 | Tift Farm Center | Turner | Combine | Y | Active |   |
| EG4-20187 | N3010871 | 2023-01-18 | 2023-03-27 | Flint Ag &amp; Turf | Macon | Tractor | Y | Removed | 2025-07-14 |
| EG4-20188 | N3010574 | 2023-01-18 | 2023-03-29 | Flint Ag &amp; Turf | Sumter | Tractor | Y | Active |   |
| EG4-20191 | N3011062 | 2023-01-18 | 2023-02-19 | Big Indian Equipment | Bleckley | Picker | Y | Active |   |
| EG4-20192 | N3010721 | 2023-01-20 | 2023-04-03 | Hardaway Implement | Houston | Tractor | Y | Active |   |
| EG4-20195 | N3010654 | 2023-01-21 | 2023-04-05 | Hardaway Implement | Peach | Combine | Y | Active |   |
| EG4-20197 | N3010430 | 2023-01-22 | 2023-03-31 | Big Indian Equipment | Pulaski | Tractor | Y | Active |   |
| EG4-20198 | N3010493 | 2023-01-22 | 2023-03-30 | Hardaway Implement | Houston | Sprayer | Y | Active |   |
| EG4-20199 | N3010548 | 2023-01-22 | 2023-04-11 | Big Indian Equipment | Pulaski | Sprayer | Y | Active |   |
| EG4-20200 | N3010818 | 2023-01-22 | 2023-04-11 | Sowega Implement Co | Colquitt | Picker | Y | Active |   |
| EG4-20202 | N3011189 | 2023-01-23 | 2023-02-27 | Pennyroyal Tractor - Cordele | Crisp | Tractor | Y | Active |   |
| EG4-20204 | N3010837 | 2023-01-24 | 2023-04-08 | Sowega Implement Co | Worth | Picker | Y | Active |   |
| EG4-20207 | N3010982 | 2023-01-24 | 2023-03-02 | Flint Ag &amp; Turf | Macon | Sprayer | Y | Active |   |
| EG4-20210 | N3010938 | 2023-01-25 | 2023-04-14 | Sowega Implement Co | Worth | Combine | Y | Removed | 2026-10-12 |
| EG4-20211 | N3010735 | 2023-01-25 | 2023-04-11 | Sowega Implement Co | Decatur | Picker | Y | Active |   |
| EG4-20213 | N3010789 | 2023-01-25 | 2023-04-08 | Hardaway Implement | Houston | Tractor | Y | Active |   |
| EG4-20215 | N3010860 | 2023-01-26 | 2023-04-13 | Pennyroyal Tractor - Cordele | Crisp | Combine | Y | Active |   |
| EG4-20216 | N3010528 | 2023-01-26 | 2023-04-20 | Chattahoochee Valley Eqpt | Seminole | Picker | Y | Active |   |
| EG4-20217 | N3010975 | 2023-01-27 | 2023-03-01 | Big Indian Equipment | Pulaski | Picker | Y | Active |   |
| EG4-20218 | N3010598 | 2023-01-27 | 2023-04-07 | Big Indian Equipment | Bleckley | Combine | Y | Active |   |
| EG4-20220 | N3010780 | 2023-01-27 | 2023-04-12 | Pennyroyal Tractor - Vienna | Dooly | Tractor | Y | Active |   |
| EG4-20223 | N3011081 | 2023-01-27 | 2023-03-07 | Chattahoochee Valley Eqpt | Seminole | Combine | Y | Active |   |

… (5,992 more rows in the original file)

## norvane\_RL-25-188\_readouts.xlsx

[Open the file](inputs/norvane_RL-25-188_readouts.xlsx) · Excel workbook, 30 KB

**Sheet: Plan**

| NV-310 reliability readouts, report set RL-25-188 |   |   |   |   |   |
|---|---|---|---|---|---|
| Leg | Condition | Ambient | n | Start | Readouts |
| A | 125 C storage | Room air, 1 bar | 45 | 10/14/2025 | to 2000 h |
| B | 105 C storage | Room air, 1 bar | 45 | 10/14/2025 | to 2000 h |
| C | 85 C storage | Room air, 1 bar | 45 | 10/14/2025 | to 2000 h |
| D | 40 C pressure vessel | Dry synthetic air (N2/O2/Ar), 8 bar absolute | 48 | 01/20/2026 | weekly to 5040 h |
| Drive Q read at 25 C on the ATE after 2 h cool down. Repeatability of one read about 0.4 % (1 sigma). |   |   |   |   |   |
| NL = no drive lock, AGC at rail. |   |   |   |   |   |
| Legs A to C are normal production pulls. Leg D was added at the customer's request. Half of the Leg D parts were pulled from finished stock because Q had moved since final test, the other half at random. |   |   |   |   |   |
| No parts opened. |   |   |   |   |   |

**Sheet: Leg A 125C**

| Gyro SN | Lot | Recipe | Wafer | die\_x | die\_y | Final test date | Q final test | Q 0 h | Q 48 h | Q 168 h | Q 336 h | Q 500 h | Q 750 h | Q 1000 h | Q 1500 h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N3060004 | G2406 | BR-12 | 9 | 3 | 21 | 2024-02-25 | 37200 | 27910 | 26220 | 23580 | 22230 | 21710 | 21330 | 21130 | 21040 |
| N3060219 | G2406 | BR-12 | 12 | -8 | -7 | 2024-02-26 | 38100 | 37130 | 34260 | 29700 | 27450 | 26600 | 26090 | 25900 | 25770 |
| N3060486 | G2406 | BR-12 | 6 | 1 | -5 | 2024-02-29 | 36920 | 36270 | 33550 | 30010 | 28170 | 27410 | 27050 | 26870 | 26590 |
| N3060510 | G2406 | BR-12 | 11 | 2 | -19 | 2024-02-25 | 36670 | 35980 | 33210 | 28550 | 26570 | 25510 | 25200 | 24920 | 25040 |
| N3060538 | G2406 | BR-12 | 6 | -12 | 10 | 2024-02-26 | 37330 | 36550 | 33780 | 29710 | 27510 | 26950 | 26250 | 26250 | 26040 |
| N3060619 | G2411 | BR-12 | 5 | 18 | 0 | 2024-03-30 | 41060 | 40160 | 37100 | 32910 | 30740 | 29770 | 29250 | 29120 | 29100 |
| N3060828 | G2411 | BR-12 | 11 | -12 | -9 | 2024-03-24 | 34590 | 33750 | 31610 | 28060 | 25810 | 25100 | 24740 | 24540 | 24510 |
| N3061013 | G2411 | BR-12 | 11 | -2 | 8 | 2024-04-06 | 39170 | 38400 | 34800 | 30100 | 27320 | 26550 | 25940 | 25710 | 25790 |
| N3061261 | G2415 | BR-12 | 2 | 8 | -10 | 2024-04-28 | 37590 | 36970 | 33830 | 29790 | 27520 | 26590 | 26260 | 25890 | 25840 |
| N3061614 | G2415 | BR-12 | 8 | 15 | 11 | 2024-05-04 | 39160 | 38170 | 35240 | 31450 | 28910 | 28140 | 27680 | 27440 | 27500 |
| N3061916 | G2419 | BR-12 | 10 | 22 | 5 | 2024-05-29 | 34750 | 34380 | 31850 | 28480 | 26780 | 26070 | 25270 | 25340 | 25550 |
| N3061990 | G2426 | BR-12 | 6 | -22 | 4 | 2024-07-12 | 38990 | 38630 | 35150 | 30840 | 28280 | 27420 | 26690 | 26510 | 26500 |
| N3062348 | G2426 | BR-12 | 12 | 7 | -14 | 2024-07-15 | 36130 | 35560 | 33290 | 30000 | 28110 | 26990 | 26910 | 26870 | 26470 |
| N3062577 | G2426 | BR-12 | 7 | -1 | -18 | 2024-07-13 | 37290 | 36680 | 33970 | 30210 | 28020 | 27290 | 26580 | 26180 | 26700 |
| N3062669 | G2426 | BR-12 | 10 | 1 | 11 | 2024-07-18 | 35780 | 35220 | 32430 | 28910 | 26760 | 25980 | 25550 | 25400 | 25370 |
| N3062700 | G2430 | BR-14 | 7 | 13 | -2 | 2024-08-08 | 34300 | 33880 | 31180 | 28100 | 26180 | 25180 | 24800 | 24920 | 24840 |
| N3063263 | G2430 | BR-14 | 1 | 10 | -5 | 2024-08-13 | 34970 | 34430 | 32450 | 29490 | 27800 | 27380 | 26760 | 26530 | 26590 |
| N3063334 | G2430 | BR-14 | 5 | -14 | -10 | 2024-08-15 | 39380 | 38730 | 35720 | 31830 | 29570 | 28460 | 28040 | 28060 | 27920 |
| N3063525 | G2430 | BR-14 | 5 | -10 | 12 | 2024-08-15 | 37510 | 37010 | 33900 | 29860 | 27640 | 26560 | 26190 | 26110 | 26190 |
| N3063921 | G2430 | BR-14 | 11 | -3 | -19 | 2024-08-04 | 36010 | 30180 | 28100 | 25300 | 23650 | 23170 | 22700 | 22500 | 22310 |
| N3064883 | G2434 | BR-14 | 11 | -5 | -18 | 2024-09-08 | 38590 | 38210 | 34930 | 30590 | 27960 | 27310 | 26770 | 26760 | 26390 |
| N3065044 | G2434 | BR-14 | 3 | -8 | 5 | 2024-09-05 | 37700 | 37340 | 34720 | 31090 | 28830 | 27910 | 27530 | 27230 | 27350 |
| N3065065 | G2437 | BR-14 | 2 | 14 | -4 | 2024-10-07 | 36600 | 35940 | 33320 | 28980 | 26700 | 25760 | 25420 | 25490 | 25360 |
| N3065069 | G2437 | BR-14 | 3 | 11 | -20 | 2024-10-10 | 35580 | 35040 | 32480 | 28930 | 27180 | 26490 | 26090 | 25950 | 25790 |
| N3065094 | G2442 | BR-14 | 9 | 17 | -11 | 2024-11-11 | 37890 | 31150 | 28710 | 25440 | 23440 | 22810 | 22360 | 22280 | 21990 |
| N3065293 | G2442 | BR-14 | 7 | -10 | 18 | 2024-11-09 | 38320 | 37680 | 34700 | 30580 | 28170 | 27230 | 26770 | 26680 | 26660 |
| N3065445 | G2442 | BR-14 | 5 | 4 | 16 | 2024-10-31 | 34960 | 34620 | 32230 | 29250 | 27420 | 26670 | 26380 | 26230 | 26290 |
| N3065740 | G2442 | BR-14 | 1 | -3 | -19 | 2024-11-02 | 38430 | 37910 | 34520 | 30320 | 27710 | 26780 | 26480 | 26190 | 26130 |
| N3066128 | G2442 | BR-14 | 5 | 22 | 5 | 2024-10-31 | 36860 | 36600 | 33050 | 28640 | 26050 | 25140 | 24670 | 24620 | 24460 |
| N3066470 | G2446 | BR-14 | 9 | 9 | -15 | 2024-11-28 | 35580 | 35320 | 32850 | 29330 | 27130 | 26320 | 25760 | 25930 | 25890 |
| N3066515 | G2446 | BR-14 | 1 | -16 | -5 | 2024-12-01 | 34530 | 34630 | 31480 | 28000 | 26000 | 25090 | 24870 | 24720 | 24930 |
| N3066789 | G2446 | BR-14 | 6 | -4 | 21 | 2024-12-02 | 35620 | 35080 | 32840 | 29420 | 27390 | 26780 | 26400 | 26260 | 26180 |
| N3066868 | G2446 | BR-14 | 6 | 4 | -2 | 2024-12-06 | 38690 | 38190 | 35030 | 30550 | 28070 | 27260 | 26880 | 26510 | 26470 |
| N3066913 | G2446 | BR-14 | 1 | 0 | 3 | 2024-12-09 | 39600 | 39200 | 35950 | 31800 | 29290 | 28240 | 27960 | 27560 | 27540 |
| N3067048 | G2446 | BR-14 | 2 | 15 | -5 | 2024-12-06 | 33170 | 32850 | 30540 | 27240 | 25470 | 24780 | 24400 | 24170 | 24170 |
| N3067704 | G2446 | BR-14 | 8 | 6 | -6 | 2024-12-04 | 39350 | 38850 | 35400 | 30930 | 28380 | 27400 | 26900 | 26720 | 26560 |
| N3068159 | G2446 | BR-14 | 12 | -5 | -9 | 2024-11-30 | 35320 | 35090 | 32410 | 28730 | 26480 | 25840 | 25380 | 25300 | 25280 |
| N3068260 | G2450 | BR-14 | 10 | 6 | 18 | 2025-01-02 | 37720 | 37230 | 34140 | 30410 | 28080 | 27080 | 26800 | 26610 | 26570 |
| N3068590 | G2450 | BR-14 | 2 | 17 | 11 | 2025-01-01 | 39620 | 33770 | 31440 | 27810 | 25610 | 25240 | 24730 | 24600 | 24320 |
| N3068845 | G2450 | BR-14 | 1 | -11 | 5 | 2025-01-03 | 35720 | 35430 | 33110 | 29520 | 27480 | 26630 | 26290 | 26070 | 25960 |
| N3068970 | G2502 | BR-14 | 1 | 13 | 9 | 2025-01-29 | 36780 | 36310 | 33720 | 29900 | 27650 | 27010 | 26390 | 26350 | 26500 |
| N3069159 | G2502 | BR-14 | 11 | 7 | 19 | 2025-01-26 | 40030 | 39950 | 36240 | 31950 | 29300 | 28330 | 27580 | 27710 | 27670 |
| N3069394 | G2505 | BR-14 | 5 | 8 | -12 | 2025-02-18 | 35460 | 35380 | 32840 | 29500 | 27810 | 26920 | 26250 | 26390 | 26450 |
| N3069415 | G2505 | BR-14 | 2 | 0 | 12 | 2025-02-23 | 39700 | 39210 | 36300 | 32370 | 30350 | 29240 | 28960 | 28640 | 28640 |
| N3069977 | G2505 | BR-14 | 4 | 21 | -1 | 2025-02-27 | 37410 | 34150 | 31490 | 27910 | 26080 | 25300 | 24690 | 24600 | 24550 |

… (more columns in the original file)

**Sheet: Leg B 105C**

| Gyro SN | Lot | Recipe | Wafer | die\_x | die\_y | Final test date | Q final test | Q 0 h | Q 48 h | Q 168 h | Q 336 h | Q 500 h | Q 750 h | Q 1000 h | Q 1500 h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N3060292 | G2406 | BR-12 | 10 | 2 | -2 | 2024-03-04 | 37030 | 35960 | 35400 | 33360 | 31360 | 29930 | 28580 | 27900 | 26630 |
| N3060791 | G2406 | BR-12 | 4 | -17 | 1 | 2024-03-06 | 39420 | 38290 | 37130 | 34870 | 32620 | 30890 | 29330 | 28320 | 27130 |
| N3061120 | G2406 | BR-12 | 9 | 17 | -9 | 2024-03-04 | 40030 | 38970 | 38140 | 36030 | 34520 | 33070 | 31500 | 30680 | 29610 |
| N3061195 | G2415 | BR-12 | 1 | -2 | -7 | 2024-04-30 | 38020 | 37690 | 36450 | 34460 | 32720 | 31620 | 29820 | 28720 | 28120 |
| N3061287 | G2415 | BR-12 | 3 | -4 | 9 | 2024-05-05 | 38650 | 37910 | 37030 | 34760 | 32680 | 31620 | 30100 | 28970 | 27950 |
| N3061583 | G2415 | BR-12 | 8 | 20 | 7 | 2024-05-03 | 37420 | 37120 | 36050 | 33740 | 31690 | 30260 | 28790 | 27800 | 26740 |
| N3061626 | G2419 | BR-12 | 1 | -2 | -8 | 2024-05-26 | 37360 | 37240 | 35870 | 34360 | 32540 | 31390 | 29770 | 29110 | 28130 |
| N3061835 | G2419 | BR-12 | 12 | -9 | 14 | 2024-05-29 | 38820 | 38430 | 37030 | 35470 | 33420 | 31790 | 30130 | 29470 | 28210 |
| N3061974 | G2419 | BR-12 | 11 | -8 | -15 | 2024-06-01 | 39870 | 39190 | 37890 | 35930 | 33260 | 31930 | 30230 | 29260 | 28140 |
| N3062138 | G2423 | BR-12 | 9 | 3 | 3 | 2024-06-19 | 41720 | 40920 | 39630 | 37090 | 34490 | 33100 | 31370 | 30160 | 29230 |
| N3062297 | G2423 | BR-12 | 2 | 5 | -16 | 2024-06-15 | 37230 | 36480 | 35490 | 33440 | 31590 | 30020 | 28710 | 27960 | 26780 |
| N3062685 | G2423 | BR-12 | 5 | -22 | -3 | 2024-06-28 | 38830 | 38150 | 37280 | 35590 | 33420 | 31980 | 30780 | 29680 | 28700 |
| N3062736 | G2426 | BR-12 | 7 | -9 | -11 | 2024-07-17 | 39480 | 38660 | 37600 | 35420 | 33250 | 31850 | 30180 | 29070 | 27740 |
| N3062914 | G2426 | BR-12 | 10 | -4 | -6 | 2024-07-14 | 37450 | 36740 | 35890 | 34100 | 31740 | 30210 | 28640 | 27970 | 26800 |
| N3063027 | G2426 | BR-12 | 4 | 12 | 11 | 2024-07-15 | 37100 | 36160 | 34840 | 32690 | 30180 | 28640 | 27120 | 26000 | 24880 |
| N3063363 | G2426 | BR-12 | 7 | -4 | 18 | 2024-07-09 | 36540 | 35890 | 35050 | 32820 | 31180 | 29630 | 28360 | 27490 | 26250 |
| N3063526 | G2426 | BR-12 | 8 | 13 | -11 | 2024-07-09 | 39680 | 39600 | 38110 | 35910 | 33990 | 32390 | 30790 | 29780 | 28700 |
| N3063664 | G2426 | BR-12 | 11 | 11 | -15 | 2024-07-09 | 38680 | 38260 | 37300 | 35260 | 33520 | 32420 | 30740 | 29980 | 29190 |
| N3063689 | G2434 | BR-14 | 12 | -16 | 4 | 2024-09-09 | 35850 | 35240 | 34000 | 31790 | 29700 | 28190 | 26750 | 25880 | 24930 |
| N3063693 | G2434 | BR-14 | 10 | -13 | 0 | 2024-09-14 | 35010 | 34520 | 33490 | 31980 | 30120 | 28820 | 27480 | 26630 | 25990 |
| N3063924 | G2434 | BR-14 | 10 | -1 | -5 | 2024-09-06 | 37530 | 36850 | 36540 | 34520 | 33050 | 31600 | 30460 | 29510 | 28640 |
| N3064093 | G2434 | BR-14 | 9 | 11 | 11 | 2024-09-11 | 37830 | 37160 | 36450 | 34250 | 32220 | 30740 | 29160 | 28110 | 27190 |
| N3064121 | G2437 | BR-14 | 2 | 14 | -9 | 2024-10-02 | 37180 | 36660 | 35890 | 33610 | 32010 | 30540 | 29050 | 27880 | 26990 |
| N3064585 | G2437 | BR-14 | 3 | 5 | 15 | 2024-10-10 | 37490 | 36920 | 35840 | 33340 | 31590 | 29990 | 28270 | 27560 | 26350 |
| N3064635 | G2437 | BR-14 | 3 | 16 | -2 | 2024-10-07 | 37750 | 37240 | 36340 | 34560 | 32580 | 31100 | 29800 | 28690 | 27950 |
| N3064675 | G2437 | BR-14 | 8 | -10 | -2 | 2024-10-01 | 36200 | 35730 | 35060 | 33030 | 30850 | 29570 | 28330 | 27390 | 26510 |
| N3065015 | G2442 | BR-14 | 11 | -15 | 1 | 2024-10-29 | 36080 | 35790 | 34960 | 32610 | 30770 | 29600 | 28160 | 27210 | 26260 |
| N3065290 | G2442 | BR-14 | 2 | 1 | -16 | 2024-10-31 | 37530 | 37220 | 36410 | 34110 | 32380 | 30840 | 29650 | 28820 | 27750 |
| N3065726 | G2442 | BR-14 | 5 | -4 | 10 | 2024-10-30 | 39710 | 39230 | 38000 | 35730 | 33440 | 32290 | 30460 | 29400 | 28400 |
| N3066013 | G2442 | BR-14 | 1 | -11 | 15 | 2024-11-05 | 41370 | 40550 | 39470 | 36650 | 34260 | 32850 | 30930 | 29640 | 28490 |
| N3066393 | G2446 | BR-14 | 11 | -5 | -11 | 2024-11-27 | 39300 | 38700 | 37480 | 35190 | 32720 | 30960 | 29330 | 28520 | 27340 |
| N3066683 | G2446 | BR-14 | 6 | 3 | 18 | 2024-12-10 | 37920 | 37760 | 36400 | 35260 | 33290 | 32270 | 30800 | 30350 | 29220 |
| N3066712 | G2450 | BR-14 | 5 | -9 | -19 | 2024-12-31 | 38630 | 37950 | 37220 | 34740 | 32190 | 30590 | 28940 | 28020 | 26830 |
| N3067189 | G2450 | BR-14 | 2 | -16 | -15 | 2024-12-26 | 33420 | 33140 | 32170 | 30510 | 28880 | 27550 | 26350 | 25510 | 24780 |
| N3067382 | G2450 | BR-14 | 5 | 18 | 4 | 2024-12-27 | 37430 | 36840 | 36120 | 33860 | 31690 | 30010 | 28830 | 27920 | 26690 |
| N3067493 | G2450 | BR-14 | 12 | -23 | 2 | 2024-12-28 | 36500 | 36060 | 35010 | 33540 | 31570 | 30090 | 29060 | 27950 | 27190 |
| N3067618 | G2450 | BR-14 | 10 | -3 | 19 | 2024-12-26 | 37510 | 37340 | 36220 | 34830 | 32870 | 31400 | 30230 | 29290 | 28460 |
| N3067999 | G2450 | BR-14 | 2 | -6 | 15 | 2024-12-31 | 40080 | 36670 | 35790 | 33450 | 31420 | 30040 | 28330 | 27370 | 26440 |
| N3068311 | G2502 | BR-14 | 10 | -4 | 22 | 2025-01-24 | 35330 | 34880 | 33970 | 31800 | 29770 | 28110 | 26660 | 25740 | 24850 |
| N3068602 | G2502 | BR-14 | 5 | 6 | -18 | 2025-01-30 | 38190 | 37720 | 36750 | 34320 | 32460 | 30640 | 29030 | 28250 | 27220 |
| N3068912 | G2502 | BR-14 | 2 | -10 | 8 | 2025-01-21 | 36090 | 35740 | 34690 | 32780 | 30810 | 29670 | 27930 | 27370 | 26570 |
| N3069175 | G2502 | BR-14 | 10 | 4 | 13 | 2025-01-31 | 40550 | 40350 | 38890 | 36550 | 34060 | 32330 | 30640 | 29770 | 28490 |
| N3069527 | G2505 | BR-14 | 3 | 12 | -5 | 2025-02-15 | 37900 | 37390 | 36590 | 34660 | 32310 | 30970 | 29530 | 28490 | 27390 |
| N3069687 | G2505 | BR-14 | 6 | -7 | 4 | 2025-02-25 | 38330 | 38050 | 37210 | 34980 | 33160 | 31710 | 30380 | 29310 | 28710 |
| N3069929 | G2505 | BR-14 | 1 | 12 | -19 | 2025-02-23 | 39640 | 38910 | 37510 | 35110 | 32700 | 31040 | 29390 | 28300 | 27150 |

… (more columns in the original file)

**Sheet: Leg C 085C**

| Gyro SN | Lot | Recipe | Wafer | die\_x | die\_y | Final test date | Q final test | Q 0 h | Q 48 h | Q 168 h | Q 336 h | Q 500 h | Q 750 h | Q 1000 h | Q 1500 h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N3060829 | G2406 | BR-12 | 9 | -3 | -13 | 2024-02-28 | 37430 | 36510 | 36210 | 35650 | 34660 | 34110 | 33230 | 32210 | 31150 |
| N3060887 | G2406 | BR-12 | 1 | 16 | -5 | 2024-02-25 | 37420 | 36530 | 36490 | 35730 | 34680 | 34270 | 33350 | 32440 | 31310 |
| N3060909 | G2411 | BR-12 | 7 | -2 | -8 | 2024-03-28 | 36260 | 35870 | 35440 | 34720 | 34390 | 33520 | 32780 | 32250 | 31210 |
| N3060949 | G2411 | BR-12 | 3 | 9 | 20 | 2024-04-06 | 39320 | 38310 | 38370 | 37120 | 36680 | 36130 | 35170 | 33980 | 32900 |
| N3061760 | G2411 | BR-12 | 2 | -9 | 7 | 2024-04-06 | 37050 | 36620 | 36290 | 35680 | 34810 | 34530 | 33220 | 32460 | 31520 |
| N3062071 | G2411 | BR-12 | 3 | -6 | -12 | 2024-03-30 | 33480 | 33060 | 32790 | 32240 | 31500 | 30950 | 30130 | 29520 | 28350 |
| N3062310 | G2411 | BR-12 | 3 | -8 | -19 | 2024-04-04 | 37670 | 36810 | 36580 | 36270 | 35610 | 35140 | 34260 | 33450 | 31920 |
| N3062501 | G2411 | BR-12 | 4 | -16 | -5 | 2024-04-02 | 38530 | 37640 | 37540 | 36870 | 36140 | 35360 | 34600 | 33740 | 32290 |
| N3063082 | G2411 | BR-12 | 12 | 5 | -6 | 2024-04-06 | 40450 | 40010 | 39580 | 38910 | 37960 | 37680 | 36610 | 35850 | 34650 |
| N3063284 | G2415 | BR-12 | 11 | -21 | 7 | 2024-05-03 | 39160 | 38180 | 38320 | 37300 | 36640 | 35730 | 34850 | 33850 | 31970 |
| N3063287 | G2415 | BR-12 | 6 | -19 | -13 | 2024-05-04 | 40490 | 39580 | 39180 | 38590 | 37590 | 36710 | 35710 | 34650 | 33130 |
| N3063288 | G2415 | BR-12 | 9 | 14 | 1 | 2024-04-28 | 35400 | 34720 | 34380 | 33860 | 32980 | 32300 | 31580 | 30960 | 29550 |
| N3063381 | G2419 | BR-12 | 11 | -10 | -11 | 2024-05-24 | 36970 | 36370 | 36380 | 35950 | 35200 | 34560 | 33660 | 33270 | 31950 |
| N3063897 | G2423 | BR-12 | 7 | -13 | -3 | 2024-06-21 | 38870 | 37590 | 37930 | 36700 | 35710 | 34940 | 33830 | 32910 | 31520 |
| N3064267 | G2423 | BR-12 | 6 | -10 | 15 | 2024-06-24 | 40420 | 39450 | 39730 | 39030 | 38090 | 37370 | 36700 | 35620 | 34360 |
| N3064621 | G2423 | BR-12 | 6 | -18 | 7 | 2024-06-20 | 35050 | 34770 | 34430 | 33540 | 33090 | 32710 | 31600 | 30870 | 29590 |
| N3064954 | G2423 | BR-12 | 9 | 12 | -17 | 2024-06-23 | 38630 | 37680 | 37520 | 37110 | 36030 | 35200 | 34290 | 33350 | 32190 |
| N3065005 | G2426 | BR-12 | 12 | -20 | 11 | 2024-07-17 | 38210 | 29070 | 28990 | 28380 | 27970 | 27210 | 26450 | 25870 | 24990 |
| N3065133 | G2426 | BR-12 | 11 | 2 | 3 | 2024-07-15 | 37060 | 36440 | 36240 | 35790 | 34970 | 34090 | 33290 | 32150 | 30950 |
| N3065237 | G2426 | BR-12 | 11 | -6 | 17 | 2024-07-18 | 37980 | 37240 | 37460 | 36590 | 35870 | 35410 | 34230 | 33740 | 32710 |
| N3065243 | G2426 | BR-12 | 5 | -12 | 10 | 2024-07-13 | 35240 | 34520 | 34670 | 33790 | 33220 | 32610 | 31790 | 31160 | 29910 |
| N3065261 | G2434 | BR-14 | 7 | -22 | 0 | 2024-09-16 | 35630 | 29430 | 29280 | 28990 | 28210 | 27720 | 27160 | 26600 | 25620 |
| N3065343 | G2434 | BR-14 | 10 | 9 | 13 | 2024-09-10 | 40450 | 40020 | 39990 | 38740 | 37710 | 37200 | 35950 | 34970 | 33520 |
| N3065612 | G2434 | BR-14 | 9 | 0 | 23 | 2024-09-14 | 37800 | 37550 | 37250 | 36590 | 36230 | 35620 | 34820 | 34130 | 33110 |
| N3065859 | G2434 | BR-14 | 8 | -13 | 19 | 2024-09-06 | 36880 | 35880 | 35970 | 35080 | 34410 | 33860 | 32900 | 31890 | 30580 |
| N3066005 | G2437 | BR-14 | 6 | -6 | 18 | 2024-09-29 | 40310 | 40000 | 39630 | 38600 | 38180 | 37290 | 36520 | 35520 | 34100 |
| N3066207 | G2442 | BR-14 | 12 | -9 | 0 | 2024-11-02 | 35510 | 35140 | 35060 | 34220 | 33680 | 33140 | 32060 | 31120 | 29960 |
| N3066520 | G2442 | BR-14 | 9 | 14 | 16 | 2024-11-01 | 35630 | 35330 | 34890 | 34520 | 33850 | 33270 | 32420 | 31950 | 30570 |
| N3066747 | G2442 | BR-14 | 11 | -21 | -10 | 2024-11-10 | 41320 | 40550 | 40530 | 39620 | 38540 | 37790 | 36740 | 35200 | 33790 |
| N3066763 | G2442 | BR-14 | 2 | 7 | -12 | 2024-11-03 | 37960 | 37530 | 36770 | 36410 | 35370 | 34790 | 33780 | 32560 | 31190 |
| N3066771 | G2442 | BR-14 | 2 | -10 | -11 | 2024-11-10 | 36580 | 36450 | 36120 | 35510 | 34730 | 34230 | 32970 | 32530 | 31020 |
| N3066825 | G2442 | BR-14 | 4 | 13 | -9 | 2024-11-08 | 41670 | 41070 | 40770 | 40560 | 39190 | 38590 | 37220 | 36430 | 34560 |
| N3066988 | G2442 | BR-14 | 4 | -20 | -3 | 2024-10-29 | 36230 | 31730 | 31570 | 31060 | 30280 | 29950 | 29030 | 28470 | 27420 |
| N3066990 | G2442 | BR-14 | 5 | 13 | -18 | 2024-11-01 | 33230 | 33160 | 32760 | 32110 | 31540 | 30780 | 30180 | 29580 | 28500 |
| N3067169 | G2446 | BR-14 | 6 | -5 | -8 | 2024-12-07 | 41480 | 40980 | 40450 | 39770 | 38720 | 38130 | 37120 | 36200 | 34650 |
| N3067291 | G2446 | BR-14 | 4 | -15 | -5 | 2024-12-09 | 39860 | 39680 | 39430 | 38710 | 37800 | 36700 | 35540 | 34890 | 33130 |
| N3068735 | G2446 | BR-14 | 4 | 4 | -5 | 2024-12-08 | 36610 | 36190 | 35950 | 35530 | 34670 | 34020 | 33320 | 32290 | 30880 |
| N3068766 | G2446 | BR-14 | 9 | -21 | -8 | 2024-12-10 | 35990 | 35500 | 35310 | 34660 | 34160 | 33660 | 32790 | 32270 | 30920 |
| N3068958 | G2446 | BR-14 | 1 | 16 | 0 | 2024-12-04 | 36910 | 36630 | 36040 | 35640 | 35300 | 34360 | 33490 | 32190 | 31370 |
| N3069378 | G2450 | BR-14 | 1 | -16 | 12 | 2025-01-04 | 38820 | 36040 | 35330 | 34810 | 33930 | 33250 | 32180 | 31190 | 29920 |
| N3069427 | G2450 | BR-14 | 9 | 7 | 4 | 2024-12-29 | 42320 | 42150 | 41790 | 40700 | 40050 | 38970 | 37420 | 36720 | 35370 |
| N3069444 | G2450 | BR-14 | 10 | -14 | 6 | 2025-01-07 | 38220 | 37770 | 37390 | 36890 | 35920 | 34940 | 33860 | 33030 | 31400 |
| N3069829 | G2502 | BR-14 | 10 | -15 | 18 | 2025-01-30 | 36280 | 36290 | 35890 | 35310 | 34370 | 33700 | 32920 | 31710 | 30820 |
| N3069911 | G2502 | BR-14 | 4 | 22 | 8 | 2025-01-31 | 41470 | 40910 | 40470 | 39850 | 38700 | 37780 | 36860 | 35890 | 34300 |
| N3069971 | G2505 | BR-14 | 3 | -11 | -11 | 2025-02-17 | 37100 | 36670 | 36520 | 36060 | 35050 | 34680 | 33590 | 32710 | 31200 |

… (more columns in the original file)

**Sheet: Leg D 8bar**

| Gyro SN | Lot | Recipe | Wafer | die\_x | die\_y | Final test date | Q final test | Q 0 h | Q 168 h | Q 336 h | Q 504 h | Q 672 h | Q 840 h | Q 1008 h | Q 1176 h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N3070131 | G2403 | BR-12 | 6 | -16 | 9 | 2024-02-09 | 38680 | 37800 | 37740 | 37620 | 37640 | 37340 | 37560 | 37660 | 37260 |
| N3070639 | G2403 | BR-12 | 11 | 9 | -20 | 2024-01-30 | 35680 | 19820 | 19240 | 18690 | 18140 | 17370 | 17000 | 16620 | 16090 |
| N3070670 | G2403 | BR-12 | 7 | -12 | -20 | 2024-02-12 | 38850 | 19560 | 18920 | 18400 | 17860 | 17240 | 16750 | 16180 | 15670 |
| N3070689 | G2403 | BR-12 | 10 | 17 | 2 | 2024-02-06 | 38210 | 37590 | 37670 | 37350 | 37590 | 37700 | 37370 | 37450 | 37120 |
| N3070920 | G2406 | BR-12 | 1 | -15 | 13 | 2024-02-28 | 35930 | 23800 | 23060 | 22340 | 21840 | 21400 | 20910 | 20400 | 20000 |
| N3071239 | G2406 | BR-12 | 8 | -22 | -7 | 2024-03-07 | 35990 | 15740 | 15010 | 14370 | 13980 | 13410 | 12060 | NL | NL |
| N3071417 | G2406 | BR-12 | 10 | 9 | 14 | 2024-03-02 | 37240 | 36310 | 36370 | 36360 | 36490 | 36550 | 36480 | 36440 | 36160 |
| N3071627 | G2406 | BR-12 | 3 | -5 | 22 | 2024-03-06 | 37690 | 36260 | 36640 | 36210 | 36440 | 36230 | 36350 | 36290 | 36220 |
| N3071629 | G2411 | BR-12 | 12 | -18 | -12 | 2024-03-24 | 40590 | 25210 | 24750 | 23890 | 23460 | 22480 | 22040 | 21720 | 21030 |
| N3072356 | G2411 | BR-12 | 9 | 5 | 0 | 2024-04-01 | 36660 | 36070 | 36030 | 36020 | 36060 | 36260 | 36240 | 36280 | 36240 |
| N3072474 | G2411 | BR-12 | 12 | 21 | -8 | 2024-04-04 | 38870 | 18550 | 17750 | 17090 | 16480 | 15850 | 15280 | 14810 | 14310 |
| N3072567 | G2415 | BR-12 | 5 | -3 | -5 | 2024-04-25 | 37820 | 37190 | 37180 | 37170 | 37230 | 37090 | 37230 | 37130 | 37130 |
| N3073101 | G2415 | BR-12 | 8 | -18 | -14 | 2024-04-28 | 36210 | 35610 | 35790 | 35660 | 35650 | 35690 | 35420 | 35510 | 35360 |
| N3073676 | G2415 | BR-12 | 9 | -16 | 12 | 2024-04-23 | 38620 | 26530 | 26250 | 25430 | 24860 | 24600 | 23800 | 23450 | 22770 |
| N3073792 | G2419 | BR-12 | 9 | -5 | -13 | 2024-05-27 | 39440 | 38460 | 38510 | 38480 | 38440 | 38530 | 38950 | 38390 | 38540 |
| N3073917 | G2419 | BR-12 | 4 | -18 | 15 | 2024-05-28 | 38960 | 29850 | 29060 | 28570 | 27850 | 27490 | 26980 | 26450 | 26170 |
| N3073960 | G2419 | BR-12 | 12 | 8 | 2 | 2024-05-26 | 40560 | 39980 | 39910 | 39850 | 39840 | 39840 | 39820 | 39780 | 39540 |
| N3074000 | G2419 | BR-12 | 12 | -1 | -19 | 2024-05-21 | 35910 | 35300 | 35430 | 35190 | 35280 | 35120 | 35470 | 35120 | 34960 |
| N3074276 | G2419 | BR-12 | 2 | -13 | -16 | 2024-05-26 | 41020 | 24380 | 23580 | 22840 | 22160 | 21440 | 20740 | 20250 | 19640 |
| N3074833 | G2423 | BR-12 | 8 | -2 | 2 | 2024-06-16 | 37700 | 36700 | 36890 | 36870 | 36490 | 36740 | 36860 | 36600 | 36650 |
| N3074987 | G2423 | BR-12 | 2 | -14 | -11 | 2024-06-17 | 37830 | 37160 | 36970 | 36970 | 37130 | 37160 | 37020 | 36890 | 37240 |
| N3075092 | G2426 | BR-12 | 5 | 9 | -2 | 2024-07-18 | 39480 | 38710 | 38400 | 38400 | 38470 | 38390 | 38530 | 38530 | 38410 |
| N3075225 | G2426 | BR-12 | 3 | -17 | -15 | 2024-07-16 | 35210 | 26710 | 26450 | 25770 | 25150 | 24760 | 24220 | 23680 | 23290 |
| N3075501 | G2426 | BR-12 | 11 | -18 | 4 | 2024-07-19 | 35190 | 34150 | 34330 | 34340 | 34370 | 33930 | 34400 | 34040 | 34360 |
| N3075562 | G2442 | BR-14 | 5 | 23 | -4 | 2024-11-10 | 36880 | 23650 | 18120 | NL | NL | NL | NL | NL | NL |
| N3075597 | G2442 | BR-14 | 3 | -3 | -20 | 2024-11-10 | 38290 | 27430 | 26880 | 26010 | 25000 | 24410 | 23630 | 22870 | 22360 |
| N3075867 | G2442 | BR-14 | 6 | 22 | 1 | 2024-11-04 | 37290 | 32800 | 32310 | 31900 | 31380 | 31250 | 30760 | 30240 | 30190 |
| N3075920 | G2442 | BR-14 | 8 | 17 | 5 | 2024-10-31 | 37770 | 36940 | 37390 | 37170 | 37530 | 36930 | 37360 | 37120 | 37020 |
| N3075959 | G2442 | BR-14 | 5 | 9 | 6 | 2024-11-06 | 38930 | 38410 | 38360 | 38250 | 38050 | 38070 | 38130 | 37980 | 38140 |
| N3075986 | G2442 | BR-14 | 5 | 10 | -20 | 2024-11-01 | 39100 | 34950 | 34950 | 34260 | 34170 | 33550 | 33260 | 33030 | 32580 |
| N3076150 | G2442 | BR-14 | 11 | 1 | -17 | 2024-11-08 | 36780 | 36360 | 36180 | 36480 | 36310 | 36150 | 36430 | 36060 | 36020 |
| N3076647 | G2442 | BR-14 | 11 | -23 | -1 | 2024-11-01 | 36680 | 29450 | 28930 | 28160 | 27850 | 27000 | 26570 | 26120 | 25350 |
| N3077031 | G2446 | BR-14 | 4 | 9 | 1 | 2024-12-03 | 35280 | 34910 | 34770 | 34590 | 34930 | 34590 | 34780 | 34430 | 34470 |
| N3077341 | G2446 | BR-14 | 6 | -12 | 6 | 2024-11-28 | 37840 | 36920 | 37490 | 37340 | 37160 | 37200 | 37290 | 37390 | 37200 |
| N3077730 | G2446 | BR-14 | 6 | 4 | -4 | 2024-12-09 | 39130 | 38700 | 38440 | 38440 | 38600 | 38650 | 38390 | 38420 | 38640 |
| N3077818 | G2446 | BR-14 | 11 | -22 | -6 | 2024-11-27 | 33850 | 24660 | 23620 | 22740 | 22190 | 21410 | 10430 | NL | NL |
| N3078253 | G2450 | BR-14 | 12 | -22 | 5 | 2024-12-31 | 33560 | 26920 | 26320 | 25560 | 24860 | 24490 | 23730 | 23240 | 22900 |
| N3078318 | G2502 | BR-14 | 5 | -12 | -20 | 2025-01-24 | 37550 | 37160 | 37090 | 36960 | 36940 | 36740 | 36980 | 36680 | 36820 |
| N3078402 | G2502 | BR-14 | 9 | -6 | -20 | 2025-01-19 | 38240 | 32340 | 31910 | 31300 | 30620 | 29910 | 29490 | 28830 | 28440 |
| N3078445 | G2502 | BR-14 | 4 | 18 | 11 | 2025-01-27 | 34090 | 28130 | 27460 | 26950 | 26270 | 25660 | 25000 | 24510 | 24130 |
| N3078531 | G2502 | BR-14 | 1 | -20 | 5 | 2025-01-21 | 35820 | 35470 | 35560 | 35430 | 35020 | 35460 | 35190 | 35090 | 35250 |
| N3078925 | G2502 | BR-14 | 1 | 0 | 6 | 2025-01-30 | 40970 | 40470 | 40620 | 40370 | 40680 | 40480 | 40380 | 40100 | 40180 |
| N3078996 | G2505 | BR-14 | 2 | 12 | 3 | 2025-02-21 | 32880 | 32580 | 32270 | 32270 | 32200 | 32520 | 32080 | 32390 | 31990 |
| N3079025 | G2505 | BR-14 | 3 | -12 | -13 | 2025-02-18 | 36680 | 36440 | 36220 | 36390 | 36210 | 36420 | 36180 | 35940 | 36190 |
| N3079053 | G2505 | BR-14 | 5 | -15 | -8 | 2025-02-23 | 37080 | 36820 | 36510 | 36580 | 36370 | 36690 | 36570 | 36540 | 36290 |
| N3079125 | G2509 | BR-14 | 6 | -10 | -4 | 2025-03-12 | 37800 | 37180 | 37400 | 37150 | 37200 | 37290 | 37350 | 37280 | 37390 |
| N3079636 | G2509 | BR-14 | 6 | 0 | 23 | 2025-03-16 | 37770 | 33880 | 33800 | 33050 | 32320 | 31930 | 31470 | 31060 | 30750 |
| N3079784 | G2509 | BR-14 | 10 | -5 | -5 | 2025-03-17 | 38160 | 37800 | 37690 | 37800 | 37680 | 37530 | 37810 | 37720 | 37390 |

… (more columns in the original file)

## norvane\_die\_genealogy.csv

[Open the file](inputs/norvane_die_genealogy.csv) · CSV table, 241 KB

| gyro\_sn | lot | wafer | die\_x | die\_y | final\_test\_date | drive\_q\_final\_test |
|---|---|---|---|---|---|---|
| N3010424 | G2245 | 11 | 14 | 9 | 2022-11-24 | 38440 |
| N3010427 | G2245 | 11 | 10 | -14 | 2022-11-22 | 39870 |
| N3010430 | G2245 | 2 | 21 | -3 | 2022-11-28 | 36650 |
| N3010435 | G2245 | 9 | 6 | 11 | 2022-11-22 | 37420 |
| N3010436 | G2245 | 6 | -1 | 23 | 2022-11-30 | 37310 |
| N3010442 | G2245 | 4 | -12 | -17 | 2022-11-29 | 38490 |
| N3010443 | G2245 | 12 | 5 | -13 | 2022-11-25 | 39390 |
| N3010444 | G2245 | 6 | 8 | -9 | 2022-11-24 | 39580 |
| N3010451 | G2245 | 11 | -13 | -11 | 2022-11-21 | 40470 |
| N3010458 | G2245 | 12 | -11 | 3 | 2022-11-26 | 37450 |
| N3010461 | G2245 | 5 | 13 | -9 | 2022-11-22 | 42540 |
| N3010469 | G2245 | 9 | 14 | -2 | 2022-11-21 | 35500 |
| N3010474 | G2245 | 2 | -1 | 3 | 2022-11-20 | 39880 |
| N3010478 | G2245 | 2 | 11 | 7 | 2022-11-28 | 37370 |
| N3010482 | G2245 | 3 | -1 | 8 | 2022-11-23 | 36740 |
| N3010483 | G2245 | 6 | -7 | -19 | 2022-11-27 | 41710 |
| N3010489 | G2245 | 9 | -9 | 18 | 2022-11-28 | 41740 |
| N3010493 | G2245 | 4 | -17 | 4 | 2022-11-29 | 37700 |
| N3010498 | G2245 | 8 | -20 | 12 | 2022-11-21 | 37250 |
| N3010503 | G2245 | 3 | -4 | -12 | 2022-11-30 | 36190 |
| N3010510 | G2245 | 9 | -8 | 17 | 2022-11-29 | 38360 |
| N3010517 | G2245 | 1 | -4 | -16 | 2022-11-30 | 36470 |
| N3010523 | G2245 | 5 | -13 | -19 | 2022-11-27 | 36720 |
| N3010528 | G2245 | 10 | -1 | 17 | 2022-11-20 | 41910 |
| N3010534 | G2245 | 8 | 4 | -9 | 2022-11-23 | 35810 |
| N3010535 | G2245 | 9 | -14 | 16 | 2022-12-02 | 36260 |
| N3010541 | G2245 | 11 | 16 | -3 | 2022-12-03 | 34110 |
| N3010545 | G2245 | 6 | -5 | 9 | 2022-11-24 | 41470 |
| N3010548 | G2245 | 1 | 17 | -12 | 2022-11-20 | 37990 |
| N3010554 | G2245 | 2 | 2 | 19 | 2022-11-21 | 35500 |
| N3010557 | G2245 | 5 | 8 | -11 | 2022-11-26 | 37220 |
| N3010559 | G2245 | 6 | 2 | 5 | 2022-11-25 | 36430 |
| N3010563 | G2245 | 11 | -11 | 1 | 2022-11-27 | 37640 |
| N3010571 | G2245 | 1 | -9 | 9 | 2022-11-22 | 39980 |
| N3010574 | G2245 | 1 | -23 | 2 | 2022-11-22 | 37680 |
| N3010580 | G2245 | 4 | -1 | 15 | 2022-11-30 | 39400 |
| N3010587 | G2245 | 4 | -1 | -9 | 2022-11-25 | 39090 |
| N3010589 | G2245 | 3 | 8 | 22 | 2022-11-23 | 39090 |
| N3010591 | G2245 | 12 | 2 | 8 | 2022-11-27 | 38660 |
| N3010598 | G2245 | 3 | -11 | 10 | 2022-12-01 | 38430 |
| N3010606 | G2245 | 4 | 12 | 18 | 2022-12-02 | 37030 |
| N3010607 | G2245 | 11 | 11 | 4 | 2022-11-26 | 37300 |
| N3010609 | G2245 | 7 | 8 | 5 | 2022-11-24 | 36320 |
| N3010617 | G2245 | 10 | 9 | -19 | 2022-12-02 | 37600 |
| N3010624 | G2245 | 9 | 5 | -5 | 2022-11-24 | 41310 |
| N3010626 | G2245 | 10 | -1 | 23 | 2022-11-22 | 36690 |
| N3010631 | G2245 | 11 | 19 | 0 | 2022-11-23 | 40250 |
| N3010639 | G2245 | 10 | 1 | 4 | 2022-11-27 | 37790 |
| N3010646 | G2245 | 4 | -1 | 9 | 2022-12-02 | 39690 |
| N3010652 | G2245 | 3 | -8 | -1 | 2022-11-23 | 39540 |
| N3010654 | G2245 | 4 | 16 | 4 | 2022-11-22 | 37960 |
| N3010660 | G2245 | 12 | 23 | 1 | 2022-12-01 | 38210 |
| N3010662 | G2245 | 6 | 17 | 12 | 2022-11-25 | 41700 |
| N3010666 | G2245 | 5 | 2 | -6 | 2022-12-01 | 38370 |
| N3010674 | G2245 | 11 | 21 | 0 | 2022-11-27 | 37270 |
| N3010679 | G2245 | 12 | 8 | 17 | 2022-11-22 | 37220 |
| N3010683 | G2245 | 11 | 18 | -11 | 2022-11-26 | 36050 |
| N3010688 | G2245 | 3 | 1 | 20 | 2022-11-28 | 35630 |
| N3010696 | G2245 | 12 | 20 | -5 | 2022-11-29 | 34800 |

… (6,087 more rows in the original file)

## norvane\_lot\_history.xlsx

[Open the file](inputs/norvane_lot_history.xlsx) · Excel workbook, 9 KB

**Sheet: Lot history**

| NV-310 wafer level cap bond, lot history for Echeconnee shipments |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extract from Norvane MES 10/05/2026, S. Payne. Dates are cap bond dates. 150 mm wafers, 3.0 x 3.0 mm die pitch, die\_x / die\_y in the genealogy file count from wafer centre, flat at -y. |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Bond date | Recipe | Bonder | Wafers | Peak bond temp (C) | Dwell at peak (min) | Bond force (kN) | Chamber base pressure (mbar) | Die shear avg (MPa) | Probe yield (%) | Fine leak sample, TM 1014 (pass / n) | Remarks |
| G2245 | 2022-11-08 | BR-12 | WB-2 | 12 | 431.6 | 45 | 8.9 | 1.9E-04 | 60 | 95 | 45 / 45 |   |
| G2249 | 2022-12-10 | BR-12 | WB-1 | 12 | 431.5 | 45 | 8.8 | 2.5E-04 | 61 | 88 | 45 / 45 |   |
| G2301 | 2023-01-03 | BR-12 | WB-2 | 12 | 431.9 | 46 | 9.1 | 1.8E-04 | 61 | 92 | 45 / 45 |   |
| G2305 | 2023-02-03 | BR-12 | WB-2 | 12 | 431 | 45 | 8.9 | 2.1E-04 | 62 | 94 | 45 / 45 | Pump swap on WB-1 the week before |
| G2310 | 2023-03-06 | BR-12 | WB-2 | 12 | 430.4 | 46 | 8.7 | 1.4E-04 | 61 | 93 | 45 / 45 |   |
| G2313 | 2023-03-30 | BR-12 | WB-1 | 12 | 432.7 | 45 | 9.1 | 2.1E-04 | 62 | 93 | 45 / 45 |   |
| G2317 | 2023-04-28 | BR-12 | WB-2 | 12 | 432.7 | 44 | 8.9 | 1.9E-04 | 58 | 92 | 45 / 45 |   |
| G2321 | 2023-05-28 | BR-12 | WB-1 | 12 | 430.6 | 45 | 9.1 | 2.6E-04 | 59 | 88 | 45 / 45 |   |
| G2325 | 2023-06-22 | BR-12 | WB-2 | 12 | 431.2 | 45 | 9.1 | 2.3E-04 | 67 | 89 | 45 / 45 |   |
| G2329 | 2023-07-22 | BR-12 | WB-1 | 12 | 431.1 | 45 | 9 | 1.7E-04 | 65 | 90 | 45 / 45 |   |
| G2333 | 2023-08-16 | BR-12 | WB-2 | 12 | 432.8 | 44 | 9.1 | 2.2E-04 | 59 | 91 | 45 / 45 |   |
| G2337 | 2023-09-12 | BR-12 | WB-2 | 12 | 430.9 | 44 | 9 | 2.2E-04 | 61 | 93 | 45 / 45 | Chiller alarm, 4 min hold at 200 C, engineering release |
| G2340 | 2023-10-06 | BR-12 | WB-2 | 12 | 430.2 | 45 | 9.1 | 2.8E-04 | 61 | 91 | 45 / 45 |   |
| G2344 | 2023-11-02 | BR-12 | WB-2 | 12 | 430.8 | 46 | 8.9 | 1.7E-04 | 62 | 89 | 45 / 45 |   |
| G2348 | 2023-11-29 | BR-12 | WB-1 | 12 | 431.1 | 45 | 8.9 | 2.3E-04 | 57 | 95 | 45 / 45 |   |
| G2351 | 2023-12-23 | BR-12 | WB-2 | 12 | 429.7 | 45 | 8.9 | 2.4E-04 | 61 | 88 | 45 / 45 |   |
| G2403 | 2024-01-18 | BR-12 | WB-1 | 12 | 429.8 | 44 | 8.9 | 1.7E-04 | 59 | 91 | 45 / 45 |   |
| G2406 | 2024-02-11 | BR-12 | WB-1 | 12 | 431.2 | 45 | 9.1 | 1.8E-04 | 63 | 92 | 45 / 45 |   |
| G2411 | 2024-03-12 | BR-12 | WB-1 | 12 | 430.7 | 44 | 8.8 | 2.0E-04 | 61 | 95 | 45 / 45 |   |
| G2415 | 2024-04-10 | BR-12 | WB-2 | 12 | 431 | 44 | 9.1 | 1.8E-04 | 63 | 89 | 45 / 45 |   |
| G2419 | 2024-05-09 | BR-12 | WB-2 | 12 | 429.9 | 45 | 9 | 2.6E-04 | 52 | 88 | 45 / 45 |   |
| G2423 | 2024-06-03 | BR-12 | WB-1 | 12 | 430.1 | 45 | 8.9 | 1.8E-04 | 58 | 88 | 45 / 45 |   |
| G2426 | 2024-06-27 | BR-12 | WB-2 | 12 | 431.4 | 44 | 8.9 | 2.0E-04 | 67 | 92 | 45 / 45 |   |
| G2430 | 2024-07-23 | BR-14 | WB-2 | 12 | 389.4 | 24 | 12.4 | 1.5E-04 | 68 | 89 | 45 / 45 | First lot BR-14, ECN 24-118 |
| G2434 | 2024-08-22 | BR-14 | WB-1 | 12 | 390.4 | 25 | 12.6 | 1.3E-04 | 75 | 93 | 45 / 45 |   |
| G2437 | 2024-09-15 | BR-14 | WB-1 | 12 | 390 | 25 | 12.2 | 2.0E-04 | 71 | 89 | 45 / 45 |   |
| G2442 | 2024-10-17 | BR-14 | WB-1 | 12 | 390.1 | 25 | 12.5 | 2.3E-04 | 71 | 94 | 45 / 45 |   |
| G2446 | 2024-11-15 | BR-14 | WB-1 | 12 | 389.1 | 25 | 12.6 | 2.3E-04 | 68 | 94 | 45 / 45 |   |
| G2450 | 2024-12-13 | BR-14 | WB-1 | 12 | 391.4 | 25 | 12.5 | 1.6E-04 | 65 | 88 | 45 / 45 |   |
| G2502 | 2025-01-06 | BR-14 | WB-2 | 12 | 389.5 | 25 | 12.4 | 1.2E-04 | 67 | 90 | 45 / 45 |   |
| G2505 | 2025-02-02 | BR-14 | WB-1 | 12 | 389.7 | 25 | 12.4 | 1.8E-04 | 69 | 93 | 45 / 45 |   |
| G2509 | 2025-02-28 | BR-14 | WB-1 | 12 | 390.7 | 25 | 12.3 | 2.4E-04 | 69 | 93 | 45 / 45 |   |
| G2513 | 2025-03-25 | BR-14 | WB-2 | 12 | 390.6 | 25 | 12.3 | 1.3E-04 | 70 | 93 | 45 / 45 |   |
| G2517 | 2025-04-23 | BR-14 | WB-2 | 12 | 390.3 | 25 | 12.5 | 1.3E-04 | 78 | 91 | 45 / 45 | Split wafer 7 scrapped, handling |
| G2521 | 2025-05-21 | BR-14 | WB-2 | 12 | 390 | 26 | 12.3 | 2.5E-04 | 71 | 95 | 45 / 45 |   |
| G2525 | 2025-06-16 | BR-14 | WB-1 | 12 | 390.4 | 26 | 12.6 | 2.0E-04 | 67 | 91 | 45 / 45 |   |
| G2529 | 2025-07-17 | BR-14 | WB-1 | 12 | 389.3 | 25 | 12.6 | 2.1E-04 | 69 | 91 | 45 / 45 |   |
| G2533 | 2025-08-15 | BR-14 | WB-1 | 12 | 389.9 | 26 | 12.5 | 2.1E-04 | 69 | 88 | 45 / 45 |   |
| G2537 | 2025-09-12 | BR-14 | WB-1 | 12 | 389.6 | 24 | 12.6 | 1.9E-04 | 71 | 91 | 45 / 45 |   |
| G2541 | 2025-10-07 | BR-14 | WB-2 | 12 | 389.7 | 25 | 12.4 | 1.6E-04 | 62 | 89 | 45 / 45 |   |
| G2545 | 2025-11-04 | BR-14 | WB-2 | 12 | 389.2 | 26 | 12.5 | 2.2E-04 | 69 | 95 | 45 / 45 |   |
| G2549 | 2025-12-04 | BR-14 | WB-2 | 12 | 390.2 | 25 | 12.5 | 2.1E-04 | 71 | 91 | 45 / 45 |   |
| G2552 | 2025-12-28 | BR-14 | WB-2 | 12 | 390.6 | 25 | 12.5 | 1.5E-04 | 74 | 95 | 45 / 45 |   |
| G2604 | 2026-01-23 | BR-14 | WB-1 | 12 | 391.3 | 25 | 12.5 | 1.7E-04 | 74 | 92 | 45 / 45 |   |
| G2608 | 2026-02-20 | BR-14 | WB-1 | 12 | 389.6 | 25 | 12 | 1.9E-04 | 68 | 91 | 45 / 45 |   |
| G2612 | 2026-03-20 | BR-14 | WB-2 | 12 | 390.4 | 24 | 12.1 | 1.6E-04 | 73 | 89 | 45 / 45 |   |
| G2616 | 2026-04-14 | BR-14 | WB-1 | 12 | 389.3 | 25 | 12.6 | 1.5E-04 | 68 | 91 | 45 / 45 |   |
| G2620 | 2026-05-13 | BR-14 | WB-1 | 12 | 388.3 | 25 | 12.5 | 1.4E-04 | 72 | 94 | 45 / 45 |   |
| G2624 | 2026-06-09 | BR-14 | WB-2 | 12 | 390.4 | 24 | 12.5 | 2.6E-04 | 59 | 90 | 45 / 45 |   |
| G2627 | 2026-07-03 | BR-14 | WB-1 | 12 | 389.6 | 25 | 12.5 | 1.6E-04 | 67 | 88 | 45 / 45 |   |

## returns\_log.xlsx

[Open the file](inputs/returns_log.xlsx) · Excel workbook, 11 KB

**Sheet: Returns**

| RMA | Received | Module SN | Dealer | Dealer complaint | Fault code | Perry bench result | Disposition |
|---|---|---|---|---|---|---|---|
| R23-1021 | 2023-07-04 | EG4-20268 | Flint Ag &amp; Turf | GNSS no fix | E12 | Antenna pigtail broken | Repaired, returned to dealer |
| R23-1025 | 2023-10-23 | EG4-20406 | Flint Ag &amp; Turf | CAN errors | none | Connector J1 pins bent | Repaired, returned to dealer |
| R24-1026 | 2024-05-12 | EG4-21392 | Tift Farm Center | dead, no power | none | Reverse polarity, TVS open | Scrapped |
| R24-1028 | 2024-09-06 | EG4-23328 | Sowega Implement Co | CAN errors | none | Connector J1 pins bent | Repaired, returned to dealer |
| R24-1031 | 2024-11-02 | EG4-21706 | Big Indian Equipment | no steer, E41 on screen | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R24-1033 | 2024-11-22 | EG4-22412 | Hardaway Implement | E41, won't engage | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1037 | 2025-01-20 | EG4-22333 | Hardaway Implement | autosteer quit mid field, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1039 | 2025-02-16 | EG4-21528 | Pennyroyal Tractor - Vienna | E41, won't engage | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1041 | 2025-03-19 | EG4-21972 | Sowega Implement Co | no lock, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1043 | 2025-04-06 | EG4-20956 | Hardaway Implement | wanders on the line | none | Roll cal never done, module OK | Returned to dealer |
| R25-1044 | 2025-04-09 | EG4-24931 | Hardaway Implement | housing cracked, hit a limb | none | Mechanical damage | Scrapped |
| R25-1048 | 2025-04-21 | EG4-21548 | Flint Ag &amp; Turf | screen says gyro drive fault | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1050 | 2025-05-05 | EG4-20775 | Hardaway Implement | no lock, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1054 | 2025-05-11 | EG4-24618 | Chattahoochee Valley Eqpt | housing cracked, hit a limb | none | Mechanical damage | Scrapped |
| R25-1056 | 2025-05-12 | EG4-20353 | Sowega Implement Co | dropped out twice Monday, dead Tuesday. E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1057 | 2025-05-16 | EG4-21730 | Big Indian Equipment | no lock, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1060 | 2025-05-23 | EG4-26627 | Sowega Implement Co | no steer, E41 on screen | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1062 | 2025-06-12 | EG4-26509 | Sowega Implement Co | no lock, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1065 | 2025-06-21 | EG4-20607 | Tift Farm Center | water in connector | none | Corrosion on J2 | Scrapped |
| R25-1069 | 2025-07-02 | EG4-25936 | Flint Ag &amp; Turf | water in connector | none | Corrosion on J2 | Scrapped |
| R25-1073 | 2025-07-10 | EG4-23301 | Pennyroyal Tractor - Cordele | E41, won't engage | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1076 | 2025-07-24 | EG4-21840 | Pennyroyal Tractor - Cordele | autosteer quit mid field, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1079 | 2025-07-25 | EG4-20187 | Flint Ag &amp; Turf | GNSS no fix | E12 | Antenna pigtail broken | Repaired, returned to dealer |
| R25-1083 | 2025-07-31 | EG4-27089 | Chattahoochee Valley Eqpt | GNSS no fix | E12 | Antenna pigtail broken | Repaired, returned to dealer |
| R25-1086 | 2025-08-18 | EG4-26745 | Tift Farm Center | water in connector | none | Corrosion on J2 | Scrapped |
| R25-1090 | 2025-08-24 | EG4-23023 | Flint Ag &amp; Turf | screen says module missing | none | Harness, module OK | Returned to dealer |
| R25-1091 | 2025-09-21 | EG4-22727 | Pennyroyal Tractor - Cordele | E41, won't engage | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1093 | 2025-09-29 | EG4-26777 | Chattahoochee Valley Eqpt | housing cracked, hit a limb | none | Mechanical damage | Scrapped |
| R25-1095 | 2025-10-06 | EG4-20619 | Flint Ag &amp; Turf | no lock, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1096 | 2025-10-17 | EG4-27097 | Sowega Implement Co | water in connector | none | Corrosion on J2 | Scrapped |
| R25-1097 | 2025-10-21 | EG4-25499 | Hardaway Implement | GNSS no fix | E12 | Antenna pigtail broken | Repaired, returned to dealer |
| R25-1101 | 2025-11-04 | EG4-21636 | Flint Ag &amp; Turf | dropped out twice Monday, dead Tuesday. E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1105 | 2025-11-12 | EG4-24947 | Tift Farm Center | lightning | none | Board burnt | Scrapped |
| R25-1107 | 2025-12-07 | EG4-29094 | Hardaway Implement | GNSS no fix | E12 | Antenna pigtail broken | Repaired, returned to dealer |
| R25-1109 | 2025-12-16 | EG4-20726 | Big Indian Equipment | screen says gyro drive fault | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1111 | 2025-12-25 | EG4-26645 | Hardaway Implement | E41, won't engage | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R25-1114 | 2025-12-26 | EG4-28688 | Big Indian Equipment | lightning | none | Board burnt | Scrapped |
| R26-1117 | 2026-01-13 | EG4-24227 | Chattahoochee Valley Eqpt | no steer, E41 on screen | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1120 | 2026-01-17 | EG4-20281 | Sowega Implement Co | E41 after lunch, was fine that morning | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1124 | 2026-02-02 | EG4-29179 | Chattahoochee Valley Eqpt | wanders on the line | none | Roll cal never done, module OK | Returned to dealer |
| R26-1126 | 2026-02-07 | EG4-27927 | Chattahoochee Valley Eqpt | lightning | none | Board burnt | Scrapped |
| R26-1127 | 2026-02-12 | EG4-22769 | Pennyroyal Tractor - Vienna | no steer, E41 on screen | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1129 | 2026-02-12 | EG4-24309 | Sowega Implement Co | E41, won't engage | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1130 | 2026-02-15 | EG4-27889 | Big Indian Equipment | housing cracked, hit a limb | none | Mechanical damage | Scrapped |
| R26-1134 | 2026-02-17 | EG4-28120 | Flint Ag &amp; Turf | autosteer quit mid field, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1138 | 2026-02-18 | EG4-24829 | Pennyroyal Tractor - Cordele | screen says gyro drive fault | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1139 | 2026-02-20 | EG4-27678 | Sowega Implement Co | autosteer quit mid field, E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1143 | 2026-03-03 | EG4-29122 | Sowega Implement Co | dead, no power | none | Reverse polarity, TVS open | Scrapped |
| R26-1145 | 2026-03-16 | EG4-24198 | Big Indian Equipment | E41 steady | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1148 | 2026-03-25 | EG4-21614 | Tift Farm Center | dropped out twice Monday, dead Tuesday. E41 | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1152 | 2026-04-05 | EG4-21372 | Sowega Implement Co | E41 steady | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1155 | 2026-04-08 | EG4-29088 | Chattahoochee Valley Eqpt | E41 steady | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1156 | 2026-04-13 | EG4-22732 | Big Indian Equipment | housing cracked, hit a limb | none | Mechanical damage | Scrapped |
| R26-1158 | 2026-04-20 | EG4-21340 | Big Indian Equipment | screen says gyro drive fault | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1162 | 2026-04-20 | EG4-27068 | Sowega Implement Co | screen says module missing | none | Harness, module OK | Returned to dealer |
| R26-1166 | 2026-04-24 | EG4-25783 | Hardaway Implement | screen says gyro drive fault | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1170 | 2026-05-01 | EG4-26628 | Hardaway Implement | E41 steady | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1171 | 2026-05-07 | EG4-29174 | Sowega Implement Co | screen says gyro drive fault | E41 | No lock on bench, AGC at rail | Gyro failed, sent to Norvane |
| R26-1175 | 2026-05-11 | EG4-28299 | Big Indian Equipment | lightning | none | Board burnt | Scrapped |

… (61 more rows in the original file)

## spares\_shelf\_count\_2026-10-28.xlsx

[Open the file](inputs/spares_shelf_count_2026-10-28.xlsx) · Excel workbook, 12 KB

**Sheet: Shelf**

| EG4 service spares - Perry warehouse, bay 14 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted and bench-checked 10/28/2026, B. Aguilar. Check is power up, 10 min soak, read drive AGC on the bench meter (mV). Pass = AGC under 2344 mV and no E41. |   |   |   |   |   |   |   |   |   |   |   |
| # | Module SN | Gyro SN | Source | Build date | AGC at build check (mV) | Temp at build check (C) | Shelf check date | AGC at shelf check (mV) | Temp at shelf check (C) | Result | Remarks |
| 1 | EG4-26123 | N3024082 | Refurb - NTF | 2024-10-09 | 530 | 21.1 | 2026-10-28 | 2185 | 22.9 | PASS | came back as E41, could not repeat it, restocked |
| 2 | EG4-26444 | N3024601 | Refurb - NTF | 2024-11-12 | 489 | 21.4 | 2026-10-28 | 2096 | 22.9 | PASS | came back as E41, could not repeat it, restocked |
| 3 | EG4-27151 | N3039343 | New build | 2025-01-31 | 506 | 22.8 | 2026-10-28 | 515 | 24.4 | PASS |   |
| 4 | EG4-27226 | N3040024 | New build | 2025-02-07 | 472 | 24.2 | 2026-10-28 | 481 | 21.1 | PASS |   |
| 5 | EG4-27292 | N3039915 | New build | 2025-02-13 | 509 | 24 | 2026-10-28 | 522 | 22.4 | PASS |   |
| 6 | EG4-27299 | N3039239 | New build | 2025-02-15 | 514 | 21.5 | 2026-10-28 | 523 | 21.7 | PASS |   |
| 7 | EG4-27312 | N3040931 | New build | 2025-02-16 | 497 | 21.8 | 2026-10-28 | 507 | 23.9 | PASS |   |
| 8 | EG4-27342 | N3040748 | New build | 2025-02-20 | 480 | 24.1 | 2026-10-28 | 490 | 22.6 | PASS |   |
| 9 | EG4-27371 | N3039469 | New build | 2025-02-23 | 495 | 23.1 | 2026-10-28 | 508 | 23.6 | PASS |   |
| 10 | EG4-27372 | N3040905 | New build | 2025-02-23 | 470 | 21.9 | 2026-10-28 | 477 | 21.8 | PASS |   |
| 11 | EG4-27440 | N3039847 | New build | 2025-03-01 | 502 | 21.6 | 2026-10-28 | 511 | 23.1 | PASS |   |
| 12 | EG4-27468 | N3039709 | New build | 2025-03-04 | 495 | 22.1 | 2026-10-28 | 503 | 22.7 | PASS |   |
| 13 | EG4-27471 | N3040683 | New build | 2025-03-05 | 510 | 23.9 | 2026-10-28 | 517 | 22 | PASS |   |
| 14 | EG4-27554 | N3040410 | New build | 2025-03-16 | 561 | 21.5 | 2026-10-28 | 572 | 23 | PASS |   |
| 15 | EG4-27575 | N3040814 | New build | 2025-03-19 | 508 | 24 | 2026-10-28 | 624 | 22.3 | PASS |   |
| 16 | EG4-27630 | N3041426 | New build | 2025-03-26 | 504 | 22.6 | 2026-10-28 | 670 | 24.4 | PASS |   |
| 17 | EG4-27706 | N3041394 | New build | 2025-04-01 | 501 | 21.2 | 2026-10-28 | 509 | 21.7 | PASS |   |
| 18 | EG4-27708 | N3041414 | New build | 2025-04-02 | 545 | 24.3 | 2026-10-28 | 555 | 22.1 | PASS |   |
| 19 | EG4-27778 | N3041271 | New build | 2025-04-10 | 488 | 22.1 | 2026-10-28 | 496 | 22.4 | PASS |   |
| 20 | EG4-27864 | N3041634 | New build | 2025-04-19 | 517 | 21.3 | 2026-10-28 | 528 | 21.8 | PASS |   |
| 21 | EG4-28116 | N3043351 | New build | 2025-05-14 | 500 | 21.8 | 2026-10-28 | 511 | 23.1 | PASS |   |
| 22 | EG4-28121 | N3042066 | New build | 2025-05-15 | 509 | 23.4 | 2026-10-28 | 512 | 21.6 | PASS |   |
| 23 | EG4-28126 | N3042138 | New build | 2025-05-16 | 536 | 22.6 | 2026-10-28 | 543 | 21.5 | PASS |   |
| 24 | EG4-28145 | N3043603 | New build | 2025-05-17 | 528 | 22.9 | 2026-10-28 | 535 | 21.1 | PASS |   |
| 25 | EG4-28194 | N3042604 | New build | 2025-05-22 | 478 | 22 | 2026-10-28 | 489 | 23.2 | PASS |   |
| 26 | EG4-28319 | N3041942 | New build | 2025-06-02 | 511 | 21.1 | 2026-10-28 | 521 | 21.4 | PASS |   |
| 27 | EG4-28342 | N3043587 | New build | 2025-06-06 | 483 | 21.1 | 2026-10-28 | 494 | 24.2 | PASS |   |
| 28 | EG4-28400 | N3043558 | New build | 2025-06-13 | 542 | 23.7 | 2026-10-28 | 717 | 24 | PASS |   |
| 29 | EG4-28414 | N3043866 | New build | 2025-06-14 | 535 | 23.4 | 2026-10-28 | 545 | 23.9 | PASS |   |
| 30 | EG4-28436 | N3044436 | New build | 2025-06-16 | 479 | 24 | 2026-10-28 | 481 | 21.2 | PASS |   |
| 31 | EG4-28454 | N3044482 | New build | 2025-06-17 | 509 | 24.3 | 2026-10-28 | 598 | 23.5 | PASS |   |
| 32 | EG4-28480 | N3043463 | New build | 2025-06-19 | 454 | 24.4 | 2026-10-28 | 463 | 23.6 | PASS |   |
| 33 | EG4-28493 | N3042984 | New build | 2025-06-21 | 537 | 23.6 | 2026-10-28 | 547 | 22.2 | PASS |   |
| 34 | EG4-28524 | N3044162 | New build | 2025-06-25 | 519 | 23.2 | 2026-10-28 | 614 | 23.2 | PASS |   |
| 35 | EG4-28609 | N3044218 | New build | 2025-07-05 | 485 | 21.5 | 2026-10-28 | 494 | 21.1 | PASS |   |
| 36 | EG4-28661 | N3044146 | New build | 2025-07-11 | 535 | 22.6 | 2026-10-28 | 614 | 23.7 | PASS |   |
| 37 | EG4-28704 | N3044961 | New build | 2025-07-17 | 494 | 22.4 | 2026-10-28 | 610 | 23.9 | PASS |   |
| 38 | EG4-28787 | N3044857 | New build | 2025-07-27 | 500 | 22.4 | 2026-10-28 | 503 | 21 | PASS |   |
| 39 | EG4-28799 | N3044747 | New build | 2025-07-28 | 464 | 23 | 2026-10-28 | 471 | 21.9 | PASS |   |
| 40 | EG4-28947 | N3044744 | New build | 2025-08-11 | 483 | 22.8 | 2026-10-28 | 494 | 22.4 | PASS |   |
| 41 | EG4-28956 | N3045033 | New build | 2025-08-12 | 475 | 23.3 | 2026-10-28 | 483 | 24.1 | PASS |   |
| 42 | EG4-28957 | N3044939 | New build | 2025-08-12 | 494 | 23.1 | 2026-10-28 | 501 | 23.5 | PASS |   |
| 43 | EG4-28963 | N3045332 | New build | 2025-08-13 | 519 | 23.7 | 2026-10-28 | 524 | 22.5 | PASS |   |
| 44 | EG4-29114 | N3046094 | New build | 2025-08-29 | 470 | 21.4 | 2026-10-28 | 475 | 24.2 | PASS |   |
| 45 | EG4-29128 | N3046827 | New build | 2025-08-30 | 492 | 21.3 | 2026-10-28 | 500 | 21.9 | PASS |   |
| 46 | EG4-29204 | N3046725 | New build | 2025-09-08 | 465 | 21.6 | 2026-10-28 | 478 | 24.4 | PASS |   |
| 47 | EG4-29429 | N3046403 | New build | 2025-10-01 | 514 | 21.7 | 2026-10-28 | 519 | 21.4 | PASS |   |
| 48 | EG4-29458 | N3046407 | New build | 2025-10-06 | 471 | 22.2 | 2026-10-28 | 478 | 23.1 | PASS |   |
| 49 | EG4-29460 | N3047190 | New build | 2025-10-05 | 505 | 22.5 | 2026-10-28 | 508 | 21.4 | PASS |   |
| 50 | EG4-29477 | N3046354 | New build | 2025-10-07 | 502 | 21.5 | 2026-10-28 | 509 | 22.1 | PASS |   |
| 51 | EG4-29492 | N3047120 | New build | 2025-10-09 | 513 | 21.9 | 2026-10-28 | 514 | 21.2 | PASS |   |
| 52 | EG4-29558 | N3047860 | New build | 2025-10-14 | 520 | 22.7 | 2026-10-28 | 528 | 24.1 | PASS |   |
| 53 | EG4-29560 | N3047316 | New build | 2025-10-14 | 541 | 21.6 | 2026-10-28 | 549 | 24.2 | PASS |   |
| 54 | EG4-29680 | N3048427 | New build | 2025-11-01 | 538 | 22.9 | 2026-10-28 | 541 | 21.9 | PASS |   |
| 55 | EG4-29740 | N3047303 | New build | 2025-11-07 | 479 | 22.3 | 2026-10-28 | 487 | 22.2 | PASS |   |
| 56 | EG4-29829 | N3048470 | New build | 2025-11-16 | 525 | 21.9 | 2026-10-28 | 535 | 22.6 | PASS |   |
| 57 | EG4-29847 | N3048890 | New build | 2025-11-18 | 490 | 23 | 2026-10-28 | 496 | 21.5 | PASS |   |

… (40 more rows in the original file)

## telemetry\_agc\_2026-11-08.csv

[Open the file](inputs/telemetry_agc_2026-11-08.csv) · CSV table, 1.9 MB

| module\_sn | read\_date | fw | agc\_cnt | die\_temp\_c | fault |
|---|---|---|---|---|---|
| EG4-20111 | 2023-01-21 | 2.8 | 806 | 16.8 |   |
| EG4-20114 | 2023-01-22 | 2.8 | 842 | 10.7 |   |
| EG4-20117 | 2023-01-22 | 2.8 | 832 | 14.7 |   |
| EG4-20123 | 2023-01-24 | 2.8 | 822 | 21.9 |   |
| EG4-20115 | 2023-01-25 | 2.8 | 834 | 27.3 |   |
| EG4-20126 | 2023-01-28 | 2.8 | 750 | 9.3 |   |
| EG4-20120 | 2023-02-01 | 2.8 | 815 | 37.4 |   |
| EG4-20129 | 2023-02-01 | 2.8 | 753 | 15.0 |   |
| EG4-20124 | 2023-02-02 | 2.8 | 875 | 11.2 |   |
| EG4-20144 | 2023-02-05 | 2.8 | 854 | 15.8 |   |
| EG4-20133 | 2023-02-07 | 2.8 | 878 | 35.7 |   |
| EG4-20132 | 2023-02-08 | 2.8 | 878 | 29.3 |   |
| EG4-20137 | 2023-02-09 | 2.8 | 863 | 35.3 |   |
| EG4-20138 | 2023-02-09 | 2.8 | 868 | 28.3 |   |
| EG4-20135 | 2023-02-10 | 2.8 | 859 | 2.0 |   |
| EG4-20146 | 2023-02-13 | 2.8 | 768 | 28.6 |   |
| EG4-20115 | 2023-02-17 | 2.8 | 826 | 12.0 |   |
| EG4-20141 | 2023-02-17 | 2.8 | 802 | 20.8 |   |
| EG4-20148 | 2023-02-17 | 2.8 | 894 | 28.2 |   |
| EG4-20151 | 2023-02-17 | 2.8 | 864 | 19.6 |   |
| EG4-20160 | 2023-02-19 | 2.8 | 859 | 18.0 |   |
| EG4-20191 | 2023-02-19 | 2.8 | 836 | 18.9 |   |
| EG4-20156 | 2023-02-21 | 2.8 | 817 | 23.4 |   |
| EG4-20129 | 2023-02-22 | 2.8 | 764 | 20.6 |   |
| EG4-20157 | 2023-02-22 | 2.8 | 806 | 16.1 |   |
| EG4-20150 | 2023-02-23 | 2.8 | 843 | 2.0 |   |
| EG4-20165 | 2023-02-23 | 2.8 | 780 | 7.0 |   |
| EG4-20154 | 2023-02-25 | 2.8 | 768 | 26.7 |   |
| EG4-20202 | 2023-02-27 | 2.8 | 835 | 18.3 |   |
| EG4-20155 | 2023-02-28 | 2.8 | 842 | 23.9 |   |
| EG4-20172 | 2023-02-28 | 2.8 | 836 | 8.0 |   |
| EG4-20217 | 2023-03-01 | 2.8 | 819 | 23.4 |   |
| EG4-20207 | 2023-03-02 | 2.8 | 924 | 33.5 |   |
| EG4-20225 | 2023-03-02 | 2.8 | 862 | 16.4 |   |
| EG4-20167 | 2023-03-03 | 2.8 | 830 | 27.0 |   |
| EG4-20169 | 2023-03-06 | 2.8 | 804 | 15.1 |   |
| EG4-20163 | 2023-03-07 | 2.8 | 830 | 10.1 |   |
| EG4-20174 | 2023-03-07 | 2.8 | 846 | 27.3 |   |
| EG4-20223 | 2023-03-07 | 2.8 | 882 | 15.3 |   |
| EG4-20231 | 2023-03-07 | 2.8 | 891 | 16.1 |   |
| EG4-20234 | 2023-03-07 | 2.8 | 927 | 17.8 |   |
| EG4-20248 | 2023-03-07 | 2.8 | 833 | 22.1 |   |
| EG4-20177 | 2023-03-08 | 2.8 | 734 | 21.5 |   |
| EG4-20144 | 2023-03-10 | 2.8 | 881 | 27.7 |   |
| EG4-20151 | 2023-03-10 | 2.8 | 870 | 19.5 |   |
| EG4-20237 | 2023-03-10 | 2.8 | 896 | 13.7 |   |
| EG4-20241 | 2023-03-10 | 2.8 | 822 | 15.5 |   |
| EG4-20170 | 2023-03-12 | 2.8 | 794 | 24.9 |   |
| EG4-20240 | 2023-03-13 | 2.8 | 875 | 22.9 |   |
| EG4-20292 | 2023-03-13 | 2.8 | 832 | 18.8 |   |
| EG4-20173 | 2023-03-14 | 2.8 | 778 | 12.3 |   |
| EG4-20229 | 2023-03-14 | 2.8 | 846 | 21.8 |   |
| EG4-20245 | 2023-03-14 | 2.8 | 828 | 45.4 |   |
| EG4-20120 | 2023-03-15 | 2.8 | 823 | 36.8 |   |
| EG4-20182 | 2023-03-15 | 2.8 | 1015 | 29.7 |   |
| EG4-20308 | 2023-03-16 | 2.8 | 951 | 27.2 |   |
| EG4-20322 | 2023-03-16 | 2.8 | 879 | 36.4 |   |
| EG4-20181 | 2023-03-17 | 2.8 | 740 | 25.6 |   |
| EG4-20254 | 2023-03-18 | 2.8 | 889 | 34.4 |   |

… (57,027 more rows in the original file)

## telemetry\_notes.txt

[Open the file](inputs/telemetry_notes.txt) · text, 1 KB

```
telemetry_agc_2026-11-08.csv  -  what's in it
Miguel Sanchez, Echeconnee connected-machines team            updated 11/09/2026

One row per sync. Modules sync when the machine is keyed on somewhere with
signal, so the spacing is whatever it is. Modules with connected = N in the
fleet register only have the one read the dealer takes at commissioning.

module_sn    same as fleet register
read_date    date of sync
fw           module firmware at the time of the read
agc_cnt      gyro drive AGC output, raw DAC counts, 12 bit (0-4095), taken
             10 min after key-on once the loop has settled
die_temp_c   gyro die temperature at the same moment
fault        E41 = drive loop not locked (count sits at the rail when that
             happens, so don't read anything into the number)

Firmware history
  2.8   launch
  3.0   Nov 2024   GNSS fixes only
  3.1   pushed over the air from Feb to the start of May 2026, in new builds
        since about March. AGC DAC full scale went from 2400 mV to 2550 mV to
        give the loop more headroom. Log format did not change.

Only alarm the module raises on the gyro is E41 itself. There is nothing in
the field today that watches AGC before that point. We can push a server-side
rule in a couple of days if somebody tells us what it should be, and we can
ask connected modules for a read as often as daily.

Export stops 11/08/2026. Removed modules have their rows up to removal.
```
