# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_Configuration\_Guide\_CG-510F.pdf

[Open the file](inputs/Corvane_Configuration_Guide_CG-510F.pdf) · PDF, 138 KB

```
--- page 1 of 6 ---
Corvane Configuration Guide CG-510 Rev F
Page 1
CORVANE
Flow Products Configuration Guide
CM500 industrial mag  |  CM700 hygienic mag  |  CV200 vortex
CG-510 Rev F, March 2026. For use by authorized representatives with the current U.S. price book.
1. Choosing the meter
CM500
CM700
CV200
Principle
Electromagnetic
Electromagnetic, hygienic
Vortex shedding
Fluids
Conductive liquids and slurries
Food, beverage, CIP solutions
Steam, gas, clean low-viscosity
liquids of any conductivity
Minimum conductivity
5 µS/cm. 20 µS/cm for RO or
demineralized water, boiler feedwater
made up from it, and steam condensate
5 µS/cm
None
Sizes
1/2" to 12"
1" to 4" tube OD
1" to 8"
Process connection
Class 150 or 300 RF, carbon steel
flanges
Tri-Clamp ferrules
Class 150 or 300 RF, CF8M
Power
120 VAC or 24 VDC
120 VAC or 24 VDC
Loop powered, 24 VDC nominal
Outputs
4-20 mA HART, or EtherNet/IP
4-20 mA HART, or EtherNet/IP
4-20 mA HART only
Not for
Steam, gas, hydrocarbons, liquids under
the conductivity limit
Same as CM500
Slurries, fluids with fiber or pulp,
viscosity over 8 cP
A low-conductivity reading does not shift a mag meter gradually. Below the limit the output becomes noisy and then
meaningless. Use the lowest conductivity expected in operation, not the average.
Transmitter mounting
Integral mount allowed up to
CM500, CM700
212 °F maximum process temperature and 122 °F ambient
CV200
450 °F maximum process temperature and 140 °F ambient
Maximum process temperature includes cleaning and steaming-in-place, however short. Above either limit, use remote
mount (code R) and order a cable. Choose the shortest standard cable that covers the route. Cable limits: CM500 and
CM700 150 ft, or 30 ft below 50 µS/cm. CV200 75 ft.

--- page 2 of 6 ---
Corvane Configuration Guide CG-510 Rev F
Page 2
2. Model codes
Enter every position. Options follow the last position after a slash, in the order listed. A configuration with no options ends at
the cable code.
CM500 industrial magnetic flowmeter
CM500-040-RLA1-NIAH-0/G1/C2
Position
Example
Codes
Size
040
005 = 1/2", 010 = 1", 015 = 1-1/2", 020 = 2", 025 = 2-1/2", 030 = 3", 040 = 4", 060 = 6", 080 = 8", 100 = 10", 120
= 12"
Liner
R
R = hard rubber (2" and larger). P = PTFE (all sizes). U = polyurethane (2" and larger)
Electrodes
L
L = 316L. H = Hastelloy C-276. T = tantalum
Flanges
A1
A1 = ANSI Class 150 RF. A3 = ANSI Class 300 RF
Area
N
N = general purpose. D = Class I, Division 2, Groups A-D
Mounting
I
I = integral. R = remote
Power
A
A = 100-240 VAC. D = 24 VDC
Output
H
H = 4-20 mA HART plus pulse. E = EtherNet/IP plus one 4-20 mA
Cable
0
0 = none (integral). 1 = 15 ft. 2 = 30 ft. 3 = 50 ft. 4 = 75 ft. 5 = 100 ft. 6 = 150 ft
Options
/G1/C2
G1 / G2 / G3 = pair of grounding rings in 316L / C-276 / tantalum (tantalum to 4")
C2 = 10-point NIST-traceable calibration with certificate
NS = NSF/ANSI 61 wetted parts (liner R only)
P6 = submersible sensor, IP68 (remote mount only)
CM700 hygienic magnetic flowmeter
CM700-030-FLT-NIAH-0
Position
Example
Codes
Size (tube OD)
030
010 = 1", 015 = 1-1/2", 020 = 2", 025 = 2-1/2", 030 = 3", 040 = 4"
Liner
F
F = PFA, mesh-reinforced, rated for full vacuum
Electrodes
L
L = 316L. H = Hastelloy C-276
Connection
T
T = Tri-Clamp ferrules
Area, mounting, power,
output, cable
NIAH-0
As CM500
Options
C2 only
CV200 vortex flowmeter
CV200-060-F1T-NRH-2/K1
Position
Example
Codes
Size
060
010 = 1", 015 = 1-1/2", 020 = 2", 030 = 3", 040 = 4", 060 = 6", 080 = 8"
Flanges
F1
F1 = Class 150 RF. F3 = Class 300 RF
Sensor
T
S = volumetric, for liquids and gas. T = with integral RTD, mass flow output for saturated steam
Area
N
N = general purpose. D = Class I, Division 2
Mounting
R
I = integral. R = remote
Output
H
H = 4-20 mA HART, loop powered
Cable
2
As CM500, 75 ft maximum
Options
/K1
K1 = installation K-factor correction (section 6)

--- page 3 of 6 ---
Corvane Configuration Guide CG-510 Rev F
Page 3
3. Sizing magnetic flowmeters
Velocity (ft/s) = 0.4085 x flow (US gpm) / bore² (in). Start at line size. Keep line size when the velocities at minimum, normal
and maximum flow are all inside the window for the service. If velocity is too low, step down one size at a time and check
again. Never go larger than the line, and consult the factory before going more than two sizes below it.
Velocity window, ft/s
Service group
At minimum flow
At normal flow
At maximum flow
Clean water and clean plant liquids
1 or more
3 to 12
20 or less
Chemicals, metered flow
1 or more
2 to 10
15 or less
Screened wastewater
1 or more
3 to 10
12 or less
Slurry, sludge, water with sand or grit
1.5 or more
3 to 8
10 or less
Hygienic, low viscosity: juice, milk, CIP
1 or more
3 to 10
12 or less
Hygienic, viscous: paste, purée, syrup
0.3 or more
0.5 to 5
6.5 or less
Meter bore, inches
Size
1/2"
1"
1-1/2"
2"
2-1/2"
3"
4"
6"
8"
10"
12"
CM500
0.59
1.02
1.57
1.99
2.50
3.00
3.94
5.91
7.87
9.84
11.81
CM700
-
0.87
1.37
1.87
2.37
2.87
3.83
-
-
-
-
CM500 flow and velocity by meter size. Use the formula for final selection.

--- page 4 of 6 ---
Corvane Configuration Guide CG-510 Rev F
Page 4
4. Liner and electrode selection
Process fluid
Meter
Liner
Electrodes
Notes
Potable and well water
CM500
R (P below 2")
L
Add NS for potable supply
Softened water, RO reject, cooling and other plant
water
CM500
R (P below 2")
L
Check conductivity limit, section 1
Hot water and boiler feedwater over 176 °F
CM500
P
L
Check conductivity limit, section 1
Screened wastewater
CM500
R
L
Flume water, sludge, slurry, water with grit
CM500
U
L
140 °F maximum
Sodium hydroxide to 50%
CM500
P
H
Never tantalum in caustic
Phosphoric acid to 85%
CM500
P
H
Sulfuric acid to 98%, to 150 °F
CM500
P
T
Nitric acid to 65%
CM500
P
T
Sodium hypochlorite to 12.5%
CM500
P
T
Juice, purée, paste, milk
CM700
F
L
CIP: caustic, nitric or phosphoric acid, rinse
CM700
F
L
CIP or sanitizing cycles with hypochlorite or other
chlorinated cleaner
CM700
F
H
Hot chlorides pit 316L
Liner limits
Liner
Maximum temperature
Sizes
R hard rubber
176 °F
2" to 12"
P PTFE
300 °F
1/2" to 12"
U polyurethane
140 °F
2" to 12"
F PFA (CM700)
300 °F including steaming, full vacuum
1" to 4"
Grounding rings
A mag meter needs an electrical reference to the liquid. Bare metal pipe provides it. In plastic pipe (PVC, CPVC, HDPE,
PVDF, FRP) and in pipe with an insulating or cement lining, order a pair of grounding rings. Ring material matches the
electrodes: G1 with L, G2 with H, G3 with T. CM700 meters in stainless sanitary tube need none.
Flange class
Design pressure must not exceed the flange rating at the maximum process temperature. Interpolate between temperatures.
Use Class 150 where it is sufficient. Maximum working pressure, psig:
Temperature, °F
100
200
300
400
450
CM500 Class 150 (carbon steel)
285
260
230
200
185
CM500 Class 300 (carbon steel)
740
680
655
635
620
CV200 Class 150 (CF8M)
275
235
215
195
187
CV200 Class 300 (CF8M)
720
620
560
515
498
CM500 is limited to the liner temperature above. CM700: 150 psig at 300 °F with high-pressure clamps.

--- page 5 of 6 ---
Corvane Configuration Guide CG-510 Rev F
Page 5
5. Sizing vortex flowmeters
Start at line size. If any minimum-flow check fails, step down one size at a time until all checks pass.
Check
Liquids
Steam
Velocity, ft/s
0.4085 x gpm / D²
0.05093 x lb/h / (ρ x D²)
Minimum velocity at minimum flow
√(40 / ρ)
√(40 / ρ)
Maximum velocity at maximum flow
25 ft/s
250 ft/s
Minimum Reynolds number at minimum
flow
20,000, where Re = 3160 x gpm x SG / (D x cP)
Not limiting in these sizes above the minimum
velocity
Pressure drop at maximum flow, psi
3.4 x 10-5 x ρ x gpm² / D4
5.3 x 10-7 x (lb/h)² / (ρ x D4)
Cavitation
Line pressure (psia) at least 2.8 x pressure drop +
1.3 x vapor pressure (psia)
-
D = bore in inches, ρ = flowing density in lb/ft³ (62.4 x SG for liquids), cP = viscosity. Size steam at operating pressure.
Choose flange class at design pressure.
CV200 bore, inches
Size
1"
1-1/2"
2"
3"
4"
6"
8"
Bore
0.957
1.500
1.939
2.900
3.826
5.761
7.625
Saturated steam
psig
°F
Density, lb/ft³
psig
°F
Density, lb/ft³
15
250
0.0721
125
353
0.3101
30
274
0.1057
150
366
0.3628
45
293
0.1387
175
377
0.4153
60
307
0.1713
200
388
0.4675
75
320
0.2036
225
397
0.5206
100
338
0.2575
250
406
0.5738
6. Installation lengths
Straight run
Upstream
Downstream
CM500, CM700
5 D
2 D
CV200
20 D. From 10 D to 20 D is acceptable with option K1; state the upstream fitting on
the order. Under 10 D, do not install
5 D
D is the nominal meter size. Where the meter is smaller than the line, install concentric reducers and keep the straight run at
meter size.

--- page 6 of 6 ---
Corvane Configuration Guide CG-510 Rev F
Page 6
Face-to-face length (L), inches
Size
CM500, Class 150 and 300
CM700
CV200, Class 150
CV200, Class 300
1/2"
7.87
-
-
-
1"
7.87
5.50
5.90
6.40
1-1/2"
7.87
6.20
6.90
7.40
2"
7.87
6.90
7.70
8.20
2-1/2"
7.87
7.50
-
-
3"
7.87
8.10
8.90
9.70
4"
9.84
9.80
9.80
10.60
6"
11.81
-
11.90
12.80
8"
13.78
-
14.10
15.10
10"
17.72
-
-
-
12"
19.69
-
-
-
A pair of grounding rings adds 0.24" to the CM500 length. Line gaskets are not included. CM500 and CV200 tolerance +0 /
-0.12".
7. Before releasing an order
• Full model code, tag number and process data for each meter.
• CV200 with K1: upstream fitting and distance in diameters.
• Remote mount: transmitter location and cable length.
• Calibration range and units. Factory default is zero to the stated maximum flow.
Corvane Flow Products, 1180 Huffman Works Road, Dayton, Ohio 45424. Specifications may change without notice. CG-510 Rev F replaces Rev
E.
```

