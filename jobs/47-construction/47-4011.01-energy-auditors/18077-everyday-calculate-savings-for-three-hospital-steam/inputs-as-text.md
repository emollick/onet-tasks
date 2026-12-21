# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KPG\_Savings\_Calculation\_Guide\_Steam\_2026.1.pdf

[Open the file](inputs/KPG_Savings_Calculation_Guide_Steam_2026.1.pdf) · PDF, 40 KB

```
--- page 1 of 3 ---
Kaw Prairie Gas Company  |  Savings Calculation Guide, Steam Systems, Rev. 2026.1
Page 1
Savings Calculation Guide
Steam Systems  |  Custom Gas Efficiency Program  |  Rev. 2026.1, effective January 1, 2026
Kaw Prairie Gas Company, Energy Services, Topeka, Kansas
This guide covers steam trap, pipe insulation and boiler combustion projects submitted under the Custom
program. Calculations follow the methods and factors below so that projects are reviewed on the same basis.
1. General
•
Savings are annual, at the customer's meter, in therms. The baseline is the most recent 12 full months of
boiler gas use.
•
1 Mcf = 1.019 MMBtu (12-month average, Topeka delivery zone). 1 MMBtu = 10 therms. Higher heating value
is used throughout.
•
Gas cost savings use the customer's marginal price per therm. Fixed monthly charges are not savings.
•
CO2 from natural gas: 53.06 kg per MMBtu.
•
Atmospheric pressure, Topeka: 14.2 psia.
•
Water, sewer and chemical treatment savings are real but are not claimed under this program.
•
Operating hours come from plant records or metering where they exist.
2. Projects with more than one measure
Measures that reduce steam load (traps, insulation) are calculated first, using the existing plant efficiency. Their
savings add. Measures that change boiler efficiency are calculated last, on the fuel that remains after the load
measures. Spread the load reduction over all boilers and firing ranges in proportion to baseline fuel.
3. Existing plant efficiency
Take combustion efficiency at each test point from Table 1, interpolating on both flue gas O2 and net stack
temperature. Use Table 1 rather than the analyzer's own efficiency readout, so that existing and proposed cases
are on the same basis. Net stack temperature is stack temperature less combustion air temperature. Deduct 2.5
percentage points for radiation, convection and blowdown to get fuel-to-steam efficiency. The plant figure is
the average over all boilers and firing ranges, weighted by baseline fuel.
Table 1. Combustion efficiency, natural gas, % of HHV
Flue gas O₂, %
Net stack
200 °F
Net stack
300 °F
Net stack
400 °F
Net stack
500 °F
2.0
85.4
83.1
80.8
78.4
3.0
85.2
82.8
80.4
77.9
5.0
84.7
82.1
79.5
76.7
7.0
84.1
81.2
78.2
75.2
10.0
82.8
79.3
75.6
71.9
Source: U.S. DOE Steam Tip Sheet No. 4. Dry gas, complete combustion.
4. Steam traps
Only traps found failed open (BT, LK or RC) save energy. Traps that are plugged should be repaired but carry no
savings. Steam loss per trap, lb/h:
W = 24.24 × Pa × D² × FT × Kb

--- page 2 of 3 ---
Kaw Prairie Gas Company  |  Savings Calculation Guide, Steam Systems, Rev. 2026.1
Page 2
Pa is inlet pressure in psia, D is orifice diameter in inches. The constant 24.24 is Napier's equation with a
discharge coefficient of 0.60 already included.
Table 2. Failure factor, FT
Condition
BT, blow-through
LK, leaking
RC, rapid cycling
Factor
0.55
0.25
0.12
Kb is 1.0 when flow through the orifice is critical, that is when r = P2/Pa is 0.58 or less, both in psia. Above that:
Kb = √[ 1 − ((r − 0.58) / 0.42)² ]
P2 is atmospheric for vented receivers and drains, and flash tank pressure for traps discharging to a flash tank.
Energy lost per pound is the enthalpy of saturated steam at line pressure (Table 3) less that of makeup water, 28
Btu/lb. Multiply by the destination factor: 1.00 for a vented receiver or drain, 0.30 for a flash tank that feeds a
low pressure main (annual average, allowing for hours when the main cannot take the flash).
Fuel saved = W × hours × (hg − 28) × destination factor ÷ plant fuel-to-steam efficiency
Table 3. Saturated steam
Pressure, psig
Temperature, °F
hg, Btu/lb
5
227
1,156
15
250
1,164
60
307
1,182
100
338
1,190
Table 4. Orifice diameter to use when it cannot be read in place, inches
Trap type
15 psig and under
16 to 75 psig
Over 75 psig
Inverted bucket
1/4
3/16
1/8
Float and thermostatic
1/4
3/16
1/8
Thermodynamic disc
5/32
5/32
5/32
Thermostatic
3/16
1/8
1/8
5. Pipe and fitting insulation
Table 5 gives heat loss in still air at 80 °F ambient for bare steel pipe and for pipe insulated to the program
minimum thickness. Use the saturation temperature at line pressure as the surface temperature. For any other
ambient temperature Ta, multiply both values by (Ts − Ta) / (Ts − 80).
Pipe: heat saved = (bare − insulated) × length × hours
Fittings: heat saved = 0.85 × bare × equivalent length (Table 6) × quantity × hours
Tanks: heat saved = (bare − insulated) × surface area × hours
Fittings are assumed to get removable covers, which is where the 0.85 comes from. Divide heat saved by the
plant fuel-to-steam efficiency to get fuel.
Heat from bare lines in a conditioned space offsets the heating system in winter. For those lines count only hours
outside the heating season, taken as the hours the heating main is not charged. Lines in plants, tunnels,
mechanical rooms and penthouses count for all the hours they are hot.

--- page 3 of 3 ---
Kaw Prairie Gas Company  |  Savings Calculation Guide, Steam Systems, Rev. 2026.1
Page 3
Table 5. Heat loss, Btu/h per linear foot (last row: Btu/h per square foot)
NPS, in
185 °F
1.5 in. insul.
227 °F
1.5 in. insul.
250 °F
1.5 in. insul.
307 °F
2.5 in. insul.
338 °F
2.5 in. insul.
Bare
Insul.
Bare
Insul.
Bare
Insul.
Bare
Insul.
Bare
Insul.
1/2
58
9
89
13
108
15
159
17
191
19
3/4
71
10
109
14
131
17
194
18
233
21
1
86
11
133
16
161
19
238
20
285
24
1-1/4
107
13
164
18
198
22
294
23
352
27
1-1/2
120
14
185
20
224
24
333
25
399
29
2
148
16
227
23
276
27
409
28
491
33
2-1/2
176
18
271
26
329
31
489
31
586
37
3
212
21
326
30
395
36
588
36
706
42
4
268
25
413
37
501
43
745
42
895
49
6
386
34
596
50
724
59
1,078
56
1,295
65
8
497
43
768
62
932
73
1,388
69
1,669
80
Flat, per ft²
219
12
338
18
410
21
612
29
736
34
Horizontal pipe, emittance 0.80 bare and 0.90 jacketed, mineral fiber insulation. Flat row is for tanks and vessels with 2 in.
insulation. 185 °F is pumped condensate; 227, 250, 307 and 338 °F are 5, 15, 60 and 100 psig steam.
Table 6. Equivalent length of bare pipe, feet per fitting
NPS, in
Valve
Flange pair
Strainer
3/4
1.9
0.8
1.6
1
2.1
0.9
1.8
1-1/2
2.6
1.0
2.1
2
3.2
1.1
2.4
2-1/2
3.4
1.2
2.6
3
3.6
1.2
2.8
4
3.8
1.3
3.0
6
4.2
1.4
3.4
8
4.7
1.5
3.8
6. Boiler combustion controls
Compare existing and proposed efficiency at each firing range for each boiler in the project. Existing is from the
combustion test. Proposed O2 is the level the controls contractor guarantees in writing. Hold stack and
combustion air temperature at the tested values. Take both efficiencies from Table 1 and deduct 2.5 points from
each. For each boiler and range:
Fuel saved = remaining fuel × (1 − existing efficiency ÷ proposed efficiency)
Test points at about 25%, 50% and 85% fire represent the low, mid and high firing ranges.
7. Calculation file
Custom applications are reviewed from a spreadsheet with working formulas and one row for each trap, pipe item
and boiler firing range. State the baseline period, the plant efficiency used and any assumption that does not
come from this guide. In summary tables round therms to the nearest 10 and dollars to the nearest $10.
Questions: energyservices@kawprairiegas.com
```

