# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2614\_council\_page.pdf

[Open the file](output/2614_council_page.pdf) · PDF, 36 KB

```
Energy comparison: new Village Service Garage, Dutton Road
Submitted for the August 24, 2026 Council meeting under Section 3 of Resolution No. 2026-14
Kingsbury Run Design-Build Co.  Based on the design drawings dated August 7, 2026.
29.3%
less energy
The Village's energy requirement is met.
The proposed building is designed to use 29.3% less energy a year than the same
building built to the code minimum. The Resolution requires at least 25% less.
Total energy in a year, million Btu
Code-minimum building
599.9
Proposed building
424.3
Must be at or below this line (25% less)
What the energy is used for in a year, million Btu
Code-minimum
building
Proposed
building
Electricity
Heating the crew wing (electric heat pump)
37.7
19.9
Cooling the crew wing
10.0
8.0
Ventilation fans
16.0
28.2
Lighting
73.6
47.6
Shop equipment and plug-in items
92.9
92.9
Electricity total
230.2
196.6
Natural gas
Heating the garage bays
321.9
183.3
Hot water
20.8
17.4
Hot-water pressure washer burner
27.0
27.0
Natural gas total
369.7
227.7
Total energy in a year
599.9
424.3
Energy for each square foot of floor, thousand Btu (14,400 square feet)
41.7
29.5
Estimated energy cost for a year
$12,520
$9,920
Reduction in energy use
29.3%
Is the 25% requirement met?
Yes
The two buildings
Both have the same size, shape, doors, windows, hours and
shop equipment. The code-minimum building just meets
ASHRAE Standard 90.1-2019, the energy standard named in
the Resolution. The proposed building has better insulation,
tighter construction, more efficient heating and hot water,
and LED lighting. It also warms incoming fresh air with heat
from the air going out.
Fans and small items
The equipment that saves that heat needs extra fan power,
but it saves more energy than its fans use. Outdoor lighting,
exit signs and a few small fans and controls are left out of
both columns.
What it will cost to run
About $2,600 a year less than the code-minimum building.
This uses the average rates the Village paid on the existing
garage's last twelve bills, August 2025 to July 2026, with all
charges included: 13.8 cents for a kilowatt-hour of
electricity and $9.10 for a thousand cubic feet of gas.
Reading the numbers
A Btu is a small unit of energy. One million Btu is the energy
in about 293 kilowatt-hours of electricity. Shop equipment
is counted, and no energy made on the property is counted.
These are estimates for a typical weather year. Actual bills
will vary with weather, use and rates.
```

## 2614\_energy\_comparison\_workbook.xlsx

[Open the file](output/2614_energy_comparison_workbook.xlsx) · Excel workbook, 61 KB

**Sheet: Read me**

| 2614 Tinkers Grove Service Garage: energy comparison |   |
|---|---|
| Proposed building against ASHRAE 90.1-2019 minimum. Procedure EP-07 Rev. 3. Design of record: DD progress set, August 7, 2026. |   |
| Result |   |
| Requirement met? | Yes. The proposed building uses 29.3% less energy a year than the 90.1-2019 baseline. Resolution 2026-14 requires 25%. |
| Totals | Baseline 599.9 MMBtu, proposed 424.3 MMBtu a year. |
| Workbook checks | ALL OK (tab Checks) |
| Tabs |   |
| Takeoff | Areas, openings, slab edge, leakage area and rooms, each with its sheet |
| Inputs, Inputs Lighting, Inputs Equipment, Inputs Bills | Every typed value, with its sheet or file on the same row |
| Calc U-factors, Calc Loads, Calc Energy | The calculation. Calc Energy holds the baseline, the proposed building and the five "without" runs side by side |
| Results | Comparison by end use, the section 13 feature table and the room left at 25% |
| Council page | The figures printed on the Council page |
| Checks | Takeoff, totals and printed-figure checks |
| Colors |   |
| Blue on yellow | Typed input. Change these only. |
| Black | Formula or label |
| Judgments made where the documents leave room |   |
| Wall above the wing roof | Taken as garage wall, WA-1, with its gable (A-201 elevation 4, EP-07 section 3). It is in the garage areas, not the crew wing. |
| Lighting class, Bays 3-6 | Vehicular maintenance, because E-601 note 3 lights them for vehicle service work. A-101 also shows truck parking there. If the permit reviewer treats any of the area as parking, the baseline lighting allowance drops and so does the percentage. |
| Mech / Elec room 110 | Proposed 60 W is slightly over its 56.8 W allowance. Used as scheduled; the building as a whole is well under. |
| Baseline fans | HRV-1 is replaced by the 1.60 kW exhaust fan in M-601 note 2. ERV-1 has no baseline fan (note 3). EF-2 is the same in every run. |
| Equipment not counted | No. 13 waste-oil heater (scrapped) and no. 18 fuel island canopy lights (stay on the old site meter). Marked N on the owner's list. |
| Pressure washer | Nos. 11 and 12 are one machine. The pump is counted as electricity and the burner as gas. |
| Air leakage, proposed | 0.25 cfm/SF is the specification limit on A-601. It is proved only when the finished building passes the test. |
| Rounding on the Council page | The page gives total cost only. To the nearest ten dollars, \$9,290 electricity plus \$3,240 gas looks like \$12,530 for the baseline; the total from full precision is \$12,520. The fuel split is on tab Results. |
| Left out of both columns | Unit heater fans, ceiling paddle fans, controls, exit signs and site lighting (EP-07 section 1). |
| To confirm |   |
| Block heaters, R. Herrera | No. 8 carries 9 block heaters at 480 hours each. If some of the plow trucks will park in the heated bays, fewer hours may be needed. The hours are the same in both columns, so fewer would raise the percentage slightly. |

**Sheet: Takeoff**