## Corvane\_Price\_Book\_PB-26B.xlsx

[Open the file](inputs/Corvane_Price_Book_PB-26B.xlsx) · Excel workbook, 15 KB

**Sheet: Terms**

| CORVANE FLOW PRODUCTS - U.S. LIST PRICE BOOK PB-26B |   |
|---|---|
| Effective July 1, 2026 through December 31, 2026. U.S. dollars. Use with Configuration Guide CG-510 Rev F. |   |
| 1. Net price = list x multiplier. Multiplier applies to the complete configured item: base plus all adders. |   |
| 2. Orders dated on or before 12/31/2026 are honored at these prices. |   |
| 3. List prices are FOB factory, Dayton, Ohio. Freight prepaid and added. Sales tax not included. |   |
| 4. Standard documentation set, stainless tag and 5-point wet calibration are included in base price. |   |
| Account class | Multiplier |
| End user, single items | 0.95 |
| End user, project (list total over \$50,000) | 0.9 |
| Contractor | 0.92 |
| OEM agreement | 0.85 |

**Sheet: CM500**

| CM500 industrial magnetic flowmeter - list price |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Size code | Size (in) | Base, Class 150 (A1) | Adder, Class 300 (A3) | Adder, PTFE liner (P) | Adder, polyurethane liner (U) | Ground rings, pair, 316L (G1) | Ground rings, pair, C-276 (G2) | Ground rings, pair, tantalum (G3) |
| 005 | 1/2 | 2390 | 140 | 0 | n/a | 110 | 265 | 790 |
| 010 | 1 | 2450 | 150 | 0 | n/a | 120 | 290 | 910 |
| 015 | 1-1/2 | 2560 | 165 | 0 | n/a | 135 | 345 | 1240 |
| 020 | 2 | 2780 | 190 | 145 | 210 | 150 | 410 | 1680 |
| 025 | 2-1/2 | 2890 | 215 | 170 | 235 | 170 | 480 | 2150 |
| 030 | 3 | 3050 | 240 | 195 | 265 | 190 | 560 | 2690 |
| 040 | 4 | 3380 | 330 | 255 | 330 | 230 | 720 | 3840 |
| 060 | 6 | 4420 | 520 | 390 | 480 | 310 | 1090 | n/a |
| 080 | 8 | 5690 | 790 | 540 | 650 | 420 | 1560 | n/a |
| 100 | 10 | 7640 | 1120 | 760 | 880 | 560 | 2140 | n/a |
| 120 | 12 | 9180 | 1490 | 980 | 1120 | 690 | 2790 | n/a |
| Base price: Class 150 carbon steel flanges, 316L electrodes, integral transmitter, general purpose, 4-20 mA HART, either power supply. |   |   |   |   |   |   |   |   |
| Base liner: PTFE in sizes 005-015 (no adder); hard rubber (R) in sizes 020-120 (no adder). Electrode, output and other adders: see Options. |   |   |   |   |   |   |   |   |