## SRMC\_bare\_pipe\_takeoff\_2026-04.xlsx

[Open the file](inputs/SRMC_bare_pipe_takeoff_2026-04.xlsx) · Excel workbook, 9 KB

**Sheet: Takeoff**

| Shunga Ridge Medical Center - Bare Steam and Condensate Piping Takeoff |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Site visit KPG-26-0417   \|   Field measured 4/14/2026 - 4/15/2026 by M. Banks, Kaw Prairie Gas |   |   |   |   |   |   |   |   |   |   |   |   |
| All items bare at time of visit. Lines: HPS = 100 psig steam, MPS = 60 psig steam, LPS = low pressure steam, CR = pumped condensate return, about 185 F |   |   |   |   |   |   |   |   |   |   |   |   |
| Space: U = unconditioned (plant, tunnel, mech. room, penthouse), C = conditioned and heated. Op codes: Y = hot whenever the 100 psig main is up, H = hot only while the 15 psig heating main is charged |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Bldg | Location | Line | Psig | NPS, in | Component | Qty | Length, ft | Ambient, F | Space | Op code | Remarks |
| P-01 | CP | Blr 1 steam lead | HPS | 100 | 6 | Pipe |   | 14 | 95 | U | Y | Insulation removed for 2021 valve job, never put back |
| P-02 | CP | Blr 1 non-return + stop valve | HPS | 100 | 6 | Valve | 2 |   | 95 | U | Y |   |
| P-03 | CP | Blr 2 stop valve | HPS | 100 | 6 | Valve | 1 |   | 95 | U | Y |   |
| P-04 | CP | Main header | HPS | 100 | 8 | Pipe |   | 9 | 95 | U | Y | End section past last tee |
| P-05 | CP | Main header | HPS | 100 | 8 | Flange pair | 4 |   | 95 | U | Y |   |
| P-06 | CP | Header branch valves | HPS | 100 | 4 | Valve | 3 |   | 95 | U | Y |   |
| P-07 | CP | PRV-1 station | HPS | 100 | 3 | Pipe |   | 11 | 95 | U | Y |   |
| P-08 | CP | PRV-1 station strainer | HPS | 100 | 3 | Strainer | 1 |   | 95 | U | Y |   |
| P-09 | CP | PRV-1 station, low side | MPS | 60 | 4 | Pipe |   | 8 | 95 | U | Y |   |
| P-10 | CP | PRV-1 station, low side | MPS | 60 | 4 | Valve | 1 |   | 95 | U | Y |   |
| P-11 | CP | PRV-2 station, low side | LPS | 15 | 8 | Pipe |   | 12 | 95 | U | H |   |
| P-12 | CP | PRV-2 station, low side | LPS | 15 | 8 | Valve | 1 |   | 95 | U | H |   |
| P-13 | CP | Condensate receiver CR-1 | CR |   | n/a | Tank shell |   |   | 95 | U | Y | 48 in dia x 72 in lg horizontal, shell and both heads bare |
| P-14 | CP | Pumped return at receiver | CR |   | 3 | Pipe |   | 26 | 95 | U | Y |   |
| P-15 | UT | 100# main, sta. 2+40 to 2+78 | HPS | 100 | 6 | Pipe |   | 38 | 90 | U | Y | Jacket and insulation wet, torn off |
| P-16 | UT | 100# main expansion loop | HPS | 100 | 6 | Flange pair | 4 |   | 90 | U | Y |   |
| P-17 | UT | 100# main sectionalizing valves | HPS | 100 | 6 | Valve | 2 |   | 90 | U | Y |   |
| P-18 | UT | 100# drip legs, all stations | HPS | 100 | 3/4 | Pipe |   | 55 | 90 | U | Y | 10 legs, about 5.5 ft each |
| P-19 | UT | 15# heating main, sta. 4+10 | LPS | 15 | 8 | Pipe |   | 22 | 90 | U | H |   |
| P-20 | UT | 15# heating main | LPS | 15 | 8 | Valve | 2 |   | 90 | U | H |   |
| P-21 | UT | Pumped return, sta. 0+50 to 1+90 | CR |   | 3 | Pipe |   | 140 | 90 | U | Y | Never insulated |
| P-22 | MT | B1 mech, 60# main | MPS | 60 | 4 | Pipe |   | 17 | 85 | U | Y |   |
| P-23 | MT | B1 mech, 60# main | MPS | 60 | 4 | Valve | 2 |   | 85 | U | Y |   |
| P-24 | MT | B1 mech, HX-1/HX-2 supply | MPS | 60 | 2 | Pipe |   | 24 | 85 | U | Y |   |
| P-25 | MT | B1 mech, HX-1/HX-2 supply | MPS | 60 | 2 | Valve | 4 |   | 85 | U | Y |   |
| P-26 | MT | B1 mech, HX-3/HX-4 supply | LPS | 15 | 6 | Pipe |   | 10 | 85 | U | H |   |
| P-27 | MT | B1 mech, HX-3/HX-4 supply | LPS | 15 | 6 | Valve | 2 |   | 85 | U | H |   |
| P-28 | MT | B1 kitchen, kettle line | LPS | 15 | 1-1/2 | Pipe |   | 32 | 80 | C | Y | Exposed above ceiling tile, supply stays hot overnight |
| P-29 | MT | 2 SPD, sterilizer supply | MPS | 60 | 1-1/2 | Pipe |   | 28 | 80 | C | Y | Equipment alcove behind sterilizers, supply up year-round |
| P-30 | MT | 2 SPD, sterilizer supply | MPS | 60 | 1-1/2 | Valve | 3 |   | 80 | C | Y |   |
| P-31 | MT | 3-8 stair convector runouts | LPS | 5 | 3/4 | Pipe |   | 66 | 75 | C | H |   |
| P-32 | MT | Penthouse, AHU-1 to AHU-4 coil supply | LPS | 5 | 3 | Pipe |   | 36 | 70 | U | H | Penthouse is not a conditioned space |
| P-33 | MT | Penthouse, coil control valves | LPS | 5 | 3 | Valve | 4 |   | 70 | U | H |   |
| P-34 | EP | B mech, PRV-5 station | HPS | 100 | 2-1/2 | Pipe |   | 9 | 85 | U | Y |   |
| P-35 | EP | B mech, PRV-5 station | HPS | 100 | 2-1/2 | Valve | 2 |   | 85 | U | Y |   |
| P-36 | EP | B mech, PRV-5 station strainer | HPS | 100 | 2-1/2 | Strainer | 1 |   | 85 | U | Y |   |
| P-37 | EP | B mech, pumped return | CR |   | 2 | Pipe |   | 45 | 85 | U | Y |   |
| P-38 | WC | B mech, 15# main | LPS | 15 | 4 | Pipe |   | 19 | 85 | U | H |   |
| P-39 | WC | B mech, 15# main | LPS | 15 | 4 | Valve | 2 |   | 85 | U | H |   |