| Takeoff |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Measured from the August 7, 2026 set: outside face of wall, floor line to roof line, openings deducted (EP-07 section 3). No SD quantities used. |   |   |   |   |   |   |
| 1. Dimensions read from the drawings |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   | Source |
| Garage length, east-west | 150 | ft |   |   |   | A-101 dimension string; A-201 elevations 1 and 2 |
| Crew wing length, east-west | 30 | ft |   |   |   | A-101 dimension string; A-201 elevations 1 and 2 |
| Building width, north-south | 80 | ft |   |   |   | A-101 dimension string; A-201 elevations 3 and 4 |
| Garage eave height | 20 | ft |   |   |   | A-201, 20'-0" Eave |
| Garage ridge height | 23.3333 | ft |   |   |   | A-201, 23'-4" Ridge |
| Crew wing roof height | 12 | ft |   |   |   | A-201, 12'-0" Wing roof; note "12'-0" at all sides. No parapet" |
| 2. Floor and roof areas |   |   |   |   |   |   |
| Roof area is plan area; slopes are 1:12 and low slope, under 2:12. |   |   |   |   |   |   |
| Item | Length, ft | Width, ft | Area, SF |   |   | Source / how |
| Garage floor | 150 | 80 | 12000 |   |   | A-101. Plan note 2 says 12,000 SF |
| Crew wing floor | 30 | 80 | 2400 |   |   | A-101. Plan note 2 says 2,400 SF |
| Gross floor area |   |   | 14400 |   |   | Plan note 2 says 14,400 SF |
| Garage roof RF-1 |   |   | 12000 |   |   | Plan area (EP-07 section 3) |
| Crew wing roof RF-2 |   |   | 2400 |   |   | Plan area (EP-07 section 3) |
| 3. Exterior doors and windows: sizes and schedule counts |   |   |   |   |   |   |
| Mark and type | Width, ft | Height, ft | Area each, SF | Count | Total, SF | Source / where they are |
| W1 window, fixed | 10 | 4 | 40 | 8 | 320 | A-601 window schedule. North 4, east 4. All in garage walls (A-101, A-201) |
| W2 window, operable | 4 | 5 | 20 | 9 | 180 | A-601 window schedule. North 1, south 1, west 7. All in crew wing walls |
| W3 window, fixed | 6 | 5 | 30 | 2 | 60 | A-601 window schedule. West 2, crew wing (room 104) |
| D1 glazed entrance, pair | 6 | 7 | 42 | 1 | 42 | A-601 door schedule. West, crew wing |
| D2, D3 hollow metal, swinging | 3 | 7 | 21 | 2 | 42 | A-601 door schedule. Corridor ends, north and south, crew wing |
| D4, D5, D6 hollow metal, swinging | 3 | 7 | 21 | 3 | 63 | A-601 door schedule. Garage north, south, east |
| OH1 to OH8 sectional overhead | 14 | 14 | 196 | 8 | 1568 | A-601 door schedule. South 6, north 2, garage |
| 4. Exterior doors and windows: count by wall face |   |   |   |   |   |   |
| Counted on the plan (A-101) and again on the elevations (A-201). Both agree with each other and with the schedule. |   |   |   |   |   |   |
| Mark | North | South | East | West | All faces | Source / check against schedule |
| W1 | 4 | 0 | 4 | 0 | 8 | A-101, A-201. Matches schedule count |
| W2 | 1 | 1 | 0 | 7 | 9 | A-101, A-201. Matches schedule count |
| W3 | 0 | 0 | 0 | 2 | 2 | A-101, A-201. Matches schedule count |
| D1 | 0 | 0 | 0 | 1 | 1 | A-101, A-201. Matches schedule count |
| D2, D3 | 1 | 1 | 0 | 0 | 2 | A-101, A-201. Matches schedule count |
| D4, D5, D6 | 1 | 1 | 1 | 0 | 3 | A-101, A-201. Matches schedule count |
| OH1 to OH8 | 2 | 6 | 0 | 0 | 8 | A-101, A-201. Matches schedule count |
| 5. Exterior wall areas by face |   |   |   |   |   |   |
| Wall between garage and crew wing below 12'-0" separates two heated zones and is left out. The garage wall above the wing roof is exterior and belongs to the garage. |   |   |   |   |   |   |
| Wall face | Width, ft | Height, ft | Gross, SF | Openings, SF | Net, SF | How |
| Garage north | 150 | 20 | 3000 | 573 | 2427 | Openings: 4 W1, OH7, OH8, D4 |
| Garage south | 150 | 20 | 3000 | 1197 | 1803 | Openings: OH1 to OH6, D5 |
| Garage east, to eave | 80 | 20 | 1600 | 181 | 1419 | Openings: 4 W1, D6 |
| Garage east, gable triangle | 80 | 3.3333 | 133.333 | 0 | 133.333 | Half of width x rise |
| Garage west above wing roof, to eave | 80 | 8 | 640 | 0 | 640 | A-201 elevation 4, "GARAGE WALL ABOVE WING ROOF: WA-1". No openings |
| Garage west, gable triangle | 80 | 3.3333 | 133.333 | 0 | 133.333 | Half of width x rise |
| Garage walls WA-1 |   |   | 8506.67 | 1951 | 6555.67 |   |
| Crew wing north | 30 | 12 | 360 | 41 | 319 | Openings: 1 W2, D2 |
| Crew wing south | 30 | 12 | 360 | 41 | 319 | Openings: 1 W2, D3 |
| Crew wing west | 80 | 12 | 960 | 242 | 718 | Openings: 7 W2, 2 W3, D1 |
| Crew wing walls WA-2 |   |   | 1680 | 324 | 1356 |   |
| 6. Slab edge and air leakage area |   |   |   |   |   |   |
| Item | Garage | Crew wing | Building | Unit |   | How |
| Slab edge, exterior perimeter only | 380 | 140 | 520 | ft |   | North + south + one end. No edge at the wall between zones (A-601 SL-1 remark) |
| Gross exterior wall | 8506.67 | 1680 | 10186.7 | SF |   | Doors and windows included |
| Roof | 12000 | 2400 | 14400 | SF |   |   |
| Slab | 12000 | 2400 | 14400 | SF |   |   |
| Air leakage area | 32506.7 | 6480 | 38986.7 | SF |   | Gross wall + roof + slab (EP-07 section 3; A-601 air barrier note 1) |
| 7. Room areas |   |   |   |   |   |   |
| Room sizes scaled from A-101 (1/16" = 1'-0"), to wall centerlines and outside face. Garage room sizes are printed on A-101. |   |   |   |   |   |   |

… (15 more rows in the original file)

**Sheet: Inputs**