**Sheet: CM700**

| CM700 hygienic magnetic flowmeter - list price |   |   |
|---|---|---|
| Size code | Tube OD (in) | Base, PFA liner, Tri-Clamp (T) |
| 010 | 1 | 3420 |
| 015 | 1-1/2 | 3610 |
| 020 | 2 | 3960 |
| 025 | 2-1/2 | 4180 |
| 030 | 3 | 4490 |
| 040 | 4 | 5260 |
| Base price: PFA liner, 316L electrodes, 304 SS transmitter housing, integral, general purpose, 4-20 mA HART, either power supply. |   |   |

**Sheet: CV200**

| CV200 vortex flowmeter - list price |   |   |   |
|---|---|---|---|
| Size code | Size (in) | Base, Class 150 (F1) | Adder, Class 300 (F3) |
| 010 | 1 | 2740 | 220 |
| 015 | 1-1/2 | 2870 | 240 |
| 020 | 2 | 3050 | 265 |
| 030 | 3 | 3590 | 340 |
| 040 | 4 | 4240 | 455 |
| 060 | 6 | 6380 | 720 |
| 080 | 8 | 8940 | 1080 |
| Base price: CF8M body and shedder, sensor code S, integral electronics, general purpose, loop powered 4-20 mA HART. |   |   |   |