## SRMC\_boiler\_log\_May25-Apr26.xlsx

[Open the file](inputs/SRMC_boiler_log_May25-Apr26.xlsx) · Excel workbook, 9 KB

**Sheet: FY log**

| Shunga Ridge Medical Center - Central Plant Boiler Log, May 2025 - April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gas by boiler submeter (Mcf), split by firing range from the burner management totalizers. Low = under 35% fire, Mid = 35 to 70%, High = over 70%. Kept by A. Abebe. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Days | Blr 1 Low | Blr 1 Mid | Blr 1 High | Blr 2 Low | Blr 2 Mid | Blr 2 High | Blr 3 Low | Blr 3 Mid | Blr 3 High | Total gas, Mcf | Steam to header, klb | Hours 100# main up | Hours 15# htg main charged | Remarks |
| 2025-05-01 | 31 | 448 | 717 | 90 | 200 | 305 | 52 | 222 | 568 | 186 | 2788 | 2224 | 744 | 0 |   |
| 2025-06-01 | 30 | 78 | 119 | 24 | 0 | 0 | 0 | 459 | 1143 | 387 | 2210 | 1769 | 720 | 0 |   |
| 2025-07-01 | 31 | 0 | 0 | 0 | 0 | 0 | 0 | 468 | 1211 | 396 | 2075 | 1660 | 744 | 0 | Blr 1 and 2 laid up |
| 2025-08-01 | 31 | 0 | 0 | 0 | 58 | 96 | 15 | 424 | 1184 | 343 | 2120 | 1695 | 744 | 0 |   |
| 2025-09-01 | 30 | 254 | 379 | 54 | 208 | 321 | 44 | 236 | 613 | 181 | 2290 | 1830 | 648 | 0 | Annual shutdown 9/13-9/15, plant cold 72 h |
| 2025-10-01 | 31 | 519 | 1117 | 201 | 292 | 608 | 101 | 241 | 216 | 44 | 3339 | 2676 | 744 | 600 | 15# heating main charged 10/7, 00:00 |
| 2025-11-01 | 30 | 433 | 1636 | 576 | 278 | 975 | 434 | 107 | 99 | 22 | 4560 | 3669 | 720 | 720 |   |
| 2025-12-01 | 31 | 422 | 1804 | 709 | 426 | 1619 | 655 | 107 | 99 | 29 | 5870 | 4738 | 744 | 744 |   |
| 2026-01-01 | 31 | 490 | 1842 | 742 | 532 | 1908 | 699 | 155 | 136 | 36 | 6540 | 5265 | 744 | 744 | Blr 3 locked out 1/22-1/24, flame scanner replaced |
| 2026-02-01 | 28 | 453 | 1607 | 680 | 432 | 1435 | 654 | 106 | 92 | 21 | 5480 | 4383 | 672 | 672 |   |
| 2026-03-01 | 31 | 91 | 404 | 164 | 479 | 2137 | 895 | 108 | 91 | 20 | 4389 | 3521 | 744 | 744 | Blr 1 down 3/3-3/26, tube side cleaning and inspection |
| 2026-04-01 | 30 | 452 | 1085 | 242 | 349 | 736 | 145 | 204 | 171 | 35 | 3419 | 2765 | 720 | 624 | 15# heating main valved off 4/27, 00:00 |
| Total | 365 | 3640 | 10710 | 3482 | 3254 | 10140 | 3694 | 2837 | 5623 | 1700 | 45080 | 36195 | 8688 | 4848 |   |
| Boilers: Blr 1 and Blr 2 - 400 HP firetube, 1988, jackshaft (single-point) burners. Blr 3 - 200 HP firetube, 2019, parallel positioning with O2 trim. All natural gas, 100 psig. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Main Tower domestic hot water, kitchen and SPD run on steam all year. No steam-driven equipment or absorption cooling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## SRMC\_combustion\_test\_CT-26-0188.pdf

