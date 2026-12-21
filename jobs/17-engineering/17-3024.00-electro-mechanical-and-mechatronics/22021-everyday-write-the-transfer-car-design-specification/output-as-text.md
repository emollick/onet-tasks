# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-26-011\_Rev0\_Calculations.xlsx

[Open the file](output/DS-26-011_Rev0_Calculations.xlsx) · Excel workbook, 47 KB

**Sheet: Read me**

| DS-26-011 Rev. 0: calculations for transfer car TC-3 |   |
|---|---|
| Basis: ES-102 Rev. 4. Internal file, not for issue to bidders. |   |
| Sheets |   |
| Inputs | Drawing, walkdown and ES-102 values. Blue = typed in. Results are formulas. |
| Calcs | One result per line, C-301 to C-915. The first digit is the specification section. |
| TC-2 parts check | Which TC-2 parts stay and which are replaced. |
| Scale weights | The July tickets, with the ones used marked. |
| Spec trace | Every numbered line in Sections 3 to 7 of DS-26-011, the value stated there, and the line it comes from. |
| Status |   |
| Checks not met | 0 |
| Rounding |   |
| Rule | Nothing is rounded between lines. Values go into the specification at three significant figures, rounded to nearest (ES-102 1.4). Weights that are exact sums, and sizes and settings taken from a drawing or standard table, are stated in full. |
| Judgments and assumptions |   |
| Scale tickets | 52 of 55 used. Left out: 20852 and 20897 (empty tare checks) and 20876 (void, rear axle off scale). 20877 is the reweigh of the same car and is used. |
| Deadweight | 16,550 lb is TC-2 as built plus the 650 lb of 2009 additions, per ES-102 2.2. The new frame may weigh more once the structural drawings are done. Line C-309 gives the effect on wheel load. Line C-420 gives the total weight at which the travel motor would change. |
| Chain pull | Taken at the driven sprocket. Line C-428 repeats the check with the 5% chain loss added to the pull. |
| Chain strength | The ASME B29.1 figure for No. 100 chain is general knowledge, not from the files supplied. |
| Brake coil | The 460 V coil current is not on the TC-2 load table, so it is not in the running load. Line C-617 shows the spare ampacity available for it. |
| Contactor loss | M2C/OL2 stays at the 14 W on TC2-202, per ES-102 7.3, although the contactor is for a larger motor. Line C-710 gives the correction if a supplier reports more. |
| Motor speed and reducer ratio | The plus or minus 2% in the specification is a judgment. The two together stay inside the 5% speed tolerance in ES-102 8. |
| Pump displacement | The plus or minus 5% in the specification is a judgment. It stays inside the 10% stroke time tolerance in ES-102 8. |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Every number used in the calculations, with its source. Change a value here and the results follow. |   |   |   |   |
| Line | Input | Value | Unit | Source |
| Service and loads |   |   |   |   |
| IN-01 | Transfer car weight, as built | 15900 | lb | TC2-101 design data |
| IN-02 | Heat shield and skid plate added 2009 | 650 | lb | TC-2 walkdown 07/28/2026, spare set on crane scale |
| IN-03 | Standard deviations added to mean | 3 | - | ES-102 2.1 |
| IN-04 | Round design weight up to next | 500 | lb | ES-102 2.1 |
| IN-05 | Uneven loading factor on wheel load | 1.25 | - | ES-102 2.3 |
| IN-06 | Design ambient, kiln hall and transfer pits | 115 | F | ES-102 3 |
| IN-07 | Transfers per hour | 10 | per h | TC2-101 design data |
| IN-08 | Operating hours per week (24 h/day x 7 days) | 168 | h/week | TC2-101 design data |
| IN-09 | Longest travel move | 96 | ft | TC2-101 design data |
| IN-10 | Pit rail length, 60 lb ASCE | 140 | ft | TC2-101 design data |
| IN-11 | Maximum track grade | 0.25 | % | TC2-101 design data |
| IN-12 | Stop alignment, deck rail to fixed rail, plus or minus | 0.125 | in | TC2-101 design data |
| Travel drive |   |   |   |   |
| IN-13 | Wheel tread diameter, new | 18 | in | TC2-101, TC2-102; confirmed on walkdown |
| IN-14 | TC-2 wheel tread diameter, worn | 17.875 | in | TC-2 walkdown |
| IN-15 | Motor speed at 60 Hz | 1750 | rpm | TC2-102 drive data |
| IN-16 | Reducer GR1 ratio | 40 | to 1 | TC2-102 item 2 |
| IN-17 | Driver sprocket teeth | 17 | teeth | TC-2 walkdown (TC2-102 shows 15) |
| IN-18 | Driven sprocket teeth | 38 | teeth | TC2-102 item 5; confirmed on walkdown |
| IN-19 | Chain pitch, No. 100 | 1.25 | in | TC2-102 items 4 to 6 |
| IN-20 | Acceleration and deceleration time | 4 | s | TC2-102, TC2-201 |
| IN-21 | Maximum frequency | 60 | Hz | TC2-201 VFD1 settings |
| IN-22 | Creep frequency | 6 | Hz | TC2-101, TC2-201 |
| IN-23 | TC-2 timed run, distance | 50 | ft | TC-2 walkdown, loaded car |
| IN-24 | TC-2 timed run, time | 33 | s | TC-2 walkdown, loaded car |
| IN-25 | Rolling resistance | 40 | lb/ton | ES-102 4.1 |
| IN-26 | Rotating parts factor | 1.1 | - | ES-102 4.2 |
| IN-27 | Gravity | 32.2 | ft/s2 | ES-102 4.2 |
| IN-28 | Reducer efficiency | 0.94 | - | ES-102 4.3, TC2-102 item 2 |
| IN-29 | Roller chain efficiency | 0.95 | - | ES-102 4.3 |
| IN-30 | Motor power factor on running power | 1.15 | - | ES-102 4.4 |
| IN-31 | Peak power limit, of nameplate | 150 | % | ES-102 4.4 |
| IN-32 | Reducer torque factor | 1.5 | - | ES-102 4.5 |
| IN-33 | Chain strength factor | 7 | - | ES-102 4.6 |
| IN-34 | Minimum tensile strength, No. 100 single strand chain | 19530 | lb | ASME B29.1 (not in the files supplied; check against the supplier's data sheet) |
| IN-35 | Brake torque factor | 1.5 | - | ES-102 4.7 |
| IN-36 | Wheel to rail traction coefficient | 0.15 | - | ES-102 4.8 |
| IN-37 | Share of weight on drive wheels | 0.5 | - | ES-102 4.8 |
| IN-38 | Traction factor on peak drive force | 1.5 | - | ES-102 4.8 |
| IN-39 | Encoder pulses per revolution | 1024 | PPR | TC-2 walkdown (TC2-102 shows 600) |
| IN-40 | Braking resistor, resistance | 60 | ohm | TC2-201 |
| IN-41 | Braking resistor, rating | 500 | W | TC2-201 |
| Pusher and hydraulics |   |   |   |   |
| IN-42 | Kiln cars moved together (1 on deck + 4 on storage track) | 5 | cars | TC2-103 note 1; walkdown says full string required |
| IN-43 | Starting resistance | 60 | lb/ton | ES-102 5.1 |
| IN-44 | Cylinder C1 bore | 3.25 | in | TC2-103 item 8 |
| IN-45 | Cylinder C1 rod | 2 | in | TC2-103 item 8 |
| IN-46 | Cylinder C1 stroke | 54 | in | TC2-103 item 8 |
| IN-47 | Cylinder C1 pressure rating | 3000 | psi | TC2-103 |
| IN-48 | Flange face to rod end, retracted | 8 | in | TC2-103 |
| IN-49 | Kiln car travel to clear deck | 148 | in | TC2-101 design data |
| IN-50 | Dog pick-up loss per stroke | 4 | in | TC2-103 note 2 |
| IN-51 | Push strokes per discharge | 3 | strokes | TC2-103 discharge sequence |
| IN-52 | Cylinder force efficiency | 0.9 | - | ES-102 5.2 |
| IN-53 | Line and valve loss | 100 | psi | ES-102 5.2 |
| IN-54 | Relief factor | 1.15 | - | ES-102 5.3 |

… (88 more rows in the original file)

**Sheet: Calcs**

| Calculations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One result per line. "Working" shows the formula by line number: IN = Inputs sheet, C = this sheet, \[ \] = table on the Inputs sheet. Values are unrounded unless ES-102 gives a rounding rule. |   |   |   |   |   |   |
| Line | Result | Value | Unit | Working | Basis | Check |
| 3. Service conditions and design loads |   |   |   |   |   |   |
| C-301 | Loaded-car weights used (2 empty tare checks and 1 void ticket left out) | 52 | tickets | SUM(\[Used?\]) | ES-102 2.1 | OK |
| C-302 | Mean weight | 46947.3 | lb | AVERAGE(\[Weight used\]) | ES-102 2.1 |   |
| C-303 | Sample standard deviation | 409.189 | lb | STDEV(\[Weight used\]) | ES-102 2.1 |   |
| C-304 | Mean + 3 standard deviations | 48174.9 | lb | C-302 + IN-03 x C-303 | ES-102 2.1 |   |
| C-305 | Design weight, loaded kiln car | 48500 | lb | CEILING(C-304,IN-04) | ES-102 2.1 |   |
| C-306 | Transfer car deadweight | 16550 | lb | IN-01 + IN-02 | ES-102 2.2 |   |
| C-307 | Total moving weight | 65050 | lb | C-305 + C-306 | ES-102 2.3 |   |
| C-308 | Maximum wheel load | 20328.1 | lb | C-307 / 4 x IN-05 | ES-102 2.3 |   |
| C-309 | Change in maximum wheel load per 1,000 lb change in deadweight | 312.5 | lb | 1000 / 4 x IN-05 | ES-102 2.3 |   |
| C-310 | Total moving weight in tons | 32.525 | ton | C-307 / 2000 | ES-102 4.1 |   |
| 4. Travel drive |   |   |   |   |   |   |
| C-401 | Reducer output speed | 43.75 | rpm | IN-15 / IN-16 | TC2-102 |   |
| C-402 | Axle speed | 19.5724 | rpm | C-401 x IN-17 / IN-18 | TC2-102, 17/38 sprockets |   |
| C-403 | Full travel speed at 60 Hz | 92.2326 | ft/min | C-402 x PI() x IN-13 / 12 | TC2-102 |   |
| C-404 | Creep speed at 6 Hz | 9.2233 | ft/min | C-403 x IN-22 / IN-21 | TC2-101 |   |
| C-405 | Cross-check: TC-2 timed speed | 90.9091 | ft/min | IN-23 / IN-24 x 60 | Walkdown |   |
| C-406 | Cross-check: TC-2 calculated speed on worn wheels | 91.5921 | ft/min | C-403 x IN-14 / IN-13 | Walkdown | OK |
| C-407 | Rolling resistance | 1301 | lb | IN-25 x C-310 | ES-102 4.1 |   |
| C-408 | Grade resistance | 162.625 | lb | C-307 x IN-11 / 100 | ES-102 4.1 |   |
| C-409 | Running drive force | 1463.62 | lb | C-407 + C-408 | ES-102 4.1 |   |
| C-410 | Acceleration | 0.3843 | ft/s2 | C-403 / 60 / IN-20 | ES-102 4.2 |   |
| C-411 | Acceleration force | 853.999 | lb | C-307 / IN-27 x C-410 x IN-26 | ES-102 4.2 |   |
| C-412 | Peak drive force | 2317.62 | lb | C-409 + C-411 | ES-102 4.2 |   |
| C-413 | Drive efficiency, motor shaft to wheel | 0.893 | - | IN-28 x IN-29 | ES-102 4.3 |   |
| C-414 | Running power at motor shaft | 4.5809 | hp | C-409 x C-403 / 33000 / C-413 | ES-102 4.4 |   |
| C-415 | Minimum motor nameplate power | 5.268 | hp | IN-30 x C-414 | ES-102 4.4 |   |
| C-416 | Motor M1 size | 7.5 | hp | INDEX(\[Motor hp\],COUNTIF(\[Motor hp\],"&lt;"&amp;C-415) + 1) | ES-102 4.4, table T1 | OK |
| C-417 | Peak power during acceleration | 7.2537 | hp | C-412 x C-403 / 33000 / C-413 | ES-102 4.4 |   |
| C-418 | Peak power, of nameplate | 96.7166 | % | C-417 / C-416 x 100 | ES-102 4.4 | OK |
| C-419 | Peak power allowed | 11.25 | hp | IN-31 / 100 x C-416 | ES-102 4.4 |   |
| C-420 | Total moving weight at which M1 would need the next size | 92610.8 | lb | C-307 x C-416 / C-415 | ES-102 4.4 | OK |
| C-421 | Motor full load torque | 22.5091 | lb-ft | 33000 / (2 x PI()) x C-416 / IN-15 | ES-102 4.7 |   |
| C-422 | Reducer output torque at motor nameplate power | 10156.1 | lb-in | C-421 x 12 x IN-16 x IN-28 | ES-102 4.5 |   |
| C-423 | Minimum reducer output torque rating | 15234.1 | lb-in | IN-32 x C-422 | ES-102 4.5 |   |
| C-424 | Driven sprocket pitch diameter | 15.137 | in | IN-19 / SIN(PI() / IN-18) | 38 teeth, 1.25 pitch |   |
| C-425 | Running axle torque | 13172.6 | lb-in | C-409 x IN-13 / 2 | TC2-102 |   |
| C-426 | Running chain pull | 1740.46 | lb | C-425 / (C-424 / 2) | ES-102 4.6 |   |
| C-427 | Minimum chain tensile strength | 12183.2 | lb | IN-33 x C-426 | ES-102 4.6 | OK |
| C-428 | No. 100 chain strength / running pull, with chain loss added to the pull | 10.6601 | - | IN-34 / (C-426 / IN-29) | ES-102 4.6 | OK |
| C-429 | Minimum brake static torque | 33.7636 | lb-ft | IN-35 x C-421 | ES-102 4.7 |   |
| C-430 | Available traction | 4878.75 | lb | IN-36 x IN-37 x C-307 | ES-102 4.8 |   |
| C-431 | Available traction / peak drive force | 2.1051 | - | C-430 / C-412 | ES-102 4.8 | OK |
| C-432 | Car travel per encoder count, 4X counting | 0.0138 | in | PI() x IN-13 / (4 x IN-39) | TC2-102 note 6 | OK |
| C-433 | Kinetic energy per stop from full speed | 3559.72 | J | 0.5 x C-307 / IN-27 x (C-403 / 60)^2 x IN-26 x 1.3558 | ES-102 4.2 rotating factor |   |
| C-434 | Average braking heat if every stop went to the resistor (2 stops per transfer) | 19.7762 | W | C-433 x 2 x IN-07 / 3600 | TC2-201 resistor | OK |
| 5. Pusher and hydraulics |   |   |   |   |   |   |
| C-501 | Weight of cars moved together | 242500 | lb | IN-42 x C-305 | ES-102 5.1 |   |
| C-502 | Push force | 7275 | lb | IN-43 x C-501 / 2000 | ES-102 5.1 |   |
| C-503 | Piston area | 8.2958 | sq in | PI() / 4 x IN-44^2 | TC2-103 |   |
| C-504 | Rod end area | 5.1542 | sq in | C-503 - PI() / 4 x IN-45^2 | TC2-103 |   |
| C-505 | Working pressure at pump | 1074.39 | psi | C-502 / (C-503 x IN-52) + IN-53 | ES-102 5.2 |   |
| C-506 | Relief setting | 1250 | psi | CEILING(IN-54 x C-505,IN-55) | ES-102 5.3 | OK |
| C-507 | Highest relief pressure with tolerance | 1275 | psi | C-506 + IN-56 | ES-102 8 | OK |
| C-508 | Push force available at lowest relief setting | 8399.47 | lb | (C-506 - IN-56 - IN-53) x C-503 x IN-52 | ES-102 5.2 | OK |
| C-509 | TC-2 push force available at its 1,050 psi relief (short of C-502, so it stalls) | 7092.88 | lb | (IN-57 - IN-53) x C-503 x IN-52 | TC2-103 |   |
| C-510 | Extended length, flange face to rod end | 62 | in | IN-48 + IN-46 | ES-102 5.6 |   |

… (78 more rows in the original file)

**Sheet: TC-2 parts check**

| TC-2 parts check |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each TC-2 part against the new load. "Replace" items are in Section 8 of the specification. |   |   |   |   |   |   |   |
| TC-2 part | Drawing | As drawn | Required | Unit | Test | Result | Calc. line |
| Motor M1 | TC2-102 item 3 | 5 | 5.268 | hp | As drawn &gt;= required | Replace | C-415 |
| Brake BR1 | TC2-102 item 3A | 25 | 33.7636 | lb-ft | As drawn &gt;= required | Replace | C-429 |
| Reducer GR1, output torque | TC2-102 item 2 | Not stated | 15234.1 | lb-in | No rating on drawing | Specify rating | C-423 |
| Driver sprocket | TC2-102 item 4 | 15 | 17 | teeth | As drawn = required | Replace | IN-17 |
| Driven sprocket | TC2-102 item 5 | 38 | 38 | teeth | As drawn = required | Keep | IN-18 |
| Roller chain No. 100, tensile strength | TC2-102 item 6 | 19530 | 12183.2 | lb | As drawn &gt;= required | Keep | C-427 |
| Encoder | TC2-102 item 9 | 600 | 1024 | PPR | As drawn = required | Replace | IN-39 |
| Cylinder C1, pressure rating | TC2-103 item 8 | 3000 | 1275 | psi | As drawn &gt;= required | Keep | C-507 |
| Cylinder C1, rod buckling factor | TC2-103 item 8 | 11.5091 | 3.5 | - | As drawn &gt;= required | Keep | C-514 |
| Cylinder C1, travel in 3 strokes | TC2-103 item 8 | 150 | 148 | in | As drawn &gt;= required | Keep | C-521 |
| Pump, transfer completed within cycle | TC2-103 item 2 | 226.614 | 360 | s | As drawn &lt;= required | Keep | C-524 |
| Motor M2 | TC2-103 item 3 | 5 | 5.8005 | hp | As drawn &gt;= required | Replace | C-517 |
| Relief valve RV1 setting | TC2-103 item 5 | 1050 | 1250 | psi | As drawn = required | Replace | C-506 |
| Suction line velocity | TC2-103 | 1.5763 | 4 | ft/s | As drawn &lt;= required | Keep | C-527 |
| Pressure line velocity | TC2-103 | 11.2711 | 15 | ft/s | As drawn &lt;= required | Keep | C-528 |
| Cap end line, return velocity | TC2-103 | 6.3906 | 10 | ft/s | As drawn &lt;= required | Keep | C-530 |
| Rod end line, return velocity | TC2-103 | 7.0027 | 10 | ft/s | As drawn &lt;= required | Keep | C-532 |
| Rod end line, pressure velocity | TC2-103 | 11.2711 | 15 | ft/s | As drawn &lt;= required | Keep | C-531 |
| Return line velocity | TC2-103 | 5.8727 | 10 | ft/s | As drawn &lt;= required | Keep | C-533 |
| Reservoir, working volume | TC2-103 | 40 | 20.2818 | gal | As drawn &gt;= required | Keep | C-534 |
| Reservoir, cooling (oil temperature) | TC2-103 | 135.222 | 140 | F | As drawn &lt;= required | Keep | C-543 |
| Festoon W1, #8 AWG ampacity | TC2-201 | 28 | 31.9167 | A | As drawn &gt;= required | Replace | C-607 |
| Festoon W1, length | TC2-201 | 150 | 165 | ft | As drawn &gt;= required | Replace | IN-91 |
| Disconnect DS1 | TC2-201 | 30 | 32.4683 | A | As drawn &gt;= required | Replace | C-612 |
| Drive VFD1 | TC2-201 | 5 | 7.5 | hp | As drawn &gt;= required | Replace | C-416 |
| Braking resistor, heat | TC2-201 | 500 | 19.7762 | W | As drawn &gt;= required | Keep | C-434 |
| Control transformer CPT1 (no load added to it) | TC2-201 | 1 | 1 | kVA | As drawn &gt;= required | Keep | IN-88 |
| Panel short circuit rating | TC2-201, TC2-202 | Not stated | 10 | kA | No rating on drawing | Specify rating | C-614 |
| Filter fan FAN1 and exhaust grille | TC2-202 | Filter fan | Closed-loop A/C | - | Not allowed by ES-102 | Replace | ES-102 7.1 |
| Enclosure body, 42 x 36 x 12, NEMA 12 | TC2-202 | 12 | 12 | NEMA type | As drawn = required | Keep | ES-102 7.1 |

**Sheet: Spec trace**

| Spec trace |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every numbered requirement in DS-26-011, Sections 3 to 7. "Stated value" is what the specification says; "Unrounded" is the line it comes from. |   |   |   |   |   |   |   |
| Spec no. | Requirement | Stated value | Unit | Limit / tol. | Unrounded | From line | Basis |
| 3. Service conditions and design loads |   |   |   |   |   |   |   |
| 3.1 | Design weight, loaded kiln car on deck | 48500 | lb | Design load | 48500 | C-305 | ES-102 2.1 |
| 3.2 | Transfer car deadweight, with heat shield and skid plate | 16550 | lb | Max.; report actual | 16550 | C-306 | ES-102 2.2 |
| 3.3 | Total moving weight | 65050 | lb | Design load | 65050 | C-307 | ES-102 2.3 |
| 3.4 | Maximum wheel load, any of 4 wheels, with 1.25 for uneven loading | 20300 | lb | Design load, max. | 20328.1 | C-308 | ES-102 2.3 |
| 3.5 | Design ambient air: heavy brick dust, radiant heat, indoors | 115 | F | Max., continuous | 115 | IN-06 | ES-102 3 |
| 3.6 | Duty: transfers per hour, each with one discharge sequence | 10 | per h | Min. | 10 | IN-07 | TC2-101 |
| 3.7 | Operating time, 24 h per day, 7 days per week | 168 | h/week | Min. | 168 | IN-08 | TC2-101 |
| 3.8 | Longest travel move | 96 | ft | Min. | 96 | IN-09 | TC2-101 |
| 3.9 | Pit rail length, 60 lb ASCE, existing | 140 | ft | Existing | 140 | IN-10 | TC2-101 |
| 3.10 | Pit rail grade | 0.25 | % | Max. | 0.25 | IN-11 | TC2-101 |
| 3.11 | Stop alignment, deck rail to fixed rail, lateral | 0.125 | in | ± the value | 0.125 | IN-12 | TC2-101 |
| 3.12 | Travel movement with dog carriage off home or deck car stop down (interlocked) | 0 | in | Max. | 0 | Direct | TC2-101 note 2 |
| 4. Travel drive |   |   |   |   |   |   |   |
| 4.1 | Full travel speed at 60 Hz, design weight on deck | 92.2 | ft/min | ± 5% | 92.2326 | C-403 | ES-102 8 |
| 4.2 | Creep speed at 6 Hz | 9.22 | ft/min | ± 10% | 9.2233 | C-404 | ES-102 8 |
| 4.3 | Acceleration time and deceleration time, rest to full speed (VFD1 setting) | 4 | s | Fixed setting | 4 | IN-20 | TC2-201 |
| 4.4 | Wheel tread diameter; pairs on an axle to match within 0.010 | 18 | in | ± 0.010 | 18 | IN-13 | TC2-102 |
| 4.5 | Running drive force at the wheels | 1460 | lb | Design load | 1463.62 | C-409 | ES-102 4.1 |
| 4.6 | Peak drive force at the wheels, accelerating | 2320 | lb | Design load | 2317.62 | C-412 | ES-102 4.2 |
| 4.7 | Running power at motor shaft | 4.58 | hp | Design load | 4.5809 | C-414 | ES-102 4.4 |
| 4.8 | Motor M1 nameplate power, inverter duty, NEMA 213TC frame | 7.5 | hp | Required size | 7.5 | C-416 | ES-102 4.4 |
| 4.9 | Motor M1 full load speed at 60 Hz | 1750 | rpm | ± 2% | 1750 | IN-15 | TC2-102 |
| 4.10 | Peak motor power during acceleration | 11.25 | hp | Max. | 11.25 | C-419 | ES-102 4.4 |
| 4.11 | Reducer GR1 ratio, inline helical, foot mounted | 40 | to 1 | ± 2% | 40 | IN-16 | TC2-102 |
| 4.12 | Reducer GR1 efficiency | 94 | % | Min. | 94 | IN-28 | ES-102 4.3 |
| 4.13 | Reducer GR1 output torque rating | 15200 | lb-in | Min. | 15234.1 | C-423 | ES-102 4.5 |
| 4.14 | Roller chain No. 100, single strand, ASME B29.1: pitch | 1.25 | in | Exact | 1.25 | IN-19 | TC2-102 |
| 4.15 | Roller chain tensile strength | 12200 | lb | Min. | 12183.2 | C-427 | ES-102 4.6 |
| 4.16 | Driver sprocket, bore to suit reducer shaft | 17 | teeth | Exact | 17 | IN-17 | Field-verified |
| 4.17 | Driven sprocket | 38 | teeth | Exact | 38 | IN-18 | TC2-102 |
| 4.18 | Brake BR1 static torque, spring set, on motor M1 | 33.8 | lb-ft | Min. | 33.7636 | C-429 | ES-102 4.7 |
| 4.19 | Available traction / peak drive force | 1.5 | ratio | Min. | 1.5 | IN-38 | ES-102 4.8 |
| 4.20 | Drive VFD1 rating, sensorless vector | 7.5 | hp | Required size | 7.5 | C-416 | ES-102 4.4 |
| 4.21 | Drive VFD1 overload for 60 s | 150 | % of rated current | Min. | 150 | IN-97 | TC2-201 |
| 4.22 | Dynamic braking resistor, on car frame: resistance | 60 | ohm | Nominal; not below drive maker’s minimum | 60 | IN-40 | TC2-201 |
| 4.23 | Dynamic braking resistor: power rating | 500 | W | Min. | 500 | IN-41 | TC2-201 |
| 4.24 | Encoder, incremental quadrature, on idler axle | 1024 | PPR | Exact | 1024 | IN-39 | Field-verified |
| 5. Pusher and hydraulics |   |   |   |   |   |   |   |
| 5.1 | Loaded kiln cars moved together: 1 on deck and 4 on storage track | 5 | cars | Min. | 5 | IN-42 | TC2-103 note 1 |
| 5.2 | Weight of cars moved together | 242500 | lb | Design load | 242500 | C-501 | ES-102 5.1 |
| 5.3 | Push force at dog carriage, full stroke | 7280 | lb | Min. | 7275 | C-502 | ES-102 5.1 |
| 5.4 | Kiln car travel to clear deck, in 3 push strokes | 148 | in | Min. | 148 | IN-49 | TC2-101, TC2-103 |
| 5.5 | Cylinder C1 bore | 3.25 | in | Exact | 3.25 | IN-44 | TC2-103 |
| 5.6 | Cylinder C1 rod diameter | 2 | in | Exact | 2 | IN-45 | TC2-103 |
| 5.7 | Cylinder C1 stroke | 54 | in | ± 0.125 | 54 | IN-46 | TC2-103 |
| 5.8 | Cylinder C1 pressure rating | 3000 | psi | Min. | 3000 | IN-47 | TC2-103 |
| 5.9 | Working pressure at pump while pushing | 1070 | psi | Design load | 1074.39 | C-505 | ES-102 5.2 |
| 5.10 | Relief valve RV1 setting | 1250 | psi | ± 25 psi | 1250 | C-506 | ES-102 5.3, 8 |
| 5.11 | Pressure rating of valves, tube and hose, pump to cylinder | 1280 | psi | Min. | 1275 | C-507 | ES-102 8 |
| 5.12 | Rod buckling factor of safety at relief setting | 3.5 | ratio | Min. | 3.5 | IN-63 | ES-102 5.6 |
| 5.13 | Pump displacement, fixed, gear type, at 1,750 rpm | 0.97 | cu in/rev | ± 5% | 0.97 | IN-58 | TC2-103 |
| 5.14 | Pump flow delivered | 6.76 | gpm | ± 10% | 6.7606 | C-516 | ES-102 5.4 |
| 5.15 | Pump shaft power at relief setting | 5.8 | hp | Design load | 5.8005 | C-517 | ES-102 5.4 |
| 5.16 | Motor M2 nameplate power, 1,750 rpm, NEMA 213T frame | 7.5 | hp | Required size | 7.5 | C-518 | ES-102 5.5 |
| 5.17 | Cylinder stroke time, extend | 17.2 | s | ± 10% | 17.2109 | C-519 | ES-102 8 |
| 5.18 | Cylinder stroke time, retract | 10.7 | s | ± 10% | 10.6932 | C-520 | ES-102 8 |

… (44 more rows in the original file)

**Sheet: Scale weights**

| Scale weights |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Track scale TS-1 export, 6-25 July 2026, all 55 tickets. Column H decides which tickets count. Column I feeds lines C-301 to C-303. |   |   |   |   |   |   |   |   |
| Ticket | Date / time | Kiln car | Product | Status | Gross, lb | Remarks | Used? (1 = yes) | Weight used, lb |
| 20814 | 2026-07-06 13:57 | KC-11 | Modular - Ocmulgee Red | LOADED | 47320 |   | 1 | 47320 |
| 20817 | 2026-07-07 00:59 | KC-71 | Engineer - Ocmulgee Red | LOADED | 47220 |   | 1 | 47220 |
| 20818 | 2026-07-07 12:10 | KC-66 | Engineer - Ocmulgee Red | LOADED | 47360 |   | 1 | 47360 |
| 20821 | 2026-07-07 22:15 | KC-60 | Modular - Ocmulgee Red | LOADED | 46820 |   | 1 | 46820 |
| 20824 | 2026-07-08 03:59 | KC-44 | Modular - Sandhill Blend | LOADED | 47020 |   | 1 | 47020 |
| 20826 | 2026-07-08 14:49 | KC-43 | Queen - Vineville Rose | LOADED | 47220 |   | 1 | 47220 |
| 20829 | 2026-07-08 20:03 | KC-33 | Modular - Sandhill Blend | LOADED | 47040 |   | 1 | 47040 |
| 20830 | 2026-07-09 07:53 | KC-47 | Modular - Sandhill Blend | LOADED | 46620 |   | 1 | 46620 |
| 20833 | 2026-07-09 17:29 | KC-03 | Modular - Ocmulgee Red | LOADED | 46880 |   | 1 | 46880 |
| 20835 | 2026-07-09 22:59 | KC-56 | Modular - Ocmulgee Red | LOADED | 46940 |   | 1 | 46940 |
| 20837 | 2026-07-10 07:16 | KC-06 | Queen - Vineville Rose | LOADED | 47100 |   | 1 | 47100 |
| 20840 | 2026-07-10 13:27 | KC-05 | Modular - Sandhill Blend | LOADED | 46140 |   | 1 | 46140 |
| 20842 | 2026-07-10 21:37 | KC-46 | Modular - Sandhill Blend | LOADED | 46380 |   | 1 | 46380 |
| 20845 | 2026-07-11 06:06 | KC-68 | Engineer - Ocmulgee Red | LOADED | 47120 |   | 1 | 47120 |
| 20846 | 2026-07-11 12:42 | KC-32 | Modular - Sandhill Blend | LOADED | 46560 |   | 1 | 46560 |
| 20849 | 2026-07-12 00:34 | KC-08 | Modular - Sandhill Blend | LOADED | 46460 |   | 1 | 46460 |
| 20852 | 2026-07-12 08:47 | KC-04 | - | EMPTY | 11180 | tare check | 0 |   |
| 20855 | 2026-07-12 18:19 | KC-02 | Modular - Sandhill Blend | LOADED | 46900 |   | 1 | 46900 |
| 20857 | 2026-07-13 06:00 | KC-31 | Engineer - Ocmulgee Red | LOADED | 47520 |   | 1 | 47520 |
| 20858 | 2026-07-13 12:59 | KC-30 | Engineer - Ocmulgee Red | LOADED | 47560 |   | 1 | 47560 |
| 20860 | 2026-07-13 20:28 | KC-01 | Queen - Vineville Rose | LOADED | 47520 |   | 1 | 47520 |
| 20863 | 2026-07-14 08:04 | KC-09 | Modular - Ocmulgee Red | LOADED | 46980 |   | 1 | 46980 |
| 20865 | 2026-07-14 14:16 | KC-40 | Engineer - Ocmulgee Red | LOADED | 47000 |   | 1 | 47000 |
| 20868 | 2026-07-14 20:39 | KC-67 | Modular - Sandhill Blend | LOADED | 46180 |   | 1 | 46180 |
| 20870 | 2026-07-15 06:03 | KC-49 | Modular - Sandhill Blend | LOADED | 46920 |   | 1 | 46920 |
| 20873 | 2026-07-15 16:31 | KC-27 | Engineer - Ocmulgee Red | LOADED | 47580 |   | 1 | 47580 |
| 20874 | 2026-07-16 02:54 | KC-10 | Modular - Ocmulgee Red | LOADED | 46340 |   | 1 | 46340 |
| 20876 | 2026-07-16 09:47 | KC-53 | Queen - Vineville Rose | LOADED | 31460 | VOID - rear axle off scale, reweighed next ticket | 0 |   |
| 20877 | 2026-07-16 09:53 | KC-53 | Queen - Vineville Rose | LOADED | 46940 |   | 1 | 46940 |
| 20878 | 2026-07-16 19:25 | KC-62 | Queen - Vineville Rose | LOADED | 46800 |   | 1 | 46800 |
| 20879 | 2026-07-17 01:25 | KC-12 | Queen - Vineville Rose | LOADED | 46980 |   | 1 | 46980 |
| 20880 | 2026-07-17 08:38 | KC-17 | Modular - Ocmulgee Red | LOADED | 46600 |   | 1 | 46600 |
| 20883 | 2026-07-17 17:39 | KC-20 | Queen - Vineville Rose | LOADED | 47120 |   | 1 | 47120 |
| 20885 | 2026-07-18 01:18 | KC-65 | Engineer - Ocmulgee Red | LOADED | 47240 |   | 1 | 47240 |
| 20887 | 2026-07-18 07:48 | KC-39 | Modular - Sandhill Blend | LOADED | 46460 |   | 1 | 46460 |
| 20889 | 2026-07-18 19:35 | KC-19 | Queen - Vineville Rose | LOADED | 46740 |   | 1 | 46740 |
| 20892 | 2026-07-19 05:10 | KC-24 | Modular - Sandhill Blend | LOADED | 46260 |   | 1 | 46260 |
| 20893 | 2026-07-19 11:26 | KC-63 | Queen - Vineville Rose | LOADED | 46960 |   | 1 | 46960 |
| 20895 | 2026-07-19 23:17 | KC-57 | Engineer - Ocmulgee Red | LOADED | 47680 |   | 1 | 47680 |
| 20896 | 2026-07-20 04:24 | KC-15 | Engineer - Ocmulgee Red | LOADED | 47540 |   | 1 | 47540 |
| 20897 | 2026-07-20 09:49 | KC-13 | - | EMPTY | 11100 | tare check | 0 |   |
| 20900 | 2026-07-20 20:00 | KC-35 | Modular - Ocmulgee Red | LOADED | 46740 |   | 1 | 46740 |
| 20903 | 2026-07-21 05:37 | KC-61 | Engineer - Ocmulgee Red | LOADED | 47160 |   | 1 | 47160 |
| 20904 | 2026-07-21 14:14 | KC-50 | Modular - Ocmulgee Red | LOADED | 46780 |   | 1 | 46780 |
| 20907 | 2026-07-21 22:12 | KC-25 | Engineer - Ocmulgee Red | LOADED | 47640 |   | 1 | 47640 |
| 20908 | 2026-07-22 08:21 | KC-18 | Modular - Ocmulgee Red | LOADED | 46360 |   | 1 | 46360 |
| 20911 | 2026-07-22 18:35 | KC-28 | Modular - Sandhill Blend | LOADED | 46760 |   | 1 | 46760 |
| 20912 | 2026-07-23 01:01 | KC-64 | Modular - Ocmulgee Red | LOADED | 47260 |   | 1 | 47260 |
| 20915 | 2026-07-23 10:50 | KC-37 | Engineer - Ocmulgee Red | LOADED | 47120 |   | 1 | 47120 |
| 20917 | 2026-07-23 20:29 | KC-26 | Modular - Sandhill Blend | LOADED | 46820 |   | 1 | 46820 |
| 20918 | 2026-07-24 02:10 | KC-36 | Queen - Vineville Rose | LOADED | 46780 |   | 1 | 46780 |
| 20919 | 2026-07-24 08:02 | KC-14 | Modular - Ocmulgee Red | LOADED | 46500 |   | 1 | 46500 |
| 20920 | 2026-07-24 16:36 | KC-38 | Modular - Ocmulgee Red | LOADED | 47020 |   | 1 | 47020 |
| 20923 | 2026-07-25 03:59 | KC-69 | Modular - Ocmulgee Red | LOADED | 46520 |   | 1 | 46520 |
| 20924 | 2026-07-25 11:16 | KC-54 | Engineer - Ocmulgee Red | LOADED | 47780 |   | 1 | 47780 |

## DS-26-011\_Rev0\_Transfer\_Car\_TC-3.docx

[Open the file](output/DS-26-011_Rev0_Transfer_Car_TC-3.docx) · Word document, 47 KB

| Spec. no.          | DS-26-011                                               | Rev. / date   | Rev. 0 / 08/07/2026 |
|--------------------|---------------------------------------------------------|---------------|---------------------|
| Equipment          | Kiln transfer car                                       | Equipment no. | TC-3                |
| Location           | Kiln hall transfer pit, Macon, Georgia                  | Prepared by   | K. Papadakis        |
| Reference drawings | TC2-101, TC2-102, TC2-103, TC2-201, TC2-202, all Rev. B | Approved by   |                     |

#### 1. Scope

Supply one kiln transfer car, TC-3. It is a copy of TC-2 with the changes in this specification. Anything not listed in Section 8 is as drawn on the TC-2 drawings. Where the drawings and this specification differ, this specification governs. Item tags (M1, GR1, C1, VFD1 and so on) are those on the drawings.

**Supplied by the supplier**

> • Frame, axles and wheels, fabricated and assembled to the Bibb Structural drawings. The structure is per those drawings and not per TC2-101 or TC2-102. Bibb Structural is under separate contract to Tobesofkee. The supplier does no structural design.
>
> • Heat shield under the deck and skid plate at the hydraulic power unit, the same as on TC-2. They weigh 650 lb together and are not shown on the TC-2 drawings.
>
> • Travel drive, brake, encoder, chain and guard. Wheel bearings as TC2-102 item 8, with bore to suit the Bibb Structural axle and selected for the wheel load in 3.4.
>
> • Kiln car pusher, hydraulic power unit, tubing and first fill of fluid.
>
> • Control panel with air conditioner, drive, PLC and operator terminal hardware, and all wiring on the car. PLC1, SW1 and HMI1 are the same models as on TC-2.
>
> • Festoon cable and trolleys, rail sweeps and paint.
>
> • Tests and data sheets in Section 9, except the loads listed below.

**Supplied by Tobesofkee Brick Company**

> • PLC program, including the operator screens. The supplier does no PLC programming. The supplier sets VFD1 to Sections 4.2 and 4.3 and drawing TC2-201.
>
> • 480 V supply to wall box JB-1, the wall box, the festoon support track and the pit rail.
>
> • Loaded kiln cars for the tests.

Delivery, setting the car on the rail and connection at JB-1 are not covered here. They are set by the purchase order.

#### 2. Reference documents

| **Document**             | **Title**                                                                                                                        | **Rev.**  |
|--------------------------|----------------------------------------------------------------------------------------------------------------------------------|-----------|
| TC2-101                  | Transfer Car TC-2, General Arrangement                                                                                           | B         |
| TC2-102                  | Transfer Car TC-2, Travel Drive Arrangement                                                                                      | B         |
| TC2-103                  | Transfer Car TC-2, Kiln Car Pusher and Hydraulics                                                                                | B         |
| TC2-201                  | Transfer Car TC-2, Power Schematic                                                                                               | B         |
| TC2-202                  | Transfer Car TC-2, Control Panel CP-2 Layout                                                                                     | B         |
| Bibb Structural drawings | Transfer car TC-3 frame, axles and wheels                                                                                        | As issued |
| ES-102                   | Design Basis: Kiln Car Handling Equipment. Tobesofkee internal standard. The values that apply are stated in this specification. | 4         |
| NFPA 70                  | National Electrical Code                                                                                                         | Current   |
| NFPA 79                  | Electrical Standard for Industrial Machinery                                                                                     | Current   |
| UL 508A                  | Industrial Control Panels                                                                                                        | Current   |
| ASME B29.1               | Precision Power Transmission Roller Chains, Attachments, and Sprockets                                                           | Current   |

#### 3. Service conditions and design loads

In Sections 3 to 7, "Design load" marks a value the supplier designs to. Basis numbers starting C- or IN- are lines in Tobesofkee’s calculation file for this specification. Calculated values are stated to three significant figures.

| **No.** | **Requirement**                                                                | **Value** | **Unit** | **Limit / tol.**    | **Basis**         |
|---------|--------------------------------------------------------------------------------|-----------|----------|---------------------|-------------------|
| 3.1     | Design weight, loaded kiln car on deck                                         | 48,500    | lb       | Design load         | ES-102 2.1; C-305 |
| 3.2     | Transfer car deadweight, with heat shield and skid plate                       | 16,550    | lb       | Max.; report actual | ES-102 2.2; C-306 |
| 3.3     | Total moving weight                                                            | 65,050    | lb       | Design load         | ES-102 2.3; C-307 |
| 3.4     | Maximum wheel load, any of 4 wheels, with 1.25 for uneven loading              | 20,300    | lb       | Design load, max.   | ES-102 2.3; C-308 |
| 3.5     | Design ambient air: heavy brick dust, radiant heat, indoors                    | 115       | F        | Max., continuous    | ES-102 3          |
| 3.6     | Duty: transfers per hour, each with one discharge sequence                     | 10        | per h    | Min.                | TC2-101           |
| 3.7     | Operating time, 24 h per day, 7 days per week                                  | 168       | h/week   | Min.                | TC2-101           |
| 3.8     | Longest travel move                                                            | 96        | ft       | Min.                | TC2-101           |
| 3.9     | Pit rail length, 60 lb ASCE, existing                                          | 140       | ft       | Existing            | TC2-101           |
| 3.10    | Pit rail grade                                                                 | 0.25      | %        | Max.                | TC2-101           |
| 3.11    | Stop alignment, deck rail to fixed rail, lateral                               | 0.125     | in       | ± the value         | TC2-101           |
| 3.12    | Travel movement with dog carriage off home or deck car stop down (interlocked) | 0         | in       | Max.                | TC2-101 note 2    |

#### 4. Travel drive

| **No.** | **Requirement**                                                            | **Value** | **Unit**           | **Limit / tol.**                         | **Basis**             |
|---------|----------------------------------------------------------------------------|-----------|--------------------|------------------------------------------|-----------------------|
| 4.1     | Full travel speed at 60 Hz, design weight on deck                          | 92.2      | ft/min             | ± 5%                                     | ES-102 8; C-403       |
| 4.2     | Creep speed at 6 Hz                                                        | 9.22      | ft/min             | ± 10%                                    | ES-102 8; C-404       |
| 4.3     | Acceleration time and deceleration time, rest to full speed (VFD1 setting) | 4.0       | s                  | Fixed setting                            | TC2-201               |
| 4.4     | Wheel tread diameter; pairs on an axle to match within 0.010               | 18.000    | in                 | ± 0.010                                  | TC2-102               |
| 4.5     | Running drive force at the wheels                                          | 1,460     | lb                 | Design load                              | ES-102 4.1; C-409     |
| 4.6     | Peak drive force at the wheels, accelerating                               | 2,320     | lb                 | Design load                              | ES-102 4.2; C-412     |
| 4.7     | Running power at motor shaft                                               | 4.58      | hp                 | Design load                              | ES-102 4.4; C-414     |
| 4.8     | Motor M1 nameplate power, inverter duty, NEMA 213TC frame                  | 7.5       | hp                 | Required size                            | ES-102 4.4; C-416     |
| 4.9     | Motor M1 full load speed at 60 Hz                                          | 1,750     | rpm                | ± 2%                                     | TC2-102               |
| 4.10    | Peak motor power during acceleration (calculated 7.25 hp)                  | 11.25     | hp                 | Max.                                     | ES-102 4.4; C-419     |
| 4.11    | Reducer GR1 ratio, inline helical, foot mounted                            | 40.0      | to 1               | ± 2%                                     | TC2-102               |
| 4.12    | Reducer GR1 efficiency                                                     | 94.0      | %                  | Min.                                     | ES-102 4.3            |
| 4.13    | Reducer GR1 output torque rating                                           | 15,200    | lb-in              | Min.                                     | ES-102 4.5; C-423     |
| 4.14    | Roller chain No. 100, single strand, ASME B29.1: pitch                     | 1.25      | in                 | Exact                                    | TC2-102               |
| 4.15    | Roller chain tensile strength                                              | 12,200    | lb                 | Min.                                     | ES-102 4.6; C-427     |
| 4.16    | Driver sprocket, bore to suit reducer shaft                                | 17        | teeth              | Exact                                    | Field-verified; IN-17 |
| 4.17    | Driven sprocket                                                            | 38        | teeth              | Exact                                    | TC2-102               |
| 4.18    | Brake BR1 static torque, spring set, on motor M1                           | 33.8      | lb-ft              | Min.                                     | ES-102 4.7; C-429     |
| 4.19    | Available traction / peak drive force (calculated 2.11)                    | 1.50      | ratio              | Min.                                     | ES-102 4.8            |
| 4.20    | Drive VFD1 rating, sensorless vector                                       | 7.5       | hp                 | Required size                            | ES-102 4.4; C-416     |
| 4.21    | Drive VFD1 overload for 60 s                                               | 150       | % of rated current | Min.                                     | TC2-201               |
| 4.22    | Dynamic braking resistor, on car frame: resistance                         | 60        | ohm                | Nominal; not below drive maker’s minimum | TC2-201               |
| 4.23    | Dynamic braking resistor: power rating                                     | 500       | W                  | Min.                                     | TC2-201               |
| 4.24    | Encoder, incremental quadrature, on idler axle                             | 1024      | PPR                | Exact                                    | Field-verified; IN-39 |

#### 5. Pusher and hydraulics

| **No.** | **Requirement**                                                            | **Value** | **Unit**  | **Limit / tol.** | **Basis**            |
|---------|----------------------------------------------------------------------------|-----------|-----------|------------------|----------------------|
| 5.1     | Loaded kiln cars moved together: 1 on deck and 4 on storage track          | 5         | cars      | Min.             | TC2-103 note 1       |
| 5.2     | Weight of cars moved together                                              | 242,500   | lb        | Design load      | ES-102 5.1; C-501    |
| 5.3     | Push force at dog carriage, full stroke                                    | 7,280     | lb        | Min.             | ES-102 5.1; C-502    |
| 5.4     | Kiln car travel to clear deck, in 3 push strokes (available 150 in)        | 148       | in        | Min.             | TC2-101, TC2-103     |
| 5.5     | Cylinder C1 bore                                                           | 3.25      | in        | Exact            | TC2-103              |
| 5.6     | Cylinder C1 rod diameter                                                   | 2.00      | in        | Exact            | TC2-103              |
| 5.7     | Cylinder C1 stroke                                                         | 54.00     | in        | ± 0.125          | TC2-103              |
| 5.8     | Cylinder C1 pressure rating                                                | 3,000     | psi       | Min.             | TC2-103              |
| 5.9     | Working pressure at pump while pushing                                     | 1,070     | psi       | Design load      | ES-102 5.2; C-505    |
| 5.10    | Relief valve RV1 setting                                                   | 1,250     | psi       | ± 25 psi         | ES-102 5.3, 8; C-506 |
| 5.11    | Pressure rating of valves, tube and hose, pump to cylinder                 | 1,280     | psi       | Min.             | ES-102 8; C-507      |
| 5.12    | Rod buckling factor of safety at relief setting (calculated 11.5)          | 3.5       | ratio     | Min.             | ES-102 5.6           |
| 5.13    | Pump displacement, fixed, gear type, at 1,750 rpm                          | 0.97      | cu in/rev | ± 5%             | TC2-103              |
| 5.14    | Pump flow delivered                                                        | 6.76      | gpm       | ± 10%            | ES-102 5.4; C-516    |
| 5.15    | Pump shaft power at relief setting                                         | 5.80      | hp        | Design load      | ES-102 5.4; C-517    |
| 5.16    | Motor M2 nameplate power, 1,750 rpm, NEMA 213T frame                       | 7.5       | hp        | Required size    | ES-102 5.5; C-518    |
| 5.17    | Cylinder stroke time, extend                                               | 17.2      | s         | ± 10%            | ES-102 8; C-519      |
| 5.18    | Cylinder stroke time, retract                                              | 10.7      | s         | ± 10%            | ES-102 8; C-520      |
| 5.19    | Flow rating of valve SV1 and return filter (cap end flow while retracting) | 10.9      | gpm       | Min.             | ES-102 5.7; C-525    |
| 5.20    | Oil velocity, suction line (calculated 1.58)                               | 4         | ft/s      | Max.             | ES-102 5.7           |
| 5.21    | Oil velocity, pressure lines (calculated 11.3)                             | 15        | ft/s      | Max.             | ES-102 5.7           |
| 5.22    | Oil velocity, return lines (calculated 7.00 in rod end line, the highest)  | 10        | ft/s      | Max.             | ES-102 5.7           |
| 5.23    | Reservoir working volume, 36 x 20 x 16 in, on 6 in legs                    | 40        | gal       | Min.             | TC2-103              |
| 5.24    | Reservoir cooling area, four sides and bottom, kept clear                  | 17.4      | sq ft     | Min.             | ES-102 5.9; C-541    |
| 5.25    | Oil temperature at full duty and 115 F (calculated 135 F, no oil cooler)   | 140       | F         | Max.             | ES-102 5.9           |
| 5.26    | Return filter, with bypass                                                 | 10        | micron    | Max.             | TC2-103              |
| 5.27    | Hydraulic fluid, mineral                                                   | 46        | ISO VG    | Exact            | TC2-103              |

#### 6. Electrical supply

| **No.** | **Requirement**                                                                            | **Value** | **Unit**              | **Limit / tol.** | **Basis**             |
|---------|--------------------------------------------------------------------------------------------|-----------|-----------------------|------------------|-----------------------|
| 6.1     | Supply at wall box JB-1, 3 phase, 60 Hz                                                    | 480       | V                     | Nominal          | ES-102 6.1            |
| 6.2     | Available fault current at JB-1                                                            | 8.6       | kA                    | Design value     | TC2-201               |
| 6.3     | Short circuit rating, complete panel, UL 508A                                              | 10.0      | kA                    | Min.             | ES-102 6.1; C-614     |
| 6.4     | Motor M1 full load current                                                                 | 11.0      | A                     | Max.             | ES-102 6.2, 8; C-601  |
| 6.5     | Drive VFD1 input current                                                                   | 12.7      | A                     | Max.             | ES-102 6.3; C-602     |
| 6.6     | Motor M2 full load current, across the line                                                | 11.0      | A                     | Max.             | ES-102 6.2, 8; C-603  |
| 6.7     | Control transformer CPT1, 480-120 V                                                        | 1.0       | kVA                   | Required size    | TC2-201               |
| 6.8     | Panel air conditioner current at 480 V                                                     | 2.5       | A                     | Max.             | ES-102 6.4            |
| 6.9     | Total running load at 480 V                                                                | 28.2      | A                     | Max.             | ES-102 6.4; C-605     |
| 6.10    | Supply conductor ampacity at 115 F                                                         | 31.9      | A                     | Min.             | ES-102 6.5; C-607     |
| 6.11    | Festoon cable W1, 4/C copper, type SOOW (ampacity 37 A at 115 F)                           | \#6       | AWG                   | Min. size        | ES-102 6.6; C-608     |
| 6.12    | Festoon cable W1 length, with drop and loops                                               | 165       | ft                    | Min.             | Field-verified; IN-91 |
| 6.13    | Voltage drop in W1 at running load (calculated 0.825%)                                     | 3.0       | %                     | Max.             | ES-102 6.7            |
| 6.14    | Main disconnect DS1, fused, 3 pole                                                         | 60        | A                     | Required size    | ES-102 6.8; C-613     |
| 6.15    | Conductors to M1 and to M2, ampacity at 115 F                                              | 13.8      | A                     | Min.             | NFPA 70, 430; C-615   |
| 6.16    | Conductors feeding VFD1, ampacity at 115 F                                                 | 15.8      | A                     | Min.             | NFPA 70, 430; C-616   |
| 6.17    | Fuses, overloads and branch conductors: supplier sizes for the motors above                | 430       | NFPA 70 article       | Comply           | ES-102 6.8            |
| 6.18    | Motors M1 and M2: TEFC, Class F insulation, Class B rise, continuous duty without derating | 115       | F ambient             | Min.             | ES-102 6.9            |
| 6.19    | Motors M1 and M2 service factor                                                            | 1.15      | \-                    | Min.             | ES-102 6.9            |
| 6.20    | Emergency stop: drops M2C and BRK, disables VFD1                                           | 0         | NFPA 79 stop category | Exact            | TC2-201 note 3        |

#### 7. Control panel

| **No.** | **Requirement**                                                          | **Value**    | **Unit**  | **Limit / tol.**   | **Basis**         |
|---------|--------------------------------------------------------------------------|--------------|-----------|--------------------|-------------------|
| 7.1     | Enclosure, sealed, closed-loop air conditioned                           | 12           | NEMA type | Exact              | ES-102 7.1        |
| 7.2     | Filter fans and vent grilles                                             | 0            | pieces    | Max.               | ES-102 7.1        |
| 7.3     | Enclosure size, H x W x D                                                | 42 x 36 x 12 | in        | As drawn; see 7.10 | TC2-202           |
| 7.4     | Exposed enclosure area, five faces                                       | 23.5         | sq ft     | Max.; see 7.10     | ES-102 7.4; C-705 |
| 7.5     | Drive VFD1 heat loss at full load                                        | 196          | W         | Max.; see 7.11     | ES-102 7.3; C-701 |
| 7.6     | Total component heat loss, with VFD1                                     | 345          | W         | Max.; see 7.11     | ES-102 7.3; C-703 |
| 7.7     | Heat gain through enclosure at 115 F outside, 104 F inside               | 259          | Btu/h     | Design load        | ES-102 7.4; C-706 |
| 7.8     | Air temperature inside panel at 115 F ambient                            | 104          | F         | Max.               | ES-102 7.2        |
| 7.9     | Air conditioner capacity at 115 F ambient, 104 F inside, 480 V           | 1,800        | Btu/h     | Min.               | ES-102 7.5; C-708 |
| 7.10    | Capacity to add for each sq ft of exposed area above 7.4                 | 13.8         | Btu/h     | Min.               | ES-102 7.5; C-709 |
| 7.11    | Capacity to add for each watt of component loss above 7.6                | 4.27         | Btu/h     | Min.               | ES-102 7.5; C-710 |
| 7.12    | Clear space above and below VFD1                                         | 4            | in        | Min.               | TC2-202 note 7    |
| 7.13    | PLC1 rack, same model as on TC-2 so that Tobesofkee’s program runs on it | 8            | slots     | Min.               | TC2-202           |

#### 8. Departures from reference drawings

| **Drawing**      | **Item**                                                  | **As drawn**                                             | **This specification**                                                   | **Reason**                                                          |
|------------------|-----------------------------------------------------------|----------------------------------------------------------|--------------------------------------------------------------------------|---------------------------------------------------------------------|
| TC2-101          | Rated loaded kiln car                                     | 40,000 lb                                                | 48,500 lb                                                                | Current production loads                                            |
| TC2-101          | Transfer car deadweight                                   | 15,900 lb                                                | 16,550 lb                                                                | Heat shield and skid plate, 650 lb, added to TC-2 after the drawing |
| TC2-101          | Heat shield and skid plate                                | Not shown                                                | Supply, same as TC-2                                                     | Fitted to TC-2, not on drawing                                      |
| TC2-101, TC2-102 | Frame, axles and wheels                                   | As drawn                                                 | Per Bibb Structural drawings; wheel tread stays 18.000 in                | Heavier loads                                                       |
| TC2-102          | Bores of driven sprocket and pillow blocks, items 5 and 8 | 3 7/16 in                                                | To suit Bibb Structural axle; bearings selected for 20,300 lb wheel load | Axle per Bibb Structural drawings                                   |
| TC2-101, TC2-102 | Full travel speed                                         | 81.4 ft/min                                              | 92.2 ft/min                                                              | 17-tooth driver sprocket                                            |
| TC2-102          | Driver sprocket, item 4                                   | 15 teeth, 2 3/8 bore                                     | 17 teeth, bore to suit GR1 shaft                                         | Matches TC-2 as running                                             |
| TC2-102          | Chain ratio / axle speed                                  | 2.533 / 17.27 rpm                                        | 2.235 / 19.57 rpm                                                        | 17-tooth driver sprocket                                            |
| TC2-102, TC2-201 | Motor M1, item 3                                          | 5 hp, 184TC, 7.6 A                                       | 7.5 hp, 213TC, 11.0 A                                                    | 5.27 hp minimum at the new load                                     |
| TC2-102          | Brake, item 3A                                            | 25 lb-ft                                                 | 33.8 lb-ft minimum                                                       | 150% of 7.5 hp motor torque                                         |
| TC2-102          | Reducer GR1 torque rating, item 2                         | Not stated                                               | 15,200 lb-in minimum                                                     | Larger motor; rating needed                                         |
| TC2-102          | Encoder, item 9                                           | 600 PPR                                                  | 1024 PPR                                                                 | Matches TC-2 as running and the PLC program                         |
| TC2-103, TC2-201 | Motor M2, item 3                                          | 5 hp, 184T, 7.6 A                                        | 7.5 hp, 213T, 11.0 A                                                     | 5.80 hp needed at the new relief setting                            |
| TC2-103          | Relief valve RV1 setting, item 5                          | 1,050 psi                                                | 1,250 psi                                                                | Heavier string of five cars                                         |
| TC2-201          | Drive VFD1                                                | 5 hp, 8.8 A input                                        | 7.5 hp, 12.7 A input                                                     | Larger motor M1                                                     |
| TC2-201          | Festoon cable W1                                          | 4/C \#8 AWG                                              | 4/C \#6 AWG                                                              | 31.9 A minimum ampacity; \#8 carries 28 A at 115 F                  |
| TC2-101, TC2-201 | Festoon cable W1 length                                   | 150 ft                                                   | 165 ft                                                                   | Field-verified length with drop and loops                           |
| TC2-201, TC2-202 | Disconnect DS1                                            | 30 A                                                     | 60 A                                                                     | 32.5 A minimum at the new running load                              |
| TC2-201          | Fuses FU1-9, overload OL2, contactor M2C                  | FU1-3 25 A, FU4-6 20 A, FU7-9 15 A; M2C and OL2 for 5 hp | Supplier sizes to NFPA 70 Article 430                                    | Larger motors                                                       |
| TC2-201          | Cables W2 and W3                                          | \#12 AWG                                                 | 13.8 A minimum at 115 F; supplier sizes                                  | Larger motors                                                       |
| TC2-201, TC2-202 | Panel short circuit rating                                | Not stated                                               | 10.0 kA minimum                                                          | 8.6 kA available at JB-1; 10 kA is the plant minimum                |
| TC2-201, TC2-202 | Filter fan FAN1, filter and exhaust grille                | 30 W fan, 100 CFM                                        | Deleted. No fan or grille openings                                       | Brick dust; fan cannot cool below 115 F ambient                     |
| TC2-201, TC2-202 | Panel air conditioner                                     | None                                                     | Closed loop, 1,800 Btu/h minimum, 480 V, 2.5 A maximum                   | Holds 104 F inside at 115 F ambient                                 |
| TC2-202          | VFD1 heat loss                                            | 131 W                                                    | 196 W                                                                    | Larger drive                                                        |

#### 9. Acceptance tests

Design weight is 48,500 lb. Tests 9.1 to 9.12 run at the Macon plant with Tobesofkee’s PLC program loaded. Tests 9.13 to 9.15 are done at the supplier’s shop.

| **No.** | **Test**                                   | **Method**                                                                                                      | **Accept if**                                                                                    |
|---------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| 9.1     | Full travel speed (4.1)                    | Design weight on deck, timed over 50 ft after reaching speed, each direction                                    | 87.6 to 96.8 ft/min (31.0 to 34.2 s)                                                             |
| 9.2     | Creep speed (4.2)                          | Design weight on deck, timed over 5 ft, each direction                                                          | 8.30 to 10.1 ft/min (29.6 to 36.1 s)                                                             |
| 9.3     | Stop position (3.11)                       | 10 stops each direction, design weight on deck                                                                  | Every stop within ± 0.125 in                                                                     |
| 9.4     | Relief setting (5.10)                      | C1 deadheaded at full extension, oil above 100 F                                                                | 1,225 to 1,275 psi                                                                               |
| 9.5     | Stroke time (5.17, 5.18)                   | Average of 3 strokes, each direction                                                                            | Extend 15.5 to 18.9 s; retract 9.62 to 11.8 s                                                    |
| 9.6     | Push force (5.3)                           | Load cell against a fixed stop. Or pump gauge: force = (psi - 100) x 7.47 lb                                    | 7,280 lb or more                                                                                 |
| 9.7     | String push (5.1)                          | 10 discharges against four loaded cars standing on the storage track                                            | 10 of 10 complete without RV1 opening                                                            |
| 9.8     | Oil temperature (5.25)                     | 4 h at 10 transfers per hour, corrected to 115 F ambient                                                        | 140 F or less                                                                                    |
| 9.9     | Panel air temperature (7.8)                | Same 4 h run, corrected to 115 F ambient                                                                        | 104 F or less                                                                                    |
| 9.10    | Motor current, M1 and M2 (6.4, 6.6)        | Each phase. M1 at VFD1 output, full speed, design weight on deck; M2 pushing at design load                     | 11.0 A or less on every phase                                                                    |
| 9.11    | Brake (4.18)                               | Torque wrench on motor shaft                                                                                    | 33.8 lb-ft or more before slip                                                                   |
| 9.12    | Interlocks and emergency stop (3.12, 6.20) | 3 tries each: travel command with dog carriage off home; travel command with deck car stop down; emergency stop | No car movement on either command. Emergency stop drops M2C and BRK and disables VFD1 every time |
| 9.13    | Car weight (3.2)                           | Weigh the complete car empty, before shipment                                                                   | 16,550 lb or less. If over, report to Tobesofkee before shipment                                 |
| 9.14    | Data sheets (4.13, 4.15, 4.21, 6.18, 7.9)  | Maker’s data sheets for GR1, chain, VFD1, M1, M2 and the air conditioner at 115 F ambient, 104 F inside         | Each rating meets the value in this specification                                                |
| 9.15    | Panel (6.3, 7.1, 7.2)                      | Inspection of nameplate and enclosure                                                                           | UL 508A label, 10.0 kA or more, NEMA 12, no fan or grille openings                               |

#### 10. Revision record

| **Rev.** | **Date**   | **Description** | **By**       |
|----------|------------|-----------------|--------------|
| 0        | 08/07/2026 | Issued for bid  | K. Papadakis |