| Inputs: procedure values, envelope, mechanical, weather |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue on yellow = typed from the source named on the same row. Everything else is a formula. |   |   |   |   |   |
| 1. Procedure constants |   |   |   |   |   |
| Item | Value |   | Unit | Source | Notes |
| Reduction required by the Village | 0.25 |   | of baseline | Resolution 2026-14, Section 1 | At least 25% below 90.1-2019, on total site energy (Section 2) |
| Energy in one kWh at the site | 3412 |   | Btu/kWh | EP-07 section 12 |   |
| Energy in one Mcf of gas | 1.04 |   | MMBtu/Mcf | EP-07 section 12 |   |
| Factor, test rate at 75 Pa to average leakage | 0.112 |   | - | EP-07 section 6 |   |
| Heat carried by air | 1.08 |   | Btu/h-F per cfm | EP-07 section 6 |   |
| Hours a day | 24 |   | h | EP-07 section 6 |   |
| Hours a year | 8760 |   | h | EP-07 section 6 |   |
| Lighting heat made up by the heating system | 0.45 |   | - | EP-07 section 6 |   |
| Cooling full-load hours | 700 |   | h/yr | EP-07 section 7 |   |
| Weight of water | 8.33 |   | Btu/gal-F | EP-07 section 10 |   |
| 2. Envelope performance |   |   |   |   |   |
| Element | Baseline | Proposed | Unit | Source, baseline | Source, proposed |
| Garage walls WA-1 | 0.05 | 0.037 | Btu/h-SF-F | EP-07 section 5, wall, metal building | A-601 envelope types, WA-1, tested assembly |
| Crew wing walls WA-2 | 0.055 | 0.0457 | Btu/h-SF-F | EP-07 section 5, wall, steel framed | Layers in section 7 below (A-601). Built up on tab "Calc U-factors" |
| Garage roof RF-1 | 0.037 | 0.029 | Btu/h-SF-F | EP-07 section 5, roof, metal building | A-601 envelope types, RF-1, assembly |
| Crew wing roof RF-2 | 0.032 | 0.0262 | Btu/h-SF-F | EP-07 section 5, roof, insulation entirely above deck | Layers in section 8 below (A-601). Built up on tab "Calc U-factors" |
| Slab edge SL-1 | 0.52 | 0.45 | Btu/h-ft-F | EP-07 section 5, slab on grade, unheated | A-601 envelope types, SL-1, R-15 for 48 in. |
| Window W1, fixed | 0.36 | 0.27 | Btu/h-SF-F | EP-07 section 5, window, fixed | A-601 window schedule, NFRC |
| Window W2, operable | 0.45 | 0.29 | Btu/h-SF-F | EP-07 section 5, window, operable | A-601 window schedule, NFRC |
| Window W3, fixed | 0.36 | 0.27 | Btu/h-SF-F | EP-07 section 5, window, fixed | A-601 window schedule, NFRC |
| Door D1, glazed entrance | 0.63 | 0.45 | Btu/h-SF-F | EP-07 section 5, entrance door, glazed | A-601 door schedule, NFRC 100 |
| Doors D2 to D6, swinging, opaque | 0.37 | 0.24 | Btu/h-SF-F | EP-07 section 5, door, swinging, opaque | A-601 door schedule |
| Doors OH1 to OH8, overhead | 0.31 | 0.2 | Btu/h-SF-F | EP-07 section 5, door, nonswinging (includes vision lites) | A-601 door schedule, DASMA 105 installed |
| Air leakage rate at 75 Pa | 0.4 | 0.25 | cfm/SF | EP-07 section 5, air leakage | A-601 air barrier note 1. Specification limit, to be proved by test |
| 3. Heating, cooling and hot water equipment |   |   |   |   |   |
| Element | Baseline | Proposed | Unit | Source, baseline | Source, proposed |
| Unit heaters UH-1 to UH-4, thermal efficiency | 0.8 | 0.93 | - | EP-07 section 5, unit heater, gas | M-601, UH-1 to UH-4 |
| Heat pump HP-1, heating | 7.5 | 9.5 | HSPF2 | EP-07 section 5, heat pump, split, under 65,000 Btu/h | M-601, HP-1 |
| Heat pump HP-1, cooling | 14.3 | 18 | SEER2 | EP-07 section 5, heat pump, split, under 65,000 Btu/h | M-601, HP-1 |
| Water heater WH-1, thermal efficiency | 0.8 | 0.96 | - | EP-07 section 5, water heater, gas storage, over 75 MBH (WH-1 is 100 MBH) | M-601, WH-1 |
| Heat pump HP-1, cooling capacity | 60 | 60 | kBtu/h | Same capacity in both columns (EP-07 section 7) | M-601, HP-1, 60,000 Btu/h |
| 4. Ventilation |   |   |   |   |   |
| Element | Baseline | Proposed | Unit | Source, baseline | Source, proposed |
| HRV-1 airflow, Repair Bays 1-2 | 3000 | 3000 | cfm | Same airflow in both columns (EP-07 section 1) | M-601, HRV-1 |
| HRV-1 heat recovery | 0 | 0.65 | - | EP-07 section 5, heat recovery: none | M-601, HRV-1, seasonal sensible |
| HRV-1 fan power | 1.6 | 2.7 | kW | M-601 note 2, exhaust fan and gravity intake | M-601, HRV-1, total of both fans |
| ERV-1 airflow, crew wing | 325 | 325 | cfm | Same airflow in both columns (EP-07 section 1) | M-601, ERV-1 |
| ERV-1 heat recovery | 0 | 0.7 | - | EP-07 section 5, heat recovery: none | M-601, ERV-1, seasonal sensible |
| ERV-1 fan power | 0 | 0.28 | kW | M-601 note 3, air taken at HP-1 return, no added fan | M-601, ERV-1, total of both fans |
| Occupied ventilation hours, HRV-1 and ERV-1 | 2600 | 2600 | h/yr | Same hours in both columns (EP-07 section 1) | M-601 note 1 |
| EF-2 airflow, Service &amp; Upfit Bays 3-6 | 6000 | 6000 | cfm | Same airflow in both columns (EP-07 section 1) | M-601, EF-2. No heat recovery |
| EF-2 fan power | 2 | 2 | kW | Same fan in both columns | M-601, EF-2 |
| EF-2 full-flow hours | 260 | 260 | h/yr | Same hours in both columns (EP-07 section 1) | M-601, EF-2 remarks |
| 5. Hot water use |   |   |   |   |   |
| Item | Value |   | Unit | Source | Notes |
| Hot water | 110 |   | gal/day | M-601 note 6 |   |
| Days a year | 260 |   | days | M-601 note 6 |   |
| Water in | 50 |   | F | M-601 note 6 |   |
| Water out | 120 |   | F | M-601 note 6 |   |
| 6. Degree days, Cleveland, typical year |   |   |   |   |   |
| Source: cleveland\_degree\_days.csv, all rows. HDD50 is used for the garage (55 F) and HDD60 for the crew wing (70 F), EP-07 section 2. |   |   |   |   |   |
| Month | HDD50 (garage) | HDD60 (crew wing) |   | Source | Notes |
| Jan | 666 | 974 |   | cleveland\_degree\_days.csv, row Jan |   |
| Feb | 544 | 821 |   | cleveland\_degree\_days.csv, row Feb |   |
| Mar | 373 | 663 |   | cleveland\_degree\_days.csv, row Mar |   |
| Apr | 103 | 310 |   | cleveland\_degree\_days.csv, row Apr |   |

… (26 more rows in the original file)

**Sheet: Inputs Lighting**

| Inputs: lighting |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Fixture types and counts from sheet E-601. Allowances and hours from EP-07 section 9. |   |   |   |   |   |   |   |   |   |
| 1. Fixture types |   |   |   |   |   |   |   |   |   |
| Type | Item | Input watts |   |   |   |   |   | Source |   |
| H1 | LED linear high bay, 18,000 lm | 136 |   |   |   |   |   | E-601 luminaire schedule |   |
| A1 | 2x4 LED recessed troffer, 4,000 lm | 32 |   |   |   |   |   | E-601 luminaire schedule |   |
| B1 | 4' LED vapor-tight, 4,400 lm | 35 |   |   |   |   |   | E-601 luminaire schedule |   |
| C1 | 4' LED strip, wire guard, 4,000 lm | 30 |   |   |   |   |   | E-601 luminaire schedule |   |
| D1 | 6" LED recessed downlight, 1,500 lm | 15 |   |   |   |   |   | E-601 luminaire schedule |   |
| 2. Allowances and hours by space type |   |   |   |   |   |   |   |   |   |
|   | Space type | W/SF | Hours a year |   |   |   |   | Source |   |
|   | Conference / meeting | 0.97 | 2200 |   |   |   |   | EP-07 section 9 |   |
|   | Corridor | 0.41 | 2800 |   |   |   |   | EP-07 section 9 |   |
|   | Electrical / mechanical | 0.43 | 600 |   |   |   |   | EP-07 section 9 |   |
|   | Lobby | 0.84 | 2800 |   |   |   |   | EP-07 section 9 |   |
|   | Locker room | 0.52 | 1600 |   |   |   |   | EP-07 section 9 |   |
|   | Lounge / break room | 0.59 | 2200 |   |   |   |   | EP-07 section 9 |   |
|   | Office, enclosed, over 150 sf | 0.66 | 2200 |   |   |   |   | EP-07 section 9 |   |
|   | Restroom | 0.63 | 1600 |   |   |   |   | EP-07 section 9 |   |
|   | Storage, 50 to 1,000 sf | 0.38 | 600 |   |   |   |   | EP-07 section 9 |   |
|   | Vehicular maintenance | 0.6 | 2600 |   |   |   |   | EP-07 section 9 |   |
| 3. Fixture count by room |   |   |   |   |   |   |   |   |   |
| Room | Item | Area on E-601, SF | H1 | A1 | B1 | C1 | D1 | Space type (EP-07 section 9) | Source |
| 101 | Entry / Lobby | 130 | 0 | 0 | 0 | 0 | 4 | Lobby | E-601 fixture count by room |
| 102 | Superintendent | 156 | 0 | 2 | 0 | 0 | 0 | Office, enclosed, over 150 sf | E-601 fixture count by room |
| 103 | Foremen | 156 | 0 | 2 | 0 | 0 | 0 | Office, enclosed, over 150 sf | E-601 fixture count by room |
| 104 | Conference / Training | 234 | 0 | 4 | 0 | 0 | 0 | Conference / meeting | E-601 fixture count by room |
| 105 | Crew Break Room | 364 | 0 | 5 | 0 | 0 | 0 | Lounge / break room | E-601 fixture count by room |
| 106 | Corridor | 460 | 0 | 0 | 0 | 0 | 9 | Corridor | E-601 fixture count by room |
| 107 | Locker Room A | 264 | 0 | 0 | 3 | 0 | 0 | Locker room | E-601 fixture count by room |
| 108 | Locker Room B | 168 | 0 | 0 | 2 | 0 | 0 | Locker room | E-601 fixture count by room |
| 109 | Toilets / Showers | 168 | 0 | 0 | 2 | 0 | 0 | Restroom | E-601 fixture count by room |
| 110 | Mech / Elec | 132 | 0 | 0 | 0 | 2 | 0 | Electrical / mechanical | E-601 fixture count by room |
| 111 | Parts Storage | 168 | 0 | 0 | 0 | 2 | 0 | Storage, 50 to 1,000 sf | E-601 fixture count by room |
| 120 | Repair Bays 1-2 | 4000 | 14 | 0 | 0 | 0 | 0 | Vehicular maintenance | E-601 fixture count by room |
| 121 | Service &amp; Upfit Bays 3-6 | 8000 | 20 | 0 | 0 | 0 | 0 | Vehicular maintenance | E-601 fixture count by room. Note 3: lit for vehicle service work |
|   | All rooms | 14400 | 34 | 13 | 7 | 4 | 13 |   |   |