[Open the file](inputs/SRMC_combustion_test_CT-26-0188.pdf) · PDF, 32 KB

```
Kaw Prairie Gas Company  |  Report CT-26-0188
Page 1
Boiler Combustion Test Report
Shunga Ridge Medical Center, Central Plant, Topeka, KS
Report CT-26-0188  |  Test date April 16, 2026  |  Kaw Prairie Gas Company, Technical Services
Tested by
Witnessed by
Analyzer
Last calibration
Fuel
J. Silva
A. Abebe, SRMC
Electrochemical, s/n 04471
February 9, 2026
Natural gas
Each boiler was held at three firing rates on manual until the stack temperature was steady, at least 15 minutes
per point. Samples were taken in the breeching, two diameters downstream of the boiler outlet. Header pressure
was 99 to 101 psig during the test. Readings are as found. No burner adjustments were made.
Boiler 1
400 HP firetube, 1988. Burner control: Jackshaft, single-point positioning. Note: Slight hysteresis, linkage worn at
gas valve arm.
Range
Firing rate, %
O₂, % dry
CO, ppm
Stack, °F
Comb. air, °F
Analyzer eff., %
Low
26
9.2
12
372
82
80.3
Mid
51
7.1
8
412
83
80.2
High
84
5.2
15
455
83
80.4
Boiler 2
400 HP firetube, 1988. Burner control: Jackshaft, single-point positioning. Note: Air damper sticks near low fire.
Range
Firing rate, %
O₂, % dry
CO, ppm
Stack, °F
Comb. air, °F
Analyzer eff., %
Low
24
8.6
18
365
81
80.8
Mid
50
6.4
9
405
82
81.0
High
86
4.8
11
448
82
80.3
Boiler 3
200 HP firetube, 2019. Burner control: Parallel positioning with O₂ trim. Note: Trim holding setpoint.
Range
Firing rate, %
O₂, % dry
CO, ppm
Stack, °F
Comb. air, °F
Analyzer eff., %
Low
25
5.5
6
322
80
83.6
Mid
52
3.9
4
350
81
83.4
High
85
3.4
7
383
81
82.7
Stack thermometer and combustion air thermocouple were checked against each other at ambient before the test and agreed
within 1 °F.
J. Silva
Combustion Technician, Technical Services
```