**Sheet: Options**

| Options and adders - list price |   |   |   |   |
|---|---|---|---|---|
| Code group | Code | Description | Applies to | List adder |
| Electrode | H | Hastelloy C-276 electrodes | CM500, CM700 | 390 |
| Electrode | T | Tantalum electrodes | CM500 | 1150 |
| Area | D | Class I Div 2 approval | CM500, CM700, CV200 | 260 |
| Mounting | R | Remote transmitter, CM500 / CM700 (cable extra) | CM500, CM700 | 420 |
| Mounting | R | Remote electronics, CV200 (cable extra) | CV200 | 510 |
| Output | E | EtherNet/IP plus one 4-20 mA | CM500, CM700 | 380 |
| Power | A / D | 120 VAC or 24 VDC | CM500, CM700 | 0 |
| Sensor | T | Integral RTD, mass flow for saturated steam | CV200 | 780 |
| Cable | 1 | Sensor cable, 15 ft | All, remote only | 95 |
| Cable | 2 | Sensor cable, 30 ft | All, remote only | 165 |
| Cable | 3 | Sensor cable, 50 ft | All, remote only | 255 |
| Cable | 4 | Sensor cable, 75 ft | All, remote only | 370 |
| Cable | 5 | Sensor cable, 100 ft | All, remote only | 480 |
| Cable | 6 | Sensor cable, 150 ft | All, remote only | 705 |
| Option | C2 | 10-point NIST-traceable calibration with certificate | CM500, CM700 | 450 |
| Option | NS | NSF/ANSI 61 wetted parts, hard rubber liner | CM500 | 0 |
| Option | P6 | Submersible sensor, IP68, potted cable entry | CM500, remote only | 690 |
| Option | K1 | Installation K-factor correction | CV200 | 225 |

**Sheet: Lead times**

| Standard lead times, weeks from receipt of order to ship |   |   |
|---|---|---|
| Type | Item | Weeks |
| Base | CM500 | 6 |
| Base | CM700 | 7 |
| Base | CV200 | 9 |
| Adder | Sizes 100 and 120 | 1 |
| Adder | Electrode H | 1 |
| Adder | Electrode T | 3 |
| Adder | Output E | 1 |
| Adder | Area D | 2 |
| Adder | Option C2 | 1 |
| Adder | Option P6 | 2 |
| Adder | CV200 with Class 300 flanges | 2 |
| Lead time = base weeks + the single largest adder that applies. Adders are not cumulative. Options not listed do not add time. |   |   |
| Factory shutdown Dec 24 - Jan 1: add 1 week to every order placed before the shutdown and shipping after it. |   |   |
| Transit to Northern California: allow 1 week after ship date. |   |   |
| Expedite (CV200 only): takes 3 weeks off lead time. Charge is 6% of the configured item's list price, billed net, no multiplier. |   |   |

## Malia\_Kim\_2026-11-13\_instrument\_list\_Rev2.eml

[Open the file](inputs/Malia_Kim_2026-11-13_instrument_list_Rev2.eml) · email, 2 KB

```
From: Malia Kim <mkim@yolocrestpacking.com>
To: Susan Wilson <swilson@tuleforkinstrument.com>
Cc: William Little <wlittle@yolocrestpacking.com>
Date: Fri, 13 Nov 2026 15:26:41 -0800
Subject: Q-26-0417 - instrument list Rev 2

Susan,

We closed out design review this week and the flow meter list moved. Rev 2 is YCP-I-001_Instrument_List_Rev2.xlsx, red is what changed from the Rev 1 list Tuan quoted on. Short version:

- Boiler 1 is being replaced, not retubed. The header runs at 200 psig now. New RO goes in ahead of the DA, so conductivity drops a lot on FIT-401 and FIT-405. FIT-406 is new, on the RO reject.
- Second flume is in scope, so FIT-110 goes on a 12" HDPE main.
- FIT-220 moves past the flash cooler to the sterile side and gets steamed with the filler.
- Sanitation wants a hypochlorite step in the CIP cycle (FIT-301, 302).
- Neutralization acid is now sulfuric. The caustic day tank got smaller, so FIT-310 flow is down.
- FIT-411 moved to the mezzanine. Straight run is what it is up there.
- FIT-501 goes in the lift station vault. Classified, and the vault floods most winters.
- FIT-212 is out, we are keeping the Coriolis. FIT-505 is new.
- Controls is going EtherNet/IP and 24 VDC. If a meter only comes in 4-20, leave it 4-20, I have spare analog inputs. FIT-101 stays 120 VAC and HART to the well-house RTU.

I would rather have integral transmitters. Go remote only where the list says so or Corvane requires it.

What I need back:

1. Full model number and face-to-face for every meter, and which ones need reducers. Our fabricator starts spools off your sheet.
2. Everything on site in Woodland by Friday, February 26. I can have the PO to you Friday, December 4. If something won't make that on standard lead time, show the expedite as its own line so I can see what it costs.
3. What changed from Rev A, meter by meter, with the reason and the price difference. William has to take it through our change approval.

Thanks,
Malia

Malia Kim
Controls Engineer, Yolo Crest Packing Co.
Woodland, CA  |  530-555-0168
```