**Sheet: Inputs Equipment**

| Inputs: shop and crew room equipment |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied line for line from shop\_equipment\_list\_herrera.xlsx, tab "Shop equipment" (R. Herrera, 7/29/2026). |   |   |   |   |   |   |   |   |
| 1. Owner's list |   |   |   |   |   |   |   |   |
| No. | Item | Qty | kW each | Gas burner, MBH each | Hours a year, each | Moving to new bldg? | Notes (R. Herrera) | Source row |
| 1 | Air compressor, 10 hp rotary screw | 1 | 8.2 |   | 950 | Y | Runs about half of every shift | Row 6 |
| 2 | Two-post truck lift, 18,000 lb | 2 | 2.2 |   | 140 | Y |   | Row 7 |
| 3 | MIG welder, Miller | 1 | 9 |   | 130 | Y | Mostly plow and spreader repair, Nov-Mar | Row 8 |
| 4 | Plasma cutter | 1 | 6.5 |   | 40 | Y |   | Row 9 |
| 5 | Parts washer, heated | 1 | 3 |   | 520 | Y |   | Row 10 |
| 6 | Pressure washer, hot water (electric pump) | 1 | 5.6 |   | 90 | Y | Same unit as next line | Row 11 |
| 7 | Pressure washer, hot water (gas burner) | 1 |   | 300 | 90 | Y | Burner input off the plate, 300,000 Btu/h | Row 12 |
| 8 | Engine block heaters | 9 | 1 |   | 480 | Y | 9 plow trucks, on timers 1-5 am, Dec-Mar | Row 13 |
| 9 | Battery / tool charging bench | 1 | 1.2 |   | 1500 | Y |   | Row 14 |
| 10 | Tire changer and balancer | 1 | 1.9 |   | 160 | Y |   | Row 15 |
| 11 | Bench tools (grinder, drill press, band saw) | 1 | 2.8 |   | 220 | Y | All together | Row 16 |
| 12 | Fluid and DEF dispensing pumps | 3 | 0.75 |   | 120 | Y |   | Row 17 |
| 13 | Waste-oil heater, 1998 | 1 | 0.4 |   | 1800 | N | Scrap. Not moving over. | Row 18 |
| 14 | Ice machine | 1 | 0.65 |   | 4200 | Y | Summer crews | Row 19 |
| 15 | Refrigerators, break room | 2 | 0.15 |   | 3500 | Y | Cycling time | Row 20 |
| 16 | Coffee, microwave, vending | 1 | 1.1 |   | 1400 | Y |   | Row 21 |
| 17 | Computers, printer, radio base station | 1 | 0.9 |   | 3000 | Y | Radio is on all the time, rest is day shift | Row 22 |
| 18 | Fuel island canopy lights | 6 | 0.15 |   | 4100 | N | Stays on the old site meter | Row 23 |

**Sheet: Inputs Bills**

| Inputs: last twelve utility bills |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from service\_garage\_utility\_bills\_2025-26.xlsx, tab "Service garage bills" (D. Washington, 8/3/2026). Amounts include all riders, delivery and fixed charges. |   |   |   |   |   |   |
| 1. Bills as paid, existing service garage |   |   |   |   |   |   |
| Bill month | Electric, kWh | Peak, kW | Electric, \$ | Gas, Mcf | Gas, \$ | Source |
| Aug 2025 | 3980 | 19.8 | 548.1 | 3.1 | 72.01 | service\_garage\_utility\_bills\_2025-26.xlsx, row 5 |
| Sep 2025 | 3720 | 19.1 | 516.42 | 4.6 | 84.15 | service\_garage\_utility\_bills\_2025-26.xlsx, row 6 |
| Oct 2025 | 3610 | 18.4 | 505.43 | 24.8 | 247.13 | service\_garage\_utility\_bills\_2025-26.xlsx, row 7 |
| Nov 2025 | 4150 | 21.2 | 573.31 | 78.3 | 669.52 | service\_garage\_utility\_bills\_2025-26.xlsx, row 8 |
| Dec 2025 | 5240 | 26.7 | 709.16 | 141.6 | 1210.2 | service\_garage\_utility\_bills\_2025-26.xlsx, row 9 |
| Jan 2026 | 5630 | 27.9 | 762.58 | 168.9 | 1488.66 | service\_garage\_utility\_bills\_2025-26.xlsx, row 10 |
| Feb 2026 | 5210 | 27.1 | 713.16 | 139.7 | 1249.07 | service\_garage\_utility\_bills\_2025-26.xlsx, row 11 |
| Mar 2026 | 4620 | 23.8 | 631.74 | 103.2 | 910.03 | service\_garage\_utility\_bills\_2025-26.xlsx, row 12 |
| Apr 2026 | 3790 | 18.9 | 523.94 | 44.5 | 403.14 | service\_garage\_utility\_bills\_2025-26.xlsx, row 13 |
| May 2026 | 3540 | 18.2 | 495.67 | 12.4 | 143.96 | service\_garage\_utility\_bills\_2025-26.xlsx, row 14 |
| Jun 2026 | 3810 | 19.5 | 528.28 | 3.8 | 76.46 | service\_garage\_utility\_bills\_2025-26.xlsx, row 15 |
| Jul 2026 | 4060 | 20.3 | 560.48 | 2.9 | 69.62 | service\_garage\_utility\_bills\_2025-26.xlsx, row 16 |
| Peak kW is not used: the bills already include demand charges in the dollars. |   |   |   |   |   |   |

**Sheet: Calc U-factors**

| Calculation: proposed U-factors built up from layers |   |   |   |   |
|---|---|---|---|---|
| U = 1 / (sum of R), EP-07 section 4. All other proposed U-factors are tested or NFRC values on A-601. |   |   |   |   |
| 1. WA-2 crew wing exterior wall |   |   |   |   |
| Layer, outside to inside | Thickness, in. | R per in. | R-value | How |
| Outside air film |   |   | 0.17 | From tab Inputs |
| Fiber-cement panel and 1" vented air space |   |   | 0 | From tab Inputs |
| Mineral wool continuous insulation | 3 | 4.2 | 12.6 | Thickness x R per in., from tab Inputs |
| 1/2" glass-mat sheathing |   |   | 0.45 | From tab Inputs |
| 6" steel studs at 16" o.c. with R-21 batt, effective |   |   | 7.4 | From tab Inputs |
| 5/8" gypsum board |   |   | 0.56 | From tab Inputs |
| Inside air film, wall |   |   | 0.68 | From tab Inputs |
| Sum of R |   |   | 21.86 | h-SF-F/Btu |
| U = 1 / sum of R |   |   | 0.0457 | Btu/h-SF-F (EP-07 section 4) |
| 2. RF-2 crew wing roof |   |   |   |   |
| Layer, outside to inside | Thickness, in. | R per in. | R-value | How |
| Outside air film |   |   | 0.17 | From tab Inputs |
| 60 mil TPO membrane |   |   | 0 | From tab Inputs |
| 1/4" gypsum cover board |   |   | 0.28 | From tab Inputs |
| Polyisocyanurate, two staggered layers | 6.5 | 5.7 | 37.05 | Thickness x R per in., from tab Inputs |
| 1-1/2" steel deck |   |   | 0 | From tab Inputs |
| Inside air film, roof |   |   | 0.61 | From tab Inputs |
| Sum of R |   |   | 38.11 | h-SF-F/Btu |
| U = 1 / sum of R |   |   | 0.0262 | Btu/h-SF-F (EP-07 section 4) |