## SRMC\_steam\_trap\_survey\_2026-04.xlsx

[Open the file](inputs/SRMC_steam_trap_survey_2026-04.xlsx) · Excel workbook, 15 KB

**Sheet: Trap log**

| Shunga Ridge Medical Center - Steam Trap Survey |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Site visit KPG-26-0417   \|   Survey dates 4/13/2026 - 4/15/2026   \|   Surveyed by: M. Banks, Kaw Prairie Gas   \|   Escort: A. Abebe, SRMC plant ops |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Instruments: ultrasonic leak detector (contact probe), contact thermocouple. Codes are on the Legend tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Bldg | Location | Service | Type | Make / model | Conn size, in | Orifice dia, in | P in, psig | Disch to | Op code | T in, F | T out, F | Ultra-sonic, dB | Condition | Remarks |
| ST-101 | CP | 100# header, east end | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 328 | 196 | 11 | OK |   |
| ST-102 | CP | 100# header, west end | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 332 | 222 | 67 | BT | Discharge line too hot to touch |
| ST-103 | CP | Blr 1 steam lead drip | Drip | TD | SS TD-52 | 1/2 | 5/32 | 100 | VR | Y | 326 | 194 | 14 | OK |   |
| ST-104 | CP | Blr 2 steam lead drip | Drip | TD | SS TD-52 | 1/2 | 5/32 | 100 | VR | Y | 325 | 207 | 41 | RC | Cycling faster than 1/sec |
| ST-105 | CP | Blr 3 steam lead drip | Drip | TD | SS TD-52 | 1/2 | 5/32 | 100 | VR | Y | 334 | 200 | 10 | OK | New w/ Blr 3, 2019 |
| ST-106 | CP | DA tank PRV, upstream drip | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 332 | 209 | 13 | OK |   |
| ST-107 | CP | PRV-1 100/60, upstream | Drip | IB | ARM 812 | 3/4 | 5/32 | 100 | FT | Y | 332 | 249 | 66 | BT | To flash tank FT-1 |
| ST-108 | CP | PRV-1 100/60, downstream | Drip | IB | ARM 811 | 3/4 | 3/16 | 60 | FT | Y | 294 | 241 | 8 | OK |   |
| ST-109 | CP | PRV-2 100/15, upstream | Drip | IB | ARM 812 | 3/4 | 5/32 | 100 | FT | Y | 325 | 244 | 14 | OK |   |
| ST-110 | CP | PRV-2 100/15, downstream | Drip | F&amp;T | SS FT-15 | 1 | 1/4 | 15 | VR | H | 243 | 188 | 19 | OK |   |
| ST-111 | CP | Fuel oil htr (abandoned) | Process | F&amp;T | HOF FT015H | 3/4 | n/r | 15 | DR | Y |   |   |   | NIS | Valved off, oil tank removed 2014 |
| ST-112 | CP | Feedwater htr bypass leg | Drip | TD | SS TD-52 | 1/2 | 5/32 | 100 | DR | Y | 329 | 215 | 37 | LK | Discharges to floor drain |
| ST-201 | UT | 100# main, sta. 1+10 | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 326 | 207 | 8 | OK |   |
| ST-202 | UT | 100# main, sta. 2+20 | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 333 | 189 | 10 | OK |   |
| ST-203 | UT | 100# main, sta. 3+30 | Drip | IB | ARM 812 | 3/4 | 5/32 | 100 | VR | Y | 332 | 216 | 66 | BT | Steam plume at receiver vent, isolated to confirm |
| ST-204 | UT | 100# main, sta. 4+40 | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 329 | 193 | 17 | OK |   |
| ST-205 | UT | 100# main, sta. 5+50 | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 130 | 122 | 3 | PL | Cold. Strainer packed w/ scale |
| ST-206 | UT | 100# main, sta. 6+60 | Drip | IB | ARM 812 | 3/4 | 5/32 | 100 | VR | Y | 334 | 195 | 14 | OK | Replaced 2/2022 |
| ST-207 | UT | 100# main, sta. 7+70 | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 332 | 209 | 35 | LK |   |
| ST-208 | UT | 100# main, sta. 8+80 | Drip | IB | ARM 811 | 3/4 | 1/8 | 100 | VR | Y | 328 | 186 | 18 | OK |   |
| ST-209 | UT | 100# main, sta. 9+90 | Drip | IB | ARM 812 | 3/4 | 5/32 | 100 | VR | Y | 327 | 198 | 11 | OK |   |
| ST-210 | UT | 100# main, sta. 11+00 | Drip | IB | ARM 811 | 3/4 | n/r | 100 | VR | Y | 334 | 209 | 37 | LK | Nameplate painted over |
| ST-211 | UT | 15# heating main, sta. 1+80 | Drip | F&amp;T | SS FT-15 | 3/4 | 1/4 | 15 | VR | H | 245 | 200 | 19 | OK |   |
| ST-212 | UT | 15# heating main, sta. 3+60 | Drip | F&amp;T | SS FT-15 | 1 | 5/16 | 15 | VR | H | 240 | 214 | 41 | LK |   |
| ST-213 | UT | 15# heating main, sta. 5+40 | Drip | F&amp;T | SS FT-15 | 3/4 | 1/4 | 15 | VR | H | 238 | 186 | 8 | OK |   |
| ST-214 | UT | 15# heating main, sta. 7+20 | Drip | F&amp;T | SS FT-15 | 1 | 5/16 | 15 | VR | H | 239 | 221 | 63 | BT | Passing steady, no cycling |
| ST-215 | UT | 15# heating main, sta. 9+00 | Drip | F&amp;T | SS FT-15 | 3/4 | 1/4 | 15 | VR | H | 244 | 188 | 19 | OK | Replaced 2/2022 |
| ST-216 | UT | 15# heating main, sta. 10+80 | Drip | F&amp;T | SS FT-15 | 1 | 5/16 | 15 | VR | H | 246 | 209 | 18 | OK |   |
| ST-301 | MT | B1 mech, 60# main EOL | Drip | IB | ARM 811 | 3/4 | 3/16 | 60 | VR | Y | 302 | 207 | 19 | OK |   |
| ST-302 | MT | B1 mech, 60# main riser base | Drip | IB | ARM 811 | 3/4 | 3/16 | 60 | VR | Y | 301 | 222 | 60 | BT |   |
| ST-303 | MT | B1 mech, DHW HX-1 | HX | F&amp;T | SS FT-75 | 1-1/4 | 1/4 | 60 | VR | Y | 294 | 202 | 14 | OK |   |
| ST-304 | MT | B1 mech, DHW HX-2 | HX | F&amp;T | SS FT-75 | 1-1/4 | 1/4 | 60 | VR | Y | 294 | 209 | 40 | LK | Float not seating |
| ST-305 | MT | B1 mech, HW htg HX-3 | HX | F&amp;T | SS FT-15 | 2 | 5/8 | 15 | VR | H | 243 | 199 | 13 | OK |   |
| ST-306 | MT | B1 mech, HW htg HX-4 | HX | F&amp;T | SS FT-15 | 2 | 5/8 | 15 | VR | H | 239 | 207 | 19 | OK | Rebuilt 10/2024 |
| ST-307 | MT | Pent. AHU-1 preheat, N trap | Coil | F&amp;T | SS FT-15 | 1-1/2 | 1/2 | 5 | VR | H | 217 | 200 | 9 | OK |   |
| ST-308 | MT | Pent. AHU-1 preheat, S trap | Coil | F&amp;T | SS FT-15 | 1-1/2 | 1/2 | 5 | VR | H | 219 | 211 | 40 | LK |   |
| ST-309 | MT | Pent. AHU-2 preheat, N trap | Coil | F&amp;T | SS FT-15 | 1-1/2 | 1/2 | 5 | VR | H | 219 | 198 | 19 | OK |   |
| ST-310 | MT | Pent. AHU-2 preheat, S trap | Coil | F&amp;T | SS FT-15 | 1-1/2 | 1/2 | 5 | VR | H | 131 | 119 | 2 | PL | Cold, coil water hammer reported by staff |
| ST-311 | MT | Pent. AHU-3 preheat | Coil | F&amp;T | SS FT-15 | 1-1/2 | 3/8 | 5 | VR | H | 216 | 209 | 9 | OK |   |
| ST-312 | MT | Pent. AHU-4 preheat | Coil | F&amp;T | SS FT-15 | 1-1/4 | 3/8 | 5 | VR | H | 220 | 215 | 63 | BT | P in is average at coil, valve modulating |
| ST-313 | MT | Pent. AHU-5 preheat | Coil | F&amp;T | SS FT-15 | 1-1/4 | 3/8 | 5 | VR | H | 220 | 186 | 11 | OK |   |
| ST-314 | MT | Pent. AHU-5 reheat riser | Coil | F&amp;T | SS FT-15 | 1-1/4 | 3/8 | 5 | VR | H | 221 | 201 | 18 | OK |   |
| ST-315 | MT | B1 kitchen, kettle 1 | Process | TH | HOF 17C | 1/2 | 3/16 | 15 | VR | K | 243 | 188 | 11 | OK |   |
| ST-316 | MT | B1 kitchen, kettle 2 | Process | TH | HOF 17C | 1/2 | n/r | 15 | VR | K | 238 | 218 | 73 | BT | Bellows failed |
| ST-317 | MT | B1 kitchen, kettle 3 | Process | TH | HOF 17C | 1/2 | 3/16 | 15 | VR | K | 241 | 189 | 11 | OK |   |
| ST-318 | MT | B1 kitchen, steamer | Process | TH | HOF 17C | 1/2 | 3/16 | 15 | VR | K | 240 | 207 | 19 | OK | Replaced 6/2025 |
| ST-319 | MT | B1 kitchen, dishwasher booster | Process | F&amp;T | SS FT-15 | 3/4 | 1/4 | 15 | VR | K | 245 | 215 | 39 | LK |   |
| ST-320 | MT | B1 kitchen, 15# drip | Drip | F&amp;T | SS FT-15 | 3/4 | 1/4 | 15 | VR | Y | 238 | 201 | 14 | OK |   |
| ST-321 | MT | 2 SPD, sterilizer 1 jacket | Process | TH | SS BPT-13 | 1/2 | 1/8 | 60 | VR | S | 298 | 194 | 13 | OK |   |
| ST-322 | MT | 2 SPD, sterilizer 1 chamber | Process | TH | SS BPT-13 | 1/2 | 1/8 | 60 | VR | S | 303 | 210 | 37 | LK |   |
| ST-323 | MT | 2 SPD, sterilizer 2 jacket | Process | TH | SS BPT-13 | 1/2 | 1/8 | 60 | VR | S | 301 | 224 | 74 | BT | Runs hot between loads |
| ST-324 | MT | 2 SPD, sterilizer 2 chamber | Process | TH | SS BPT-13 | 1/2 | 1/8 | 60 | VR | S | 301 | 199 | 19 | OK |   |
| ST-325 | MT | 2 SPD, sterilizer 3 jacket | Process | TH | SS BPT-13 | 1/2 | 1/8 | 60 | VR | S | 302 | 187 | 16 | OK |   |
| ST-326 | MT | 2 SPD, sterilizer 3 chamber | Process | TH | SS BPT-13 | 1/2 | 1/8 | 60 | VR | S | 294 | 208 | 13 | OK |   |
| ST-327 | MT | 2 SPD, cart washer | Process | F&amp;T | SS FT-75 | 3/4 | 3/16 | 60 | VR | S | 300 | 212 | 44 | RC |   |
| ST-328 | MT | 2 SPD, 60# supply drip | Drip | IB | ARM 811 | 3/4 | 3/16 | 60 | VR | Y | 299 | 195 | 10 | OK |   |