## Q-26-0417\_RevA\_Configuration.xlsx

[Open the file](inputs/Q-26-0417_RevA_Configuration.xlsx) · Excel workbook, 18 KB

**Sheet: Configuration**

| TULE FORK INSTRUMENT CO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Process instrumentation sales &amp; application   \|   2417 Del Paso Industrial Ct, Suite 4, Sacramento, CA 95834   \|   (916) 555-0142 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote Q-26-0417  Rev A   -   Flow meter configuration schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For: Yolo Crest Packing Co., Woodland, CA    Attn: Malia Kim    Project 27-03    Basis: YCP-I-001 Rev 1 (10/06/2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date: 10/14/2026    Prepared by: Tuan Fox    Manufacturer: Corvane Flow Products, guide CG-510 Rev F, price book PB-26B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Tag | Service | Line size (in) | Meter size (in) | Reducers req'd | Model number | Configured description | Face-to-face (in) | Qty | List each (\$) | Net each (\$) | Net ext. (\$) | Lead time (wks ARO) | Remarks |
| 1 | FIT-101 | Well 3 supply to plant (potable) | 8 | 8 | No | CM500-080-RLA1-NIAH-0/C2/NS | 8" mag, hard rubber liner, 316L electrodes, Class 150, integral, 120 VAC, 4-20 mA HART, 10-pt NIST cert, NSF 61 | 13.78 | 1 | 6140 | 5526 | 5526 | 7 | Hard rubber / 316L, NSF 61 for potable supply. |
| 2 | FIT-110 | Flume water recirculation | 10 | 10 | No | CM500-100-ULA1-NIAH-0 | 10" mag, polyurethane liner, 316L electrodes, Class 150, integral, 120 VAC, 4-20 mA HART | 17.72 | 1 | 8520 | 7668 | 7668 | 7 |   |
| 3 | FIT-205 | Hot break juice to finishers | 4 | 4 | No | CM700-040-FLT-NIAH-0 | 4" hygienic mag, PFA liner, 316L electrodes, Tri-Clamp, integral, 120 VAC, 4-20 mA HART | 9.8 | 1 | 5260 | 4734 | 4734 | 7 |   |
| 4 | FIT-212 | Finisher juice to evaporator feed | 3 | 3 | No | CM700-030-FLT-NIAH-0 | 3" hygienic mag, PFA liner, 316L electrodes, Tri-Clamp, integral, 120 VAC, 4-20 mA HART | 8.1 | 1 | 4490 | 4041 | 4041 | 7 |   |
| 5 | FIT-220 | Paste to aseptic filler | 3 | 3 | No | CM700-030-FLT-NIAH-0 | 3" hygienic mag, PFA liner, 316L electrodes, Tri-Clamp, integral, 120 VAC, 4-20 mA HART | 8.1 | 1 | 4490 | 4041 | 4041 | 7 |   |
| 6 | FIT-301 | CIP supply | 2-1/2 | 2-1/2 | No | CM700-025-FLT-NIAH-0 | 2-1/2" hygienic mag, PFA liner, 316L electrodes, Tri-Clamp, integral, 120 VAC, 4-20 mA HART | 7.5 | 1 | 4180 | 3762 | 3762 | 7 |   |
| 7 | FIT-302 | CIP return | 3 | 3 | No | CM700-030-FLT-NIAH-0 | 3" hygienic mag, PFA liner, 316L electrodes, Tri-Clamp, integral, 120 VAC, 4-20 mA HART | 8.1 | 1 | 4490 | 4041 | 4041 | 7 |   |
| 8 | FIT-310 | Bulk caustic to CIP make-up | 1 | 1 | No | CM500-010-PHA1-NIAH-0/G2 | 1" mag, PTFE liner, C-276 electrodes, Class 150, integral, 120 VAC, 4-20 mA HART, C-276 ground rings (pair) | 8.11 | 1 | 3130 | 2817 | 2817 | 7 | Ground rings: CPVC pipe. Face-to-face includes rings. |
| 9 | FIT-312 | Acid to wastewater neutralization | 1 | 1 | No | CM500-010-PHA1-NIAH-0/G2 | 1" mag, PTFE liner, C-276 electrodes, Class 150, integral, 120 VAC, 4-20 mA HART, C-276 ground rings (pair) | 8.11 | 1 | 3130 | 2817 | 2817 | 7 | Ground rings: CPVC pipe. Face-to-face includes rings. |
| 10 | FIT-401 | Boiler feedwater | 3 | 3 | No | CM500-030-PLA3-NRAH-2 | 3" mag, PTFE liner, 316L electrodes, Class 300, remote w/ 30 ft cable, 120 VAC, 4-20 mA HART | 7.87 | 1 | 4070 | 3663 | 3663 | 6 | Remote: 250 °F design is over the 212 °F integral limit. Class 300: 300 psig design. |
| 11 | FIT-405 | Softened make-up water to DA | 2 | 2 | No | CM500-020-RLA1-NIAH-0 | 2" mag, hard rubber liner, 316L electrodes, Class 150, integral, 120 VAC, 4-20 mA HART | 7.87 | 1 | 2780 | 2502 | 2502 | 6 |   |
| 12 | FIT-410 | Boiler 1 main steam | 8 | 8 | No | CV200-080-F1T-NRH-3 | 8" vortex, CF8M, Class 150 RF, integral RTD, remote w/ 50 ft cable, loop powered, 4-20 mA HART | 14.1 | 1 | 10485 | 9436.5 | 9436.5 | 9 | Saturated steam mass flow from integral RTD. |
| 13 | FIT-411 | Steam to evaporators | 6 | 6 | No | CV200-060-F1T-NIH-0 | 6" vortex, CF8M, Class 150 RF, integral RTD, integral, loop powered, 4-20 mA HART | 11.9 | 1 | 7160 | 6444 | 6444 | 9 | Saturated steam mass flow from integral RTD. |
| 14 | FIT-420 | Condensate return, pumped | 3 | 3 | No | CV200-030-F1S-NIH-0 | 3" vortex, CF8M, Class 150 RF, integral, loop powered, 4-20 mA HART | 8.9 | 1 | 3590 | 3231 | 3231 | 9 | Vortex: condensate at 8 µS/cm is below the 20 µS/cm mag limit. |
| 15 | FIT-501 | Process wastewater to land application | 8 | 8 | No | CM500-080-RLA1-NIAH-0/G1/C2 | 8" mag, hard rubber liner, 316L electrodes, Class 150, integral, 120 VAC, 4-20 mA HART, 316L ground rings (pair), 10-pt NIST cert | 14.02 | 1 | 6560 | 5904 | 5904 | 7 | Ground rings: cement-lined pipe. Face-to-face includes rings. |
|   |   |   |   |   |   |   | TOTAL, FOB factory, freight and tax extra |   |   | 78475 |   | 70627.5 |   |   |

**Sheet: Sizing**

| TULE FORK INSTRUMENT CO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Process instrumentation sales &amp; application   \|   2417 Del Paso Industrial Ct, Suite 4, Sacramento, CA 95834   \|   (916) 555-0142 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote Q-26-0417  Rev A   -   Sizing and process basis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Fluid | Service group | Line size (in) | Line material | Flow min | Flow normal | Flow max | Units | Temp max (°F) | Press. design (psig) | Cond. (µS/cm) | Steam density (lb/ft³) | Meter | Meter bore (in) | Vel. min (ft/s) |
| FIT-101 | Well water | Clean water | 8 | Carbon steel | 350 | 950 | 1250 | gpm | 80 | 125 | 620 | - | CM500 8" | 7.87 | 2.31 |
| FIT-110 | Tomato flume water: soil, sand, vine | Slurry / grit | 10 | Carbon steel | 700 | 1700 | 2200 | gpm | 120 | 60 | 1150 | - | CM500 10" | 9.84 | 2.95 |
| FIT-205 | Tomato juice w/ pulp, 5.5 °Brix | Hygienic, low viscosity | 4 | 304L SS tube OD | 150 | 320 | 400 | gpm | 205 | 100 | 6500 | - | CM700 4" | 3.83 | 4.18 |
| FIT-212 | Tomato juice, 5.5 °Brix | Hygienic, low viscosity | 3 | 304L SS tube OD | 80 | 170 | 220 | gpm | 200 | 100 | 6500 | - | CM700 3" | 2.87 | 3.97 |
| FIT-220 | Tomato paste, 31 °Brix | Hygienic, viscous | 3 | 304L SS tube OD | 25 | 55 | 75 | gpm | 210 | 150 | 9000 | - | CM700 3" | 2.87 | 1.24 |
| FIT-301 | NaOH 2% / nitric 1% / rinse | Hygienic, low viscosity | 2-1/2 | 304L SS tube OD | 70 | 110 | 140 | gpm | 190 | 100 | 60000 | - | CM700 2-1/2" | 2.37 | 5.09 |
| FIT-302 | NaOH 2% / nitric 1% / rinse | Hygienic, low viscosity | 3 | 304L SS tube OD | 70 | 110 | 140 | gpm | 190 | 100 | 60000 | - | CM700 3" | 2.87 | 3.47 |
| FIT-310 | NaOH 50% | Chemicals, metered | 1 | CPVC Sch 80 | 4 | 9 | 12 | gpm | 110 | 90 | 180000 | - | CM500 1" | 1.02 | 1.57 |
| FIT-312 | Phosphoric acid 75% | Chemicals, metered | 1 | CPVC Sch 80 | 3 | 6 | 10 | gpm | 105 | 90 | 120000 | - | CM500 1" | 1.02 | 1.18 |
| FIT-401 | Boiler feedwater, softened make-up | Clean water | 3 | Carbon steel | 50 | 105 | 150 | gpm | 250 | 300 | 350 | - | CM500 3" | 3 | 2.27 |
| FIT-405 | Softened water | Clean water | 2 | 304L SS | 20 | 45 | 60 | gpm | 85 | 125 | 480 | - | CM500 2" | 1.99 | 2.06 |
| FIT-410 | Saturated steam | Steam | 8 | Carbon steel | 8000 | 28000 | 40000 | lb/h | 366 | 150 | - | 0.3101 | CV200 8" | 7.625 | 22.6 |
| FIT-411 | Saturated steam | Steam | 6 | Carbon steel | 9000 | 18000 | 24000 | lb/h | 338 | 100 | - | 0.1713 | CV200 6" | 5.761 | 80.6 |
| FIT-420 | Steam condensate | Clean water | 3 | 304L SS | 30 | 80 | 110 | gpm | 212 | 100 | 8 | - | CV200 3" | 2.9 | 1.46 |
| FIT-501 | Screened wastewater | Screened wastewater | 8 | Ductile iron, cement-lined | 300 | 1050 | 1400 | gpm | 100 | 100 | 1900 | - | CM500 8" | 7.87 | 1.98 |
| Liquid velocity = 0.4085 x gpm / bore². Steam velocity = 0.05093 x lb/h / (density x bore²). Bores, limits and steam densities from CG-510 sections 3 and 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FIT-401 at 350 µS/cm is above the 20 µS/cm minimum for boiler and condensate water. FIT-420 at 8 µS/cm is not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vortex minimum velocity (40/density)^0.5: FIT-410 11.4 ft/s, FIT-411 15.3 ft/s, FIT-420 0.8 ft/s. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Price build**

| Q-26-0417 Rev A  -  List price build-up from PB-26B (U.S. \$) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Multiplier | 0.9 | End user, project (list total over \$50,000) |   |   |   |   |   |   |   |   |   |   |
| Tag | Model number | Base incl. flange class | Liner | Electrode | Sensor (RTD) | Area | Remote mount | Output | Cable | Options | Option codes | List total |
| FIT-101 | CM500-080-RLA1-NIAH-0/C2/NS | 5690 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 450 | C2, NS | 6140 |
| FIT-110 | CM500-100-ULA1-NIAH-0 | 7640 | 880 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 8520 |
| FIT-205 | CM700-040-FLT-NIAH-0 | 5260 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 5260 |
| FIT-212 | CM700-030-FLT-NIAH-0 | 4490 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 4490 |
| FIT-220 | CM700-030-FLT-NIAH-0 | 4490 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 4490 |
| FIT-301 | CM700-025-FLT-NIAH-0 | 4180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 4180 |
| FIT-302 | CM700-030-FLT-NIAH-0 | 4490 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 4490 |
| FIT-310 | CM500-010-PHA1-NIAH-0/G2 | 2450 | 0 | 390 | 0 | 0 | 0 | 0 | 0 | 290 | G2 | 3130 |
| FIT-312 | CM500-010-PHA1-NIAH-0/G2 | 2450 | 0 | 390 | 0 | 0 | 0 | 0 | 0 | 290 | G2 | 3130 |
| FIT-401 | CM500-030-PLA3-NRAH-2 | 3290 | 195 | 0 | 0 | 0 | 420 | 0 | 165 | 0 | - | 4070 |
| FIT-405 | CM500-020-RLA1-NIAH-0 | 2780 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 2780 |
| FIT-410 | CV200-080-F1T-NRH-3 | 8940 | 0 | 0 | 780 | 0 | 510 | 0 | 255 | 0 | - | 10485 |
| FIT-411 | CV200-060-F1T-NIH-0 | 6380 | 0 | 0 | 780 | 0 | 0 | 0 | 0 | 0 | - | 7160 |
| FIT-420 | CV200-030-F1S-NIH-0 | 3590 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | 3590 |
| FIT-501 | CM500-080-RLA1-NIAH-0/G1/C2 | 5690 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 870 | G1, C2 | 6560 |

**Sheet: Notes**

| TULE FORK INSTRUMENT CO. |   |
|---|---|
| Process instrumentation sales &amp; application   \|   2417 Del Paso Industrial Ct, Suite 4, Sacramento, CA 95834   \|   (916) 555-0142 |   |
| Quote Q-26-0417  Rev A   -   Notes and clarifications |   |
| 1 | Prices firm for 60 days from quote date. Net 30. FOB factory, Dayton, OH; freight prepaid and added; sales tax not included. |
| 2 | Lead times are weeks from receipt of order to ship, per PB-26B. Add 1 week transit to Woodland. Orders open across the factory shutdown (Dec 24 - Jan 1) add 1 week. |
| 3 | Line reducers, companion flanges, ferrules, gaskets, bolting, conduit and installation are by others. |
| 4 | Configurations are based on the process data in YCP-I-001 Rev 1, repeated on the Sizing tab. Any change in fluid, conductivity, temperature or pressure should come back to us for review. |
| 5 | Transmitters on 120 VAC except loop-powered vortex meters, which need 24 VDC from the analog input card. |
| 6 | CM500 and CM700 meters must be mounted so that the tube stays full. Electrode axis horizontal. |
| 7 | Start-up assistance, one day on site, is included at no charge for orders over \$50,000 net. |

## YCP-I-001\_Instrument\_List\_Rev2.xlsx

[Open the file](inputs/YCP-I-001_Instrument_List_Rev2.xlsx) · Excel workbook, 12 KB

**Sheet: Flow instruments**

| YOLO CREST PACKING CO. - WOODLAND PLANT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INSTRUMENT LIST - FLOW   Doc. YCP-I-001   Rev 2   11/12/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project 27-03 Off-season utilities &amp; CIP metering    Prepared: M. Kim    Checked: W. Little |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entries in red changed from Rev 1 (10/06/2026). Line sizes NPS except sanitary lines (tube OD). All pressures psig. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev | Tag | Service | Fluid | Line size (in) | Line material | Flow min | Flow normal | Flow max | Flow units | Temp normal (°F) | Temp max / design (°F) | Press. oper. | Press. design | SG | Visc. (cP) |
| 1 | FIT-101 | Well 3 supply to plant (potable) | Well water | 8" | Carbon steel | 350 | 950 | 1250 | gpm | 65 | 80 | 75 | 125 | 1 | 1.05 |
| 2 | FIT-110 | Flume water recirculation | Tomato flume water: soil, sand, vine | 12" | HDPE DR 17 | 900 | 2300 | 2900 | gpm | 95 | 120 | 25 | 60 | 1 | 0.7 |
| 2 | FIT-205 | Hot break juice to finishers | Tomato juice w/ pulp, 5.5 °Brix | 4" | 304L SS tube OD | 150 | 320 | 400 | gpm | 200 | 205 | 40 | 100 | 1.02 | 30 |
| 2 | FIT-212 | Finisher juice to evaporator feed | Tomato juice, 5.5 °Brix | 3" | 304L SS tube OD | 80 | 170 | 220 | gpm | 185 | 200 | 35 | 100 | 1.02 | 15 |
| 2 | FIT-220 | Paste to aseptic filler, sterile side | Tomato paste, 31 °Brix | 3" | 304L SS tube OD | 20 | 40 | 60 | gpm | 100 | 285 | 90 | 150 | 1.14 | 4000 |
| 2 | FIT-301 | CIP supply | NaOH 2% / nitric 1% / NaOCl 200 ppm / rinse | 2-1/2" | 304L SS tube OD | 70 | 110 | 140 | gpm | 180 | 190 | 45 | 100 | 1.02 | 0.4 |
| 2 | FIT-302 | CIP return | NaOH 2% / nitric 1% / NaOCl 200 ppm / rinse | 3" | 304L SS tube OD | 70 | 110 | 140 | gpm | 170 | 190 | 20 | 100 | 1.02 | 0.4 |
| 2 | FIT-310 | Bulk caustic to CIP make-up | NaOH 50% | 1" | CPVC Sch 80 | 2 | 4 | 6 | gpm | 85 | 110 | 30 | 90 | 1.53 | 45 |
| 2 | FIT-312 | Acid to wastewater neutralization | Sulfuric acid 93% | 1" | CPVC Sch 80 | 3 | 6 | 10 | gpm | 75 | 105 | 30 | 90 | 1.83 | 22 |
| 2 | FIT-401 | Boiler feedwater | Boiler feedwater, RO make-up | 3" | Carbon steel | 50 | 105 | 150 | gpm | 227 | 250 | 240 | 325 | 0.953 | 0.25 |
| 2 | FIT-405 | RO permeate make-up to DA | RO permeate | 2" | 304L SS | 10 | 35 | 50 | gpm | 70 | 85 | 60 | 125 | 1 | 0.98 |
| 2 | FIT-406 | RO reject to flume make-up | RO reject | 1-1/2" | PVC Sch 80 | 8 | 15 | 22 | gpm | 70 | 85 | 40 | 90 | 1 | 0.98 |
| 2 | FIT-410 | Boiler 1 main steam | Saturated steam | 8" | Carbon steel | 4000 | 26000 | 45000 | lb/h | 388 | 406 | 200 | 250 | - | - |
| 2 | FIT-411 | Steam to evaporators | Saturated steam | 6" | Carbon steel | 9000 | 18000 | 24000 | lb/h | 307 | 338 | 60 | 100 | - | - |
| 2 | FIT-420 | Condensate return, pumped | Steam condensate | 3" | 304L SS | 30 | 80 | 110 | gpm | 205 | 212 | 35 | 100 | 0.96 | 0.3 |
| 2 | FIT-501 | Process wastewater to land application | Screened wastewater | 8" | Ductile iron, cement-lined | 250 | 1150 | 1500 | gpm | 85 | 100 | 30 | 100 | 1 | 0.8 |
| 2 | FIT-505 | DAF sludge to truck tank | DAF sludge, 3-5% solids, grit | 3" | 304L SS | 35 | 75 | 110 | gpm | 85 | 100 | 35 | 100 | 1.02 | 150 |
| NOTES |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Output: EtherNet/IP where the manufacturer offers it on that meter; otherwise 4-20 mA HART to spare analog inputs in RIO-4. FIT-101 stays on the existing well-house RTU. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Transmitter mount: "Integral" is preferred. Where the manufacturer requires remote, use the route distance shown (slack included). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Straight run is measured at the planned meter location, from the fitting named to the meter flange, and is available for any meter size up to line size. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Line reducers, companion flanges, ferrules, gaskets and bolting by mechanical contractor. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Revision history**

| YCP-I-001 revision history |   |   |   |
|---|---|---|---|
| Rev | Date | By | Description |
| 0 | 09/15/2026 | MK | Issued for internal review |
| 1 | 10/06/2026 | MK | Issued for quotation |
| 2 | 11/12/2026 | MK | Design review 11/10. Boiler 1 replaced (FIT-410). RO added ahead of DA: FIT-401, FIT-405 revised, FIT-406 added. Second flume and 12" HDPE main: FIT-110. FIT-212 deleted. FIT-220 moved to sterile side. Hypochlorite step added to CIP: FIT-301, FIT-302. Caustic day tank resized: FIT-310. … |