**Sheet: Calc Loads**

| Calculation: lighting, equipment, hot water and utility rates |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Quantities that feed the seven runs on tab "Calc Energy". |   |   |   |   |   |   |   |   |   |
| 1. Lighting by room |   |   |   |   |   |   |   |   |   |
| Baseline watts = area x allowance. Proposed watts = fixture count x input watts. Hours are the same in both columns (EP-07 section 9). |   |   |   |   |   |   |   |   |   |
| Room | Item | Area, SF | Allowance, W/SF | Hours a year | Baseline watts | Proposed watts | Baseline kWh | Proposed kWh | How |
| 101 | Entry / Lobby | 130 | 0.84 | 2800 | 109.2 | 60 | 305.76 | 168 | W/SF x area; count x watts; hours / 1,000 |
| 102 | Superintendent | 156 | 0.66 | 2200 | 102.96 | 64 | 226.512 | 140.8 | W/SF x area; count x watts; hours / 1,000 |
| 103 | Foremen | 156 | 0.66 | 2200 | 102.96 | 64 | 226.512 | 140.8 | W/SF x area; count x watts; hours / 1,000 |
| 104 | Conference / Training | 234 | 0.97 | 2200 | 226.98 | 128 | 499.356 | 281.6 | W/SF x area; count x watts; hours / 1,000 |
| 105 | Crew Break Room | 364 | 0.59 | 2200 | 214.76 | 160 | 472.472 | 352 | W/SF x area; count x watts; hours / 1,000 |
| 106 | Corridor, with passage | 460 | 0.41 | 2800 | 188.6 | 135 | 528.08 | 378 | W/SF x area; count x watts; hours / 1,000 |
| 107 | Locker Room A | 264 | 0.52 | 1600 | 137.28 | 105 | 219.648 | 168 | W/SF x area; count x watts; hours / 1,000 |
| 108 | Locker Room B | 168 | 0.52 | 1600 | 87.36 | 70 | 139.776 | 112 | W/SF x area; count x watts; hours / 1,000 |
| 109 | Toilets / Showers | 168 | 0.63 | 1600 | 105.84 | 70 | 169.344 | 112 | W/SF x area; count x watts; hours / 1,000 |
| 110 | Mech / Elec | 132 | 0.43 | 600 | 56.76 | 60 | 34.056 | 36 | W/SF x area; count x watts; hours / 1,000 |
| 111 | Parts Storage | 168 | 0.38 | 600 | 63.84 | 60 | 38.304 | 36 | W/SF x area; count x watts; hours / 1,000 |
|   | Crew wing | 2400 |   |   | 1396.54 | 976 | 2859.82 | 1925.2 |   |
| 120 | Repair Bays 1-2 | 4000 | 0.6 | 2600 | 2400 | 1904 | 6240 | 4950.4 | W/SF x area; count x watts; hours / 1,000 |
| 121 | Service &amp; Upfit Bays 3-6 | 8000 | 0.6 | 2600 | 4800 | 2720 | 12480 | 7072 | W/SF x area; count x watts; hours / 1,000 |
|   | Garage | 12000 |   |   | 7200 | 4624 | 18720 | 12022.4 |   |
|   | Building | 14400 |   |   | 8596.54 | 5600 | 21579.8 | 13947.6 |   |
| 2. Equipment that will be in the new building |   |   |   |   |   |   |   |   |   |
| Electric: quantity x average running kW x hours. Gas: burner MBH x hours. Lines marked N count as zero (EP-07 section 11). |   |   |   |   |   |   |   |   |   |
| No. | Item | Counted? 1 / 0 | kWh a year | Gas, MMBtu a year |   |   |   |   | How |
| 1 | Air compressor, 10 hp rotary screw | 1 | 7790 | 0 |   |   |   |   |   |
| 2 | Two-post truck lift, 18,000 lb | 1 | 616 | 0 |   |   |   |   |   |
| 3 | MIG welder, Miller | 1 | 1170 | 0 |   |   |   |   |   |
| 4 | Plasma cutter | 1 | 260 | 0 |   |   |   |   |   |
| 5 | Parts washer, heated | 1 | 1560 | 0 |   |   |   |   |   |
| 6 | Pressure washer, hot water (electric pump) | 1 | 504 | 0 |   |   |   |   |   |
| 7 | Pressure washer, hot water (gas burner) | 1 | 0 | 27 |   |   |   |   |   |
| 8 | Engine block heaters | 1 | 4320 | 0 |   |   |   |   |   |
| 9 | Battery / tool charging bench | 1 | 1800 | 0 |   |   |   |   |   |
| 10 | Tire changer and balancer | 1 | 304 | 0 |   |   |   |   |   |
| 11 | Bench tools (grinder, drill press, band saw) | 1 | 616 | 0 |   |   |   |   |   |
| 12 | Fluid and DEF dispensing pumps | 1 | 270 | 0 |   |   |   |   |   |
| 13 | Waste-oil heater, 1998 | 0 | 0 | 0 |   |   |   |   | Not counted: Scrap. Not moving over |
| 14 | Ice machine | 1 | 2730 | 0 |   |   |   |   |   |
| 15 | Refrigerators, break room | 1 | 1050 | 0 |   |   |   |   |   |
| 16 | Coffee, microwave, vending | 1 | 1540 | 0 |   |   |   |   |   |
| 17 | Computers, printer, radio base station | 1 | 2700 | 0 |   |   |   |   |   |
| 18 | Fuel island canopy lights | 0 | 0 | 0 |   |   |   |   | Not counted: Stays on the old site meter |
|   | Total, same in every run | 16 | 27230 | 27 |   |   |   |   |   |
| 3. Hot water heat needed |   |   |   |   |   |   |   |   |   |
|   | Item | Value | Unit |   |   |   |   |   | How |
|   | Heat into the water, before efficiency | 16.6767 | MMBtu |   |   |   |   |   | gal/day x days x 8.33 x rise / 1,000,000 (EP-07 section 10). Standby loss not counted |
| 4. Average utility rates |   |   |   |   |   |   |   |   |   |
|   | Item | Total dollars | Total use | Average rate | Unit |   |   |   | How |
|   | Electricity | 7068.27 | 51360 | 0.1376 | \$/kWh |   |   |   | Total dollars / total kWh, twelve bills (EP-07 section 12) |
|   | Natural gas | 6623.95 | 727.8 | 9.1013 | \$/Mcf |   |   |   | Total dollars / total Mcf, twelve bills (EP-07 section 12) |

**Sheet: Calc Energy**