… (30 more rows in the original file)

**Sheet: Legend**

| CONDITION |   |   |
|---|---|---|
| OK | Functioning | Cycling or modulating normally |
| BT | Blow-through | Failed open, live steam passing continuously |
| LK | Leaking | Seat or disc worn, partial live steam loss between cycles |
| RC | Rapid cycling | Cycling on steam |
| PL | Plugged / cold | Failed closed or strainer blocked, no flow |
| NIS | Not in service | Valved off or building off steam, could not be tested |
| OP CODE | Hours / yr | Description |
| Y | see plant log | Steam on whenever the 100 psig main is up (60 psig and year-round 15 psig legs included) |
| H | see plant log | Steam on only while the 15 psig heating main is charged. Includes AHU, convector and humidifier legs |
| K | 5110 | Kitchen equipment, 14 h/day, 365 d/yr per A. Abebe |
| S | 6240 | Sterile processing (SPD), 20 h/day, 6 d/wk per A. Abebe |
| DISCH TO |   |   |
| VR | Vented receiver | Condensate receiver vented to atmosphere |
| FT | Flash tank | FT-1 in Central Plant, 15 psig, flash goes to the 15 psig main |
| DR | Drain | Floor or roof drain, not returned |
| TYPE |   |   |
| IB | Inverted bucket |   |
| F&amp;T | Float and thermostatic |   |
| TD | Thermodynamic disc |   |
| TH | Thermostatic | Balanced pressure / bellows |
| BLDG |   |   |
| CP | Central Plant |   |
| UT | Utility Tunnel |   |
| MT | Main Tower |   |
| EP | East Pavilion |   |
| WC | Women's Center |   |
| OL | Old Laundry | Vacant |
| OTHER |   |   |
| n/r | Not readable | Orifice or nameplate could not be read in place |
| P in |   | Line pressure at the trap. On modulating coils, average pressure at the coil while in service |