| Calculation: annual energy, seven runs side by side |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline, proposed, and the proposed building with one feature at a time set back to baseline (EP-07 section 13). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Which features are in each run |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 = proposed value used. 0 = baseline value used. To test another combination, change switches in one of the "Without" columns, read line T15, then change them back. Leave Baseline and Proposed alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Item | Quantity | Baseline value | Proposed value | Feature | Baseline | Proposed | Without A: envelope | Without B: air barrier | Without C: heat recovery | Without D: equipment | Without E: lighting | How, and EP-07 section |
| S1 | A. Envelope insulation |   |   |   | A | 0 | 1 | 0 | 1 | 1 | 1 | 1 | Section 13 |
| S2 | B. Air barrier |   |   |   | B | 0 | 1 | 1 | 0 | 1 | 1 | 1 | Section 13 |
| S3 | C. Heat recovery |   |   |   | C | 0 | 1 | 1 | 1 | 0 | 1 | 1 | Section 13 |
| S4 | D. Equipment efficiency |   |   |   | D | 0 | 1 | 1 | 1 | 1 | 0 | 1 | Section 13 |
| S5 | E. Lighting |   |   |   | E | 0 | 1 | 1 | 1 | 1 | 1 | 0 | Section 13 |
| Garage and shop bays, 55 F |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Item | Quantity | Baseline value | Proposed value | Feature | Baseline | Proposed | Without A: envelope | Without B: air barrier | Without C: heat recovery | Without D: equipment | Without E: lighting | How, and EP-07 section |
| G1 | Walls WA-1, SF net | 6555.67 | 0.05 | 0.037 | A | 327.783 | 242.56 | 327.783 | 242.56 | 242.56 | 242.56 | 242.56 | U x area, Btu/h-F (section 6) |
| G2 | Roof RF-1, SF | 12000 | 0.037 | 0.029 | A | 444 | 348 | 444 | 348 | 348 | 348 | 348 | U x area, Btu/h-F (section 6) |
| G3 | Windows W1, SF | 320 | 0.36 | 0.27 | A | 115.2 | 86.4 | 115.2 | 86.4 | 86.4 | 86.4 | 86.4 | U x area, Btu/h-F (section 6) |
| G4 | Overhead doors OH1 to OH8, SF | 1568 | 0.31 | 0.2 | A | 486.08 | 313.6 | 486.08 | 313.6 | 313.6 | 313.6 | 313.6 | U x area, Btu/h-F (section 6) |
| G5 | Swinging doors D4, D5, D6, SF | 63 | 0.37 | 0.24 | A | 23.31 | 15.12 | 23.31 | 15.12 | 15.12 | 15.12 | 15.12 | U x area, Btu/h-F (section 6) |
| G6 | Slab edge, ft | 380 | 0.52 | 0.45 | A | 197.6 | 171 | 197.6 | 171 | 171 | 171 | 171 | F x perimeter, Btu/h-F |
| G7 | Envelope, sum |   |   |   |   | 1593.97 | 1176.68 | 1593.97 | 1176.68 | 1176.68 | 1176.68 | 1176.68 | Btu/h-F |
| G8 | Air leakage area, SF, and test rate | 32506.7 | 0.4 | 0.25 | B | 1456.3 | 910.187 | 910.187 | 1456.3 | 910.187 | 910.187 | 910.187 | CFM\_leak = test rate x 0.112 x area |
| G9 | HRV-1, Repair Bays 1-2, cfm | 3000 | 0 | 0.65 | C | 890.411 | 311.644 | 311.644 | 311.644 | 890.411 | 311.644 | 311.644 | Average cfm = airflow x (1 - recovery) x hours / 8,760 |
| G10 | EF-2, Service &amp; Upfit Bays 3-6, cfm | 6000 |   |   |   | 178.082 | 178.082 | 178.082 | 178.082 | 178.082 | 178.082 | 178.082 | Average cfm = airflow x hours / 8,760. No recovery in any run |
| G11 | H, heat loss rate |   |   |   |   | 4320.75 | 2688.59 | 3105.88 | 3278.39 | 3313.65 | 2688.59 | 2688.59 | H = sum(U x A) + F x P + 1.08 x (CFM\_leak + CFM\_vent), Btu/h-F |
| G12 | Heat loss over the year (HDD50) | 2483 |   |   |   | 257.482 | 160.218 | 185.085 | 195.366 | 197.467 | 160.218 | 160.218 | H x 24 x HDD50 / 1,000,000, MMBtu |
| G13 | Lighting make-up |   | 18720 | 12022.4 | E | 0 | 10.2835 | 10.2835 | 10.2835 | 10.2835 | 10.2835 | 0 | 0.45 x (baseline kWh - run kWh) x 3,412 / 1,000,000, MMBtu. Values shown are lighting kWh |
| G14 | Heating load |   |   |   |   | 257.482 | 170.502 | 195.369 | 205.649 | 207.751 | 170.502 | 160.218 | MMBtu |
| G15 | Garage heating, gas |   | 0.8 | 0.93 | D | 321.853 | 183.335 | 210.074 | 221.128 | 223.388 | 213.127 | 172.278 | Load / thermal efficiency, MMBtu |
| Crew wing, 70 F |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Item | Quantity | Baseline value | Proposed value | Feature | Baseline | Proposed | Without A: envelope | Without B: air barrier | Without C: heat recovery | Without D: equipment | Without E: lighting | How, and EP-07 section |
| W1 | Walls WA-2, SF net | 1356 | 0.055 | 0.0457 | A | 74.58 | 62.0311 | 74.58 | 62.0311 | 62.0311 | 62.0311 | 62.0311 | U x area, Btu/h-F (section 6) |
| W2 | Roof RF-2, SF | 2400 | 0.032 | 0.0262 | A | 76.8 | 62.9756 | 76.8 | 62.9756 | 62.9756 | 62.9756 | 62.9756 | U x area, Btu/h-F (section 6) |
| W3 | Windows W2, SF | 180 | 0.45 | 0.29 | A | 81 | 52.2 | 81 | 52.2 | 52.2 | 52.2 | 52.2 | U x area, Btu/h-F (section 6) |
| W4 | Windows W3, SF | 60 | 0.36 | 0.27 | A | 21.6 | 16.2 | 21.6 | 16.2 | 16.2 | 16.2 | 16.2 | U x area, Btu/h-F (section 6) |
| W5 | Entrance D1, SF | 42 | 0.63 | 0.45 | A | 26.46 | 18.9 | 26.46 | 18.9 | 18.9 | 18.9 | 18.9 | U x area, Btu/h-F (section 6) |
| W6 | Swinging doors D2, D3, SF | 42 | 0.37 | 0.24 | A | 15.54 | 10.08 | 15.54 | 10.08 | 10.08 | 10.08 | 10.08 | U x area, Btu/h-F (section 6) |
| W7 | Slab edge, ft | 140 | 0.52 | 0.45 | A | 72.8 | 63 | 72.8 | 63 | 63 | 63 | 63 | F x perimeter, Btu/h-F |
| W8 | Envelope, sum |   |   |   |   | 368.78 | 285.387 | 368.78 | 285.387 | 285.387 | 285.387 | 285.387 | Btu/h-F |
| W9 | Air leakage area, SF, and test rate | 6480 | 0.4 | 0.25 | B | 290.304 | 181.44 | 181.44 | 290.304 | 181.44 | 181.44 | 181.44 | CFM\_leak = test rate x 0.112 x area |
| W10 | ERV-1, crew wing, cfm | 325 | 0 | 0.7 | C | 96.4612 | 28.9384 | 28.9384 | 28.9384 | 96.4612 | 28.9384 | 28.9384 | Average cfm = airflow x (1 - recovery) x hours / 8,760 |
| W11 | H, heat loss rate |   |   |   |   | 786.486 | 512.595 | 595.989 | 630.168 | 585.52 | 512.595 | 512.595 | H = sum(U x A) + F x P + 1.08 x (CFM\_leak + CFM\_vent), Btu/h-F |
| W12 | Heat loss over the year (HDD60) | 4392 |   |   |   | 82.902 | 54.0316 | 62.822 | 66.4248 | 61.7185 | 54.0316 | 54.0316 | H x 24 x HDD60 / 1,000,000, MMBtu |
| W13 | Lighting make-up |   | 2859.82 | 1925.2 | E | 0 | 1.435 | 1.435 | 1.435 | 1.435 | 1.435 | 0 | 0.45 x (baseline kWh - run kWh) x 3,412 / 1,000,000, MMBtu. Values shown are lighting kWh |
| W14 | Heating load |   |   |   |   | 82.902 | 55.4667 | 64.257 | 67.8598 | 63.1535 | 55.4667 | 54.0316 | MMBtu |
| W15 | Crew wing heating, heat pump kWh |   | 7.5 | 9.5 | D | 11053.6 | 5838.6 | 6763.89 | 7143.14 | 6647.74 | 7395.56 | 5687.54 | Load in Btu / (HSPF2 x 1,000), kWh |
| Cooling, fans, lighting, hot water, equipment |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Item | Quantity | Baseline value | Proposed value | Feature | Baseline | Proposed | Without A: envelope | Without B: air barrier | Without C: heat recovery | Without D: equipment | Without E: lighting | How, and EP-07 section |
| C1 | Crew wing cooling, kWh (capacity, kBtu/h) | 60 | 14.3 | 18 | D | 2937.06 | 2333.33 | 2333.33 | 2333.33 | 2333.33 | 2937.06 | 2333.33 | Capacity x 700 h / SEER2, kWh (section 7) |
| F1 | HRV-1 or plain exhaust fan (hours; kW) | 2600 | 1.6 | 2.7 | C | 4160 | 7020 | 7020 | 7020 | 4160 | 7020 | 7020 | kW x hours, kWh (section 8) |
| F2 | EF-2 (hours; kW) | 260 | 2 | 2 |   | 520 | 520 | 520 | 520 | 520 | 520 | 520 | Same fan in every run, kWh |
| F3 | ERV-1 (hours; kW) | 2600 | 0 | 0.28 | C | 0 | 728 | 728 | 728 | 0 | 728 | 728 | kW x hours, kWh |
| F4 | Fans, kWh |   |   |   |   | 4680 | 8268 | 8268 | 8268 | 4680 | 8268 | 8268 | kWh |
| L1 | Lighting, garage, kWh |   | 18720 | 12022.4 | E | 18720 | 12022.4 | 12022.4 | 12022.4 | 12022.4 | 12022.4 | 18720 | From tab "Calc Loads" (section 9) |
| L2 | Lighting, crew wing, kWh |   | 2859.82 | 1925.2 | E | 2859.82 | 1925.2 | 1925.2 | 1925.2 | 1925.2 | 1925.2 | 2859.82 | From tab "Calc Loads" (section 9) |
| L3 | Lighting, kWh |   |   |   |   | 21579.8 | 13947.6 | 13947.6 | 13947.6 | 13947.6 | 13947.6 | 21579.8 | kWh |
| H1 | Hot water, gas (heat needed, MMBtu) | 16.6767 | 0.8 | 0.96 | D | 20.8458 | 17.3715 | 17.3715 | 17.3715 | 17.3715 | 20.8458 | 17.3715 | Heat needed / thermal efficiency, MMBtu (section 10) |
| P1 | Shop equipment and plug loads, kWh | 27230 |   |   |   | 27230 | 27230 | 27230 | 27230 | 27230 | 27230 | 27230 | Same in every run (section 11) |
| P2 | Pressure washer burner, gas, MMBtu | 27 |   |   |   | 27 | 27 | 27 | 27 | 27 | 27 | 27 | Same in every run (section 11) |
| Totals |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Item | Quantity | Baseline value | Proposed value | Feature | Baseline | Proposed | Without A: envelope | Without B: air barrier | Without C: heat recovery | Without D: equipment | Without E: lighting | How, and EP-07 section |
| T1 | Heating, crew wing (electric), MMBtu |   |   |   |   | 37.7149 | 19.9213 | 23.0784 | 24.3724 | 22.6821 | 25.2336 | 19.4059 | kWh x 3,412 / 1,000,000 (section 12) |