## Wakarusa\_Burner\_O2\_guarantee\_2026-05-06.docx

[Open the file](inputs/Wakarusa_Burner_O2_guarantee_2026-05-06.docx) · Word document, 37 KB

**Wakarusa Burner & Controls, Inc.**

Burner service, boiler controls, combustion tuning \| Topeka, Kansas

May 6, 2026

Diane Gonzalez  
Director of Facilities  
Shunga Ridge Medical Center  
Topeka, Kansas

**Re: Proposal 26-1142, burner controls for Boilers 1 and 2, guaranteed O₂ levels**

Dear Diane,

Thank you for walking the plant with us last week. As you asked, here are the flue gas oxygen levels we will guarantee for the new controls on Boilers 1 and 2. They go with our Proposal 26-1142, which replaces the jackshaft linkage on each burner with parallel positioning servos on the gas valve and air damper, and adds an O₂ probe and trim.

| Firing range   | Boiler 1, O₂ % dry | Boiler 2, O₂ % dry |
|----------------|--------------------|--------------------|
| Low, under 35% | 5.0                | 5.0                |
| Mid, 35 to 70% | 3.5                | 3.5                |
| High, over 70% | 3.0                | 3.0                |

These are guaranteed maximums with CO under 50 ppm, checked with our analyzer and yours at commissioning. If a burner does not hold them, we retune at our cost until it does.

We have not included any work on Boiler 3. Its controls are in good shape. Each burner will be down for about four days, and we will do them one at a time during warm weather so you are never without a spare.

The proposal price is good through July 31, 2026. Please call me with any questions.

Sincerely,

Charles Espinoza  
Project Manager, Wakarusa Burner & Controls, Inc.