… (17 more rows in the original file)

**Sheet: Results**

| Results |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All live. Full precision is carried; rounding happens only in the "reported" figures (EP-07 section 1). |   |   |   |   |   |   |   |   |
| 1. Annual energy by end use |   |   |   |   |   |   |   |   |
| MMBtu = million Btu. Reported = full value rounded to one decimal. |   |   |   |   |   |   |   |   |
| End use | Baseline, full | Proposed, full | Baseline, reported | Proposed, reported | Change, full |   |   |   |
| Heating, crew wing, electric heat pump | 37.7149 | 19.9213 | 37.7 | 19.9 | -17.7936 |   |   |   |
| Cooling, crew wing | 10.0213 | 7.9613 | 10 | 8 | -2.0599 |   |   |   |
| Ventilation fans | 15.9682 | 28.2104 | 16 | 28.2 | 12.2423 |   |   |   |
| Lighting | 73.6303 | 47.5892 | 73.6 | 47.6 | -26.0411 |   |   |   |
| Shop equipment and plug loads | 92.9088 | 92.9088 | 92.9 | 92.9 | 0 |   |   |   |
| Electricity total | 230.243 | 196.591 | 230.2 | 196.6 | -33.6524 |   |   |   |
| Heating, garage bays, gas | 321.853 | 183.335 | 321.9 | 183.3 | -138.517 |   |   |   |
| Hot water | 20.8458 | 17.3715 | 20.8 | 17.4 | -3.4743 |   |   |   |
| Pressure washer burner | 27 | 27 | 27 | 27 | 0 |   |   |   |
| Gas total | 369.698 | 227.707 | 369.7 | 227.7 | -141.992 |   |   |   |
| Total site energy | 599.942 | 424.298 | 599.9 | 424.3 | -175.644 |   |   |   |
| 2. Reduction, energy per square foot, cost |   |   |   |   |   |   |   |   |
| Item | Baseline, full | Proposed, full | Baseline, reported | Proposed, reported | Change, full |   |   |   |
| Energy per square foot, kBtu/SF-yr | 41.6626 | 29.4651 | 41.7 | 29.5 | -12.1975 |   |   |   |
| Electricity cost, \$ a year | 9286.8 | 7929.44 | 9290 | 7930 | -1357.36 |   |   |   |
| Gas cost, \$ a year | 3235.33 | 1992.72 | 3240 | 1990 | -1242.61 |   |   |   |
| Energy cost, \$ a year | 12522.1 | 9922.17 | 12520 | 9920 | -2599.97 |   |   |   |
| Reduction in total site energy |   | 0.2928 |   | 0.293 |   |   |   |   |
| Reduction required, Resolution 2026-14 Section 1 |   | 0.25 |   | 0.25 |   |   |   |   |
| Requirement met? |   |   |   | Yes |   |   |   |   |
| Rounded fuel costs can differ by \$10 from the rounded total. Totals are rounded from full precision. |   |   |   |   |   |   |   |   |
| 3. What each feature is worth (EP-07 section 13) |   |   |   |   |   |   |   |   |
| One feature set back to its baseline value, everything else as proposed. The test against 25% uses full precision. |   |   |   |   |   |   |   |   |
| Feature | Energy it saves, MMBtu a year | Building savings without it | Still meets the resolution? | Total energy without it, MMBtu | Room left (+) or short (-) at the 25% line, MMBtu | Added cost without it, \$ a year | Energy it saves, full precision | Savings without it, full precision |
| A. Envelope insulation | 29.9 | 0.243 | No | 454.2 | -4.2 | 360 | 29.8962 | 0.2429 |
| B. Air barrier | 42.2 | 0.222 | No | 466.5 | -16.6 | 510 | 42.244 | 0.2224 |
| C. Heat recovery | 30.6 | 0.242 | No | 454.9 | -4.9 | -30 | 30.5713 | 0.2418 |
| D. Equipment efficiency | 40.6 | 0.225 | No | 464.9 | -15 | 590 | 40.6385 | 0.225 |
| E. Lighting | 14.5 | 0.269 | Yes | 438.8 | 11.2 | 930 | 14.4682 | 0.2687 |
| Sum of the five | 157.8 |   |   |   |   |   | 157.818 |   |
| Total savings, all five together | 175.6 |   |   |   |   |   | 175.644 |   |
| The five results do not add up to the total savings, because the features act on each other. For example, a leakier building burns more gas, so an efficient heater saves more in it. |   |   |   |   |   |   |   |   |
| So do not add two rows to price a double cut. Set both switches to 0 in one "Without" column on tab "Calc Energy" and read line T15. |   |   |   |   |   |   |   |   |
| A negative cost means the feature saves energy but not money: the heat recovery fans use electricity, which costs the Village more for each Btu than the gas they save. |   |   |   |   |   |   |   |   |
| 4. How much room there is |   |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |   |
| Most energy the resolution allows | 449.956 | MMBtu | 75% of baseline |   |   |   |   |   |
| Proposed building | 424.298 | MMBtu | Section 1 above |   |   |   |   |   |
| Room to spare | 25.6587 | MMBtu | Any change that adds more than this fails the resolution |   |   |   |   |   |
| Room to spare if lighting went to code minimum | 11.1904 | MMBtu | Less than any other feature is worth, so no second feature can go with it |   |   |   |   |   |
| Air leakage rate at which the building just meets 25% | 0.3411 | cfm/SF | At 75 Pa, all else as proposed. Specified limit is 0.25 (A-601) |   |   |   |   |   |

**Sheet: Council page**

| Council page figures |   |   |   |
|---|---|---|---|
| Every figure printed on the Council page (PDF), rounded as printed. The PDF was filled from this tab. |   |   |   |
| 1. Annual energy by end use, million Btu (resolution Section 3(a)) |   |   |   |
| Printed label | Code-minimum building | Proposed building | How |
| Heating the crew wing (electric heat pump) | 37.7 | 19.9 | Results section 1, one decimal |
| Cooling the crew wing | 10 | 8 | Results section 1, one decimal |
| Ventilation fans | 16 | 28.2 | Results section 1, one decimal |
| Lighting | 73.6 | 47.6 | Results section 1, one decimal |
| Shop equipment and plug-in items | 92.9 | 92.9 | Results section 1, one decimal |
| Electricity total | 230.2 | 196.6 | Results section 1, one decimal |
| Heating the garage bays | 321.9 | 183.3 | Results section 1, one decimal |
| Hot water | 20.8 | 17.4 | Results section 1, one decimal |
| Hot-water pressure washer burner | 27 | 27 | Results section 1, one decimal |
| Natural gas total | 369.7 | 227.7 | Results section 1, one decimal |
| Total energy in a year | 599.9 | 424.3 | Results section 1, one decimal |
| 2. Energy for each square foot (Section 3(b)) |   |   |   |
| Printed label | Code-minimum building | Proposed building | How |
| Thousand Btu for each square foot of floor | 41.7 | 29.5 | Results section 2, one decimal |
| Floor area, square feet | 14400 | 14400 | Takeoff section 2 |
| 3. Reduction (Section 3(c)) |   |   |   |
| Printed label |   | Proposed building | How |
| Reduction in energy use |   | 0.293 | From full-precision totals, one decimal |
| Reduction required |   | 0.25 | Resolution 2026-14, Section 1 |
| Requirement met? |   | Yes | Results section 2 |
| 4. Annual energy cost (Section 3(d)) |   |   |   |
| Printed label | Code-minimum building | Proposed building | How |
| Estimated energy cost for a year, dollars | 12520 | 9920 | Results section 2, nearest ten dollars |
| Estimated saving each year, dollars |   | 2600 | From full-precision costs, nearest ten dollars |
| Average electricity rate, cents for each kilowatt-hour |   | 13.8 | Calc Loads section 4 |
| Average gas rate, dollars for each thousand cubic feet |   | 9.1 | Calc Loads section 4 |
| 5. Plain-language conversion |   |   |   |
| Printed label |   | Value | How |
| One million Btu of electricity, in kilowatt-hours |   | 293 | 1,000,000 / 3,412 |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Each line should read OK. |   |   |   |   |
| Check | This | Should equal | Result | Where |
| Room areas add to gross floor area, SF | 14400 | 14400 | OK | Takeoff 2 and 7 |
| E-601 room areas add to gross floor area, SF | 14400 | 14400 | OK | Inputs Lighting 3 |
| Garage floor area matches plan note 2, SF | 12000 | 12000 | OK | A-101 note 2 |
| Crew wing floor area matches plan note 2, SF | 2400 | 2400 | OK | A-101 note 2 |
| Garage openings by wall = schedule counts x size, SF | 1951 | 1951 | OK | Takeoff 3, 4 and 5 |
| Crew wing openings by wall = schedule counts x size, SF | 324 | 324 | OK | Takeoff 3, 4 and 5 |
| Garage gross wall = perimeter method, SF | 8506.67 | 8506.67 | OK | 380 ft at 20 ft, plus 80 ft at 8 ft, plus two gables |
| Count of W1: plan and elevations = schedule | 8 | 8 | OK | Takeoff 3 and 4 |
| Count of W2: plan and elevations = schedule | 9 | 9 | OK | Takeoff 3 and 4 |
| Count of W3: plan and elevations = schedule | 2 | 2 | OK | Takeoff 3 and 4 |
| Count of D1: plan and elevations = schedule | 1 | 1 | OK | Takeoff 3 and 4 |
| Count of D2, D3: plan and elevations = schedule | 2 | 2 | OK | Takeoff 3 and 4 |
| Count of D4, D5, D6: plan and elevations = schedule | 3 | 3 | OK | Takeoff 3 and 4 |
| Count of OH1 to OH8: plan and elevations = schedule | 8 | 8 | OK | Takeoff 3 and 4 |
| Roof rise matches 1:12 slope over half the width, ft | 3.3333 | 3.3333 | OK | A-201, A-601 RF-1 |
| HDD50, months add to the annual row | 2483 | 2483 | OK | cleveland\_degree\_days.csv |
| HDD60, months add to the annual row | 4392 | 4392 | OK | cleveland\_degree\_days.csv |
| Bills in the rate average | 12 | 12 | OK | Inputs Bills |
| Equipment lines counted (18 listed, 2 not moving) | 16 | 16 | OK | Calc Loads 2 |
| Run "Baseline": total = kWh x 3,412 / 1,000,000 + Mcf x 1.04, MMBtu | 599.942 | 599.942 | OK | Calc Energy totals |
| Run "Proposed": total = kWh x 3,412 / 1,000,000 + Mcf x 1.04, MMBtu | 424.298 | 424.298 | OK | Calc Energy totals |
| Run "Without A: envelope": total = kWh x 3,412 / 1,000,000 + Mcf x 1.04, MMBtu | 454.194 | 454.194 | OK | Calc Energy totals |
| Run "Without B: air barrier": total = kWh x 3,412 / 1,000,000 + Mcf x 1.04, MMBtu | 466.542 | 466.542 | OK | Calc Energy totals |
| Run "Without C: heat recovery": total = kWh x 3,412 / 1,000,000 + Mcf x 1.04, MMBtu | 454.869 | 454.869 | OK | Calc Energy totals |
| Run "Without D: equipment": total = kWh x 3,412 / 1,000,000 + Mcf x 1.04, MMBtu | 464.936 | 464.936 | OK | Calc Energy totals |
| Run "Without E: lighting": total = kWh x 3,412 / 1,000,000 + Mcf x 1.04, MMBtu | 438.766 | 438.766 | OK | Calc Energy totals |
| Switches in the Baseline run add to 0 | 0 | 0 | OK | Calc Energy, top |
| Switches in the Proposed run add to 5 | 5 | 5 | OK | Calc Energy, top |
| Only switch A is off in run "Without A: envelope" | 4 | 4 | OK | Calc Energy, top |
| Only switch B is off in run "Without B: air barrier" | 4 | 4 | OK | Calc Energy, top |
| Only switch C is off in run "Without C: heat recovery" | 4 | 4 | OK | Calc Energy, top |
| Only switch D is off in run "Without D: equipment" | 4 | 4 | OK | Calc Energy, top |
| Only switch E is off in run "Without E: lighting" | 4 | 4 | OK | Calc Energy, top |
| Council page, code-minimum: printed electricity lines add to printed total | 230.2 | 230.2 | OK | Council page 1 |
| Council page, code-minimum: printed gas lines add to printed total | 369.7 | 369.7 | OK | Council page 1 |
| Council page, code-minimum: printed fuel totals add to printed total | 599.9 | 599.9 | OK | Council page 1 |
| Council page, proposed: printed electricity lines add to printed total | 196.6 | 196.6 | OK | Council page 1 |
| Council page, proposed: printed gas lines add to printed total | 227.7 | 227.7 | OK | Council page 1 |
| Council page, proposed: printed fuel totals add to printed total | 424.3 | 424.3 | OK | Council page 1 |
| All checks |   |   | ALL OK |   |
