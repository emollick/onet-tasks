# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACT\_design\_desk\_notes\_rev7.docx

[Open the file](inputs/ACT_design_desk_notes_rev7.docx) · Word document, 38 KB

#### Alkali Creek Thermal: design desk notes

Evacuated tube hot water systems, pressurized glycol. Rev. 7, September 22, 2025. H. Griffin

##### 1. How many collectors

- Size to the customer's measured use. Load = gallons x 8.33 x (heater setpoint minus measured cold feed). Take monthly totals over calendar days, so shut days count.

- Delivered heat per collector per average day = aperture area x H x η x 0.85. The 0.85 covers pipe, tank and ordinary weekend losses.

- η comes from the data sheet equation at Tm = 122 °F (50 °C), Ta = daytime ambient, and G = H / collection hours. Use IAM = 1.0 for monthly work.

- Go to the largest array, in equal series banks, that does not deliver more than the load in any month. Fewest banks the series limit allows.

##### 2. Tilt, spacing, supports

- Year-round jobs here: 45° or steeper. Face true south if the roof lets you.

- No row shades the next between 10:00 and 2:00 solar time on December 21. Same test for roof equipment south of a row.

- 12 in minimum from membrane to the low end of the collectors. Keep 6 ft off roof edges and 3 ft off roof equipment and hatches.

- Two rails per row, under the front and back feet. Rail ends run no more than 18 in past the last standoff.

##### 3. Solar loop

- 50% propylene glycol premix. Type L copper, brazed. Keep velocity at or under 4 ft/s.

- Data sheet nominal flow for all the tubes in a bank, then add the banks.

- Balancing valve with flow meter on every bank. Reverse return if it costs little pipe.

- Head = pipe length x 1.5 for fittings, plus collectors, heat exchanger and 3 ft for check valve, meters and separator. Pick the smallest stock pump that makes design flow at head plus 10%.

##### 4. Pressure and expansion

- Cold fill pressure at the mech room gauge = static height to the top header (SG 1.04) + 25 psi. Precharge 3 psi under fill.

- Relief valve: highest stock setting that is not above the lowest-rated part in the loop. Maximum pressure for sizing = 90% of relief setting.

- We size for stagnation. Expansion tank acceptance = 1.1 x (10% of loop volume + all collector volume + all roof pipe volume).

- Tank volume = acceptance x (Pmax + atm) / (Pmax - Pfill), local atmosphere. Next stock size up.

- Over 10 collectors, SB-9 buffer between loop and tank. Tee in on the cold side, between check valve and array. Nothing that can be shut between array, relief valve and tank.

##### 5. Storage side

- 2.0 gal per ft² of aperture or more for a five-day plant. No more than two tanks.

- Double wall exchanger on potable water. Duty at G = 1000 W/m² and Tm - Ta = 40 °C, all collectors. Storage side flow equals solar side.

- Storage pump head: same method as the solar loop, potable pipe data.

- Closed cold feed (check or backflow preventer): add potable expansion for all new storage from coldest feed month to the tank limit, 3.0% growth. Precharge at supply pressure. Pmax = 90% of T&P setting.

- Thermostatic mixing valve after the solar tanks, ahead of the existing heaters, set at heater setpoint. Smallest size that passes peak draw at 10 psi. Three-valve bypass around the solar tanks.

##### 6. Controls and weekends

- Solar pump on at 16 °F over tank bottom, off at 6 °F. Tank limit 180 °F. Pump locked out at 250 °F collector.

- Plants that shut on weekends: show the weekend tank temperature on the calc. Start Saturday at cold feed + 15 °F, two average July days of delivered heat, no draw. If it passes the tank limit, turn on night cooling and say so on the schematic.

##### 7. What goes out

- Drawings on 11x17. ST-1 roof array layout, to scale, on the contractor's plan, dimensioned off grid lines. ST-2 piping and control schematic with equipment schedule.

- Title block: Alkali Creek Thermal, Billings, MT; customer, project, our job number, sheet, date, revision, "Issued for pricing".

- DXF: leave the contractor's layers as they are. Ours start with ST-.

- Calc workbook with live formulas and inputs shown. Annual therms saved = delivered heat / heater efficiency.

## ACT\_stock\_and\_design\_data.xlsx

[Open the file](inputs/ACT_stock_and_design_data.xlsx) · Excel workbook, 12 KB

**Sheet: Stock**

| Alkali Creek Thermal: stock list for design |   |   |   |   |
|---|---|---|---|---|
| Count of January 5, 2026. No prices on this copy. |   |   |   |   |
| Heat exchanger duties are at 12 gpm each side with 10 °F approach, 50% glycol on the primary. Losses listed at 12 gpm. |   |   |   |   |
| Part no. | Group | Description | Data | On hand |
| HP-30 | Collector | Corvane HP-30 evacuated tube collector, 30 tube | See data sheet | 24 |
| HP-20 | Collector | Corvane HP-20 evacuated tube collector, 20 tube | See Corvane TDS | 6 |
| HP-FR30 | Frame | Tilt frame 30°, one per collector | 41 lb | 8 |
| HP-FR45 | Frame | Tilt frame 45°, one per collector | 41 lb | 22 |
| HP-FR60 | Frame | Tilt frame 60°, one per collector | 41 lb | 16 |
| HP-EXF | Fitting | Expansion fitting, series, 1 in | One between each pair in a bank | 40 |
| RL-20 | Rail | Galvanized strut rail, 20 ft stick, with splice plate | 3.1 lb/ft. Cut to suit | 30 |
| SO-12 | Standoff | Standoff post, 12 in, flashing boot, rail clamp | 11 lb. Base and anchorage by structural | 80 |
| PB-01 | Pipe support | Rubber block support with strut and clamps | Every 6 ft | 60 |
| ST-250 | Tank | Glass lined storage tank, 250 gal | 36 in OD insulated x 86 in high. 150 psi | 2 |
| ST-400 | Tank | Glass lined storage tank, 400 gal | 44 in OD insulated x 90 in high. 150 psi. 4,000 lb full | 3 |
| ST-500 | Tank | Glass lined storage tank, 500 gal | 50 in OD insulated x 94 in high. 150 psi. 4,900 lb full | 2 |
| ST-750 | Tank | Glass lined storage tank, 750 gal | 58 in OD insulated x 112 in high. 150 psi | 1 |
| ST-1000 | Tank | Glass lined storage tank, 1,000 gal | 64 in OD insulated x 120 in high. 150 psi | 1 |
| DW-50 | Heat exchanger | Double wall vented plate, 316 SS | 50,000 Btu/h. Primary 4.1 ft, secondary 3.5 ft. 0.4 gal. 150 psi | 2 |
| DW-100 | Heat exchanger | Double wall vented plate, 316 SS | 100,000 Btu/h. Primary 6.9 ft, secondary 5.8 ft. 0.8 gal. 150 psi | 3 |
| DW-150 | Heat exchanger | Double wall vented plate, 316 SS | 150,000 Btu/h. Primary 5.6 ft, secondary 4.7 ft. 1.3 gal. 150 psi | 1 |
| SW-100 | Heat exchanger | Single wall plate, 316 SS | 100,000 Btu/h. Primary 3.8 ft, secondary 3.2 ft. 0.5 gal. 150 psi. Non-potable | 4 |
| SP-18 | Pump | Solar loop circulator, cast iron, 230 °F, 120 V | 0.9 A. See Pump curves | 3 |
| SP-36 | Pump | Solar loop circulator, cast iron, 230 °F, 120 V | 2.1 A. See Pump curves | 2 |
| SP-52 | Pump | Solar loop circulator, cast iron, 230 °F, 120 V | 3.8 A. See Pump curves | 1 |
| BP-08 | Pump | Potable circulator, lead free bronze, 120 V | 0.5 A. See Pump curves | 4 |
| BP-17 | Pump | Potable circulator, lead free bronze, 120 V | 0.9 A. See Pump curves | 3 |
| BP-30 | Pump | Potable circulator, lead free bronze, 120 V | 1.8 A. See Pump curves | 1 |
| SX-26 | Expansion tank | Solar expansion tank, ASME, glycol rated, 26 gal | 125 psi. Diaphragm 210 °F max | 2 |
| SX-53 | Expansion tank | Solar expansion tank, ASME, glycol rated, 53 gal | 125 psi. Diaphragm 210 °F max. 24 in dia x 40 in | 2 |
| SX-79 | Expansion tank | Solar expansion tank, ASME, glycol rated, 79 gal | 125 psi. Diaphragm 210 °F max. 26 in dia x 50 in | 1 |
| SB-5 | Buffer vessel | Temperature buffer ahead of expansion tank, 5 gal | 150 psi | 2 |
| SB-9 | Buffer vessel | Temperature buffer ahead of expansion tank, 9 gal | 150 psi | 2 |
| PX-35 | Expansion tank | Potable expansion tank, ASME, 35 gal | 150 psi | 2 |
| PX-53 | Expansion tank | Potable expansion tank, ASME, 53 gal | 150 psi | 1 |
| PX-80 | Expansion tank | Potable expansion tank, ASME, 80 gal | 150 psi. 24 in dia x 52 in | 1 |
| RV-75S | Relief valve | Solar pressure relief, 320 °F, 3/4 in, set 75 psi |   | 4 |
| RV-100S | Relief valve | Solar pressure relief, 320 °F, 3/4 in, set 100 psi |   | 4 |
| RV-125S | Relief valve | Solar pressure relief, 320 °F, 3/4 in, set 125 psi |   | 3 |
| TP-150 | Relief valve | T&amp;P relief, 150 psi / 210 °F, 3/4 in | For storage tanks | 8 |
| BV-07 | Balancing valve | Balancing valve with sight flow meter, 1.5 to 7 gpm, 3/4 in | Loss under 1 ft at 4 gpm. 365 °F | 9 |
| FM-20 | Flow meter | Inline flow meter, 4 to 20 gpm, 1-1/4 in |   | 3 |
| CV-125 | Check valve | Spring check, metal seat, 1-1/4 in | 356 °F | 6 |
| AS-125 | Air separator | Air separator with shutoff, 1-1/4 in |   | 3 |
| AV-38 | Air vent | Manual solar air vent with shutoff, 3/8 in | 392 °F | 15 |
| FD-34 | Fill/drain | Fill and flush valve set, 3/4 in hose |   | 6 |
| PG-160 | Gauge | Pressure gauge 0 to 160 psi and dial thermometer 30 to 300 °F | Set | 10 |
| MV-100 | Mixing valve | Thermostatic mixing valve, 1 in, ASSE 1017, 90 to 150 °F | 17 gpm at 10 psi | 3 |
| MV-125 | Mixing valve | Thermostatic mixing valve, 1-1/4 in, ASSE 1017, 90 to 150 °F | 28 gpm at 10 psi | 2 |
| MV-150 | Mixing valve | Thermostatic mixing valve, 1-1/2 in, ASSE 1017, 90 to 150 °F | 45 gpm at 10 psi | 1 |
| CT-4 | Controller | Differential controller, 4 sensor, 2 relay, BTU metering, night cooling | Pt1000. Sensors included | 4 |
| PG50-5 | Fluid | Propylene glycol 50% premix, inhibited, 5 gal pail | Solar grade, -28 °F freeze | 18 |
| CC-15 | Container | Relief catch container, 15 gal, vented, steel |   | 3 |
| EP-Q | Insulation | EPDM pipe insulation, 1 in wall, 300 °F, aluminum jacket, 6 ft | All pipe sizes | 90 |

**Sheet: Pump curves**

| Pump curves, high speed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Head in ft at flow in gpm |   |   |   |   |   |   |
| Model | 0 gpm | 4 gpm | 8 gpm | 12 gpm | 16 gpm | 20 gpm |
| SP-18 | 20 | 19.4 | 18.2 | 16 | 12.8 | 8.5 |
| SP-36 | 40 | 39.4 | 38.2 | 36 | 32.5 | 27.5 |
| SP-52 | 58 | 57.5 | 56 | 53.5 | 50 | 45 |
| BP-08 | 10 | 9.6 | 8.8 | 7.2 | 4.9 | 2 |
| BP-17 | 20 | 19.5 | 18.4 | 16.6 | 13.7 | 9.5 |
| BP-30 | 33 | 32.5 | 31.4 | 29.5 | 26.5 | 22 |

**Sheet: Pipe data**

| Type L copper |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Head loss in ft per 100 ft. Velocity in ft/s. |   |   |   |   |   |   |
| 50% propylene glycol at 120 °F |   |   |   |   |   |   |
| Size | ID, in | gal per ft | 4 gpm | 8 gpm | 12 gpm | 16 gpm |
| 3/4" | 0.785 | 0.0251 | 5.5 | 18.3 | 37.2 | 61.8 |
| 1" | 1.025 | 0.0429 | 1.6 | 5.1 | 10.4 | 17.3 |
| 1-1/4" | 1.265 | 0.0653 | 0.6 | 1.9 | 3.8 | 6.4 |
| 1-1/2" | 1.505 | 0.0924 | 0.3 | 0.8 | 1.7 | 2.8 |
| Water at 100 °F |   |   |   |   |   |   |
| Size | ID, in | gal per ft | 4 gpm | 8 gpm | 12 gpm | 16 gpm |
| 3/4" | 0.785 | 0.0251 | 4.2 | 14.3 | 29.5 | 49.5 |
| 1" | 1.025 | 0.0429 | 1.2 | 4 | 8.2 | 13.7 |
| 1-1/4" | 1.265 | 0.0653 | 0.4 | 1.5 | 3 | 5 |
| 1-1/2" | 1.505 | 0.0924 | 0.2 | 0.6 | 1.3 | 2.2 |
| Velocity |   |   |   |   |   |   |
| Size | ID, in | gal per ft | 4 gpm | 8 gpm | 12 gpm | 16 gpm |
| 3/4" | 0.785 | 0.0251 | 2.7 | 5.3 | 8 | 10.6 |
| 1" | 1.025 | 0.0429 | 1.6 | 3.1 | 4.7 | 6.2 |
| 1-1/4" | 1.265 | 0.0653 | 1 | 2 | 3.1 | 4.1 |
| 1-1/2" | 1.505 | 0.0924 | 0.7 | 1.4 | 2.2 | 2.9 |

**Sheet: Climate Billings**

| Design climate, Billings, MT |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lat 45.8° N, long 108.5° W, elevation 3,120 ft (local atmosphere 13.1 psia) |   |   |   |   |   |   |   |
| Average day irradiation on a surface facing true south, kWh/m² per day. Office sizing values, rounded. |   |   |   |   |   |   |   |
| Month | Days | Horizontal | 30° tilt | 45° tilt | 60° tilt | Collection hours per day | Daytime ambient °F |
| Jan | 31 | 1.7 | 2.9 | 3.2 | 3.4 | 6.5 | 29 |
| Feb | 28 | 2.6 | 3.8 | 4.2 | 4.3 | 7.5 | 33 |
| Mar | 31 | 3.9 | 4.9 | 5.2 | 5 | 8.5 | 42 |
| Apr | 30 | 4.9 | 5.6 | 5.4 | 4.9 | 9.5 | 52 |
| May | 31 | 5.9 | 6.1 | 5.7 | 4.9 | 10 | 61 |
| Jun | 30 | 6.7 | 6.5 | 5.9 | 4.9 | 10.5 | 71 |
| Jul | 31 | 7 | 7.1 | 6.5 | 5.5 | 10.5 | 81 |
| Aug | 31 | 6 | 6.6 | 6.4 | 5.7 | 10 | 80 |
| Sep | 30 | 4.5 | 5.6 | 5.8 | 5.6 | 9 | 69 |
| Oct | 31 | 3 | 4.3 | 4.8 | 4.9 | 8 | 54 |
| Nov | 30 | 1.9 | 3.1 | 3.5 | 3.7 | 7 | 40 |
| Dec | 31 | 1.4 | 2.5 | 2.9 | 3.1 | 6 | 30 |

## Corvane\_HP-30\_data\_sheet.pdf

[Open the file](inputs/Corvane_HP-30_data_sheet.pdf) · PDF, 36 KB

```
--- page 1 of 2 ---
CORVANE HP-30
Heat pipe evacuated tube collector, 30 tube
Technical data sheet
TDS-HP30-US  Rev. F  03/2025
Corvane Thermal. Data subject to change. Coefficients are referenced to aperture area.
Page 1 of 2
86.5 in (2197 mm)
79.0 in
(2007 mm)
Front view. Header at top, 1 in union connections both ends
Side view on tilt frame
header 5.3 in deep x 6.0 in high
tilt 20° min, 80° max
Construction and dimensions
Tubes
30 x borosilicate 3.3, double wall, 58 mm OD x 1800 mm, selective AlN/Al on inner wall,
barium getter
Heat transfer
Copper heat pipe per tube, dry connection into header well. Tubes can be changed without
draining the loop.
Gross dimensions
86.5 in wide x 79.0 in long (2197 x 2007 mm)
Gross area
4.41 m² (47.5 ft²)
Aperture area
2.83 m² (30.5 ft²)
Pitch, close-coupled in series
90.0 in center to center (3.5 in for union and expansion fitting)
Weight, dry
209 lb (95 kg)
Fluid volume
0.42 gal (1.6 L)
Connections
1 in copper union, both ends of header
Tilt
20° minimum, 80° maximum from horizontal. Header must be at the top and level within
1/8 in over the bank.
Hail
Tested to 1 in (25 mm) ice ball at 51 mph
Thermal performance (aperture basis)
η = η0 - a1(Tm-Ta)/G - a2(Tm-Ta)²/G, with T in °C, G in W/m², Tm = mean fluid temperature, Ta = ambient
η0
a1, W/m²K
a2, W/m²K²
0.687
1.505
0.0111
Output per collector at normal incidence, W
Tm - Ta, K
G = 400 W/m²
G = 700 W/m²
G = 1000 W/m²
0
778
1361
1944
10
732
1315
1898
30
622
1205
1788
40
557
1140
1724
50
486
1069
1653
70
326
909
1492

--- page 2 of 2 ---
CORVANE HP-30
Heat pipe evacuated tube collector, 30 tube
Technical data sheet
TDS-HP30-US  Rev. F  03/2025
Corvane Thermal. Data subject to change. Coefficients are referenced to aperture area.
Page 2 of 2
Incidence angle modifier
Angle
0°
20°
40°
50°
60°
70°
Transverse
1.00
1.03
1.15
1.27
1.36
1.24
Longitudinal
1.00
0.99
0.96
0.92
0.85
0.71
Flow and pressure drop
Nominal flow
0.1 L/min per tube (0.026 gpm per tube)
Flow through header
5.0 gpm maximum
Series limit
150 tubes in one series bank. Flow for the bank is set by all the tubes in it.
Header flow, gpm
1.0
2.0
3.0
4.0
5.0
Head loss per collector, ft
0.06
0.22
0.46
0.80
1.25
50% propylene glycol at 120 °F.
Operating limits
Maximum working pressure
116 psi (8.0 bar)
Stagnation temperature
428 °F (220 °C) at 1000 W/m², 86 °F ambient
Fluid
Water or propylene glycol mix up to 60%. Glycol inhibited for solar use.
Wind
Rated for 130 mph on HP frame with all feet fixed
Within 10 ft of header
Copper, brazed joints or metal seated unions. No soft solder, no PEX, no plastic valves.
EPDM insulation rated 300 °F or higher, with jacket.
Installation notes
1. Banks are plumbed header to header, in one end and out the other. An expansion fitting (supplied) goes between each pair of
collectors.
2. Install the outlet temperature sensor in the 3/8 in well at the outlet end of the last collector in the bank, with heat paste.
3. Put a manual air vent with shutoff at each bank outlet. Shut it after commissioning. Automatic float vents left open will pass
steam in stagnation.
4. Evacuated glass stays cold outside and does not shed snow by melting. In snow country use steeper tilt and keep the lower
ends clear of the roof.
5. Keep tubes boxed or covered until the loop is filled. Heat pipe tips reach over 400 °F in sun within minutes.
6. A collector with the loop stopped will boil its contents back out of the header. The expansion vessel must be able to take it,
with a relief valve piped to a catch container.
Ordering
Part no.
Item
HP-30
Collector, 30 tube, with frame clips, end caps, sensor well
HP-FR30 / FR45 / FR60
Tilt frame, one per collector, 30°, 45° or 60°. Stainless, 41 lb
HP-EXF
Expansion fitting, series, 1 in
Collector on frame
FR30
FR45
FR60
Depth front to back on roof, in
68
56
40
Low end to top of header, in
44
59.5
71
```

## EHCM\_hot\_water\_log\_2025.xlsx

[Open the file](inputs/EHCM_hot_water_log_2025.xlsx) · Excel workbook, 18 KB

**Sheet: 2025 log**

| Emerald Hills Custom Meats |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pre-op sanitation log: wash-down hot water, calendar 2025 |   |   |   |   |   |   |   |   |
| Read before start of shift every production day. Meter is on the 1-1/2" cold feed to the two water heaters. Register reads x10 gallons. Cold °F is the gauge at the same spot. |   |   |   |   |   |   |   |   |
| Date | Day | Time | Initials | Hot °F at wash sta. 1 | Cold feed °F | HW meter (x10 gal) | Pre-op OK? | Remarks |
| 2025-01-02 | Thu | 05:10 | PO | 139 | 42 | 31877 | Y | first day back |
| 2025-01-03 | Fri | 05:10 | IH | 139 | 42 | 32012 | Y |   |
| 2025-01-06 | Mon | 05:35 | PO | 139 | 42 | 32158 | Y |   |
| 2025-01-07 | Tue | 05:40 | PO | 138 | 43 | 32275 | Y |   |
| 2025-01-08 | Wed | 05:15 | BW | 140 | 42 | 32423 | Y |   |
| 2025-01-09 | Thu | 05:20 | BW | 141 | 43 | 32560 | Y |   |
| 2025-01-10 | Fri | 05:30 | PO | 140 | 42 | 32683 | Y |   |
| 2025-01-13 | Mon | 05:20 | IH | 140 | 42 | 32819 | Y |   |
| 2025-01-14 | Tue | 05:40 | PO | 139 | 43 | 32956 | Y |   |
| 2025-01-15 | Wed | 05:35 | PO | 140 | 42 | 33093 | Y |   |
| 2025-01-16 | Thu | 05:25 | IH | 139 | 42 | 33234 | Y |   |
| 2025-01-17 | Fri | 05:20 | PO | 139 | 41 | 33380 | Y |   |
| 2025-01-20 | Mon | 05:15 | PO | 141 | 42 | 33534 | Y |   |
| 2025-01-21 | Tue | 05:10 | PO | 138 | 42 | 33665 | Y |   |
| 2025-01-22 | Wed | 05:35 | PO | 139 | 42 | 33813 | Y |   |
| 2025-01-23 | Thu | 05:40 | PO | 140 | 42 | 33938 | Y |   |
| 2025-01-24 | Fri | 05:25 | PO | 138 | 43 | 34060 | Y |   |
| 2025-01-27 | Mon | 05:20 | IH | 138 | 43 | 34214 | Y |   |
| 2025-01-28 | Tue | 05:30 | PO | 140 | 42 | 34340 | Y |   |
| 2025-01-29 | Wed | 05:30 | BW | 139 | 41 | 34487 | Y |   |
| 2025-01-30 | Thu | 05:40 | PO | 141 | 43 | 34632 | Y |   |
| 2025-01-31 | Fri | 05:35 | BW | 140 | 42 | 34763 | Y |   |
| 2025-02-03 | Mon | 05:20 | PO | 139 | 41 | 34909 | Y |   |
| 2025-02-04 | Tue | 05:30 | PO | 141 | 41 | 35026 | Y |   |
| 2025-02-05 | Wed | 05:30 | PO | 139 | 40 | 35156 | Y |   |
| 2025-02-06 | Thu | 05:30 | PO | 141 | 41 | 35287 | Y |   |
| 2025-02-07 | Fri | 05:20 | IH | 140 | 41 | 35416 | Y |   |
| 2025-02-10 | Mon | 05:30 | BW | 139 | 42 | 35570 | Y |   |
| 2025-02-11 | Tue | 05:20 | BW | 142 | 41 | 35685 | Y |   |
| 2025-02-12 | Wed | 05:30 | BW | 139 | 41 | 35828 | Y | -19 outside, cooler dock hose froze |
| 2025-02-13 | Thu | 05:10 | BW | 141 | 41 | 35963 | Y |   |
| 2025-02-14 | Fri | 05:35 | PO | 139 | 41 | 36108 | Y |   |
| 2025-02-17 | Mon | 05:25 | PO | 139 | 41 | 36255 | Y |   |
| 2025-02-18 | Tue | 05:10 | PO | 139 | 41 | 36375 | Y |   |
| 2025-02-19 | Wed | 05:20 | PO | 139 | 41 | 36502 | Y |   |
| 2025-02-20 | Thu | 05:25 | PO | 139 | 41 | 36634 | Y |   |
| 2025-02-21 | Fri | 05:20 | PO | 142 | 41 | 36772 | Y |   |
| 2025-02-24 | Mon | 05:15 | PO | 140 | 41 | 36912 | Y |   |
| 2025-02-25 | Tue | 05:20 | IH | 140 | 41 | 37040 | Y |   |
| 2025-02-26 | Wed | 05:15 | PO | 141 | 41 | 37181 | Y |   |
| 2025-02-27 | Thu | 05:25 | PO | 141 | 41 | 37302 | Y |   |
| 2025-02-28 | Fri | 05:10 | PO | 141 | 41 | 37423 | Y |   |
| 2025-03-03 | Mon | 05:30 | BW | 139 | 42 | 37571 | Y |   |
| 2025-03-04 | Tue | 05:30 | PO | 141 | 44 | 37709 | Y |   |
| 2025-03-05 | Wed | 05:25 | PO | 140 | 43 | 37842 | Y |   |
| 2025-03-06 | Thu | 05:35 | BW | 139 | 43 | 37983 | Y |   |
| 2025-03-07 | Fri | 05:40 | PO | 140 | 43 | 38106 | Y |   |
| 2025-03-10 | Mon | 05:40 | BW | 142 | 44 | 38255 | Y |   |
| 2025-03-11 | Tue | 05:20 | PO | 138 | 42 | 38393 | Y |   |
| 2025-03-12 | Wed | 05:25 | PO | 142 | 44 | 38537 | Y |   |
| 2025-03-13 | Thu | 05:15 | PO | 140 | 44 | 38670 | Y |   |
| 2025-03-14 | Fri | 05:10 | IH | 138 | 43 | 38814 | Y |   |
| 2025-03-17 | Mon | 05:20 | PO | 142 | 43 | 38957 | Y |   |
| 2025-03-18 | Tue | 05:30 | PO | 140 | 43 | 39071 | Y |   |
| 2025-03-19 | Wed | 05:20 | PO | 141 | 44 | 39203 | Y |   |
| 2025-03-20 | Thu | 05:25 | PO | 127 | 43 | 39344 | N - held start 40 min | htr 2 pilot out, relit |

… (205 more rows in the original file)

**Sheet: Notes**

- Closed 2025: Jan 1, Memorial Day, Jul 4, Labor Day, Thanksgiving, Dec 25 and 26. Closed Jan 1, 2026.
- Normal week is Mon to Fri. Saturdays only in game season (late Oct to Nov).
- Heaters are set at 140. Sterilizers have their own 180 booster after the heaters.
- Pedro Okafor, plant manager

## Lockhart\_roof\_load\_letter.pdf

[Open the file](inputs/Lockhart_roof_load_letter.pdf) · PDF, 30 KB

```
LOCKHART STRUCTURAL, PLLC
2nd Avenue North, Billings, Montana   |   406-555-0164
January 9, 2026
Carlos Luna
Pryor Gap Mechanical
Lockwood, Montana
Re: Emerald Hills Custom Meats, Processing Building. Added load on existing roof from
solar collectors. LS job 26-004
Carlos,
I checked the existing joists and girders from the 1994 shop drawings and my site visit on January
6. Basis was 30 psf ground snow, 115 mph wind (Risk Category II, Exposure C), and the existing
dead and hung loads. The roof can take a tilted collector array within these limits:
1.  Location. Between Grid 2 and Grid 4 only. The meat rail is hung from the roof in bays 1-2 and
4-5, and those joists have nothing left to give.
2.  Drift. Nothing within 12'-0" of Grid A. That strip carries the snow drift off the cooler building.
3.  Height. Top of collectors and frames no more than 6'-0" above the membrane. My uplift and
overturning checks stop there.
4.  Average dead load. 4.0 psf maximum, taken over the outline of the whole array field. Count
collectors full, frames, rails and roof piping.
5.  Standoffs. Centered on joists only. 300 lb dead load maximum at any one standoff. Standoffs
on adjacent joists, no skipped joists along a rail.
6.  Pipe supports. Rubber block supports on the membrane are fine anywhere outside the drift
strip, 10 lb/ft maximum.
Snow between tilted rows was included, based on at least 12 inches clear under the collectors.
I will detail the standoff base and its anchorage to the joist top chord myself once I have your final
layout with standoff positions. Uplift is mine, not the collector supplier's.
Sincerely,
Elizabeth Lockhart, P.E., S.E.
Lockhart Structural, PLLC
```

## PGM\_R-1\_existing\_roof.dxf

[Open the file](inputs/PGM_R-1_existing_roof.dxf) · CAD drawing (DXF), 83 KB

```
Drawing with 192 objects on the layers 0, Defpoints, S-GRID, S-JOIST, S-GIRDER, A-ROOF-EDGE, A-PARAPET, M-ROOF-EQPT, P-ROOF, P-PIPE-PEN, A-ADJ-BLDG, A-ANNO, A-DIMS, A-TITLE
Text in the drawing:
1
2
3
4
5
D
C
B
A
COOLER BUILDING (ROOF 8'-0" HIGHER THAN PROCESSING BLDG)
RTU-1
10'-0" x 7'-0" x 60" HIGH
RTU-2
10'-0" x 7'-0" x 60" HIGH
CU-1 / CU-2
COOLER CONDENSERS
12'-0" x 4'-0" x 48" HIGH
EF-1
CUT ROOM EXHAUST
3'-0" SQ CURB, 36" HIGH
ROOF HATCH
3'-0" x 4'-0"
GUARDRAIL
TO 42"
VTR-1
4" VENT, 24" HIGH
VTR-2
3" VENT, 24" HIGH
RD-1
RD-2
RD-3
RD-4
PIPE PENETRATION
2 SLEEVES, DOWN TO MECH ROOM
NOTES
1. PLAN NORTH = TRUE NORTH (CHECKED ON SITE).
2. WHITE TPO ROOF, 2022. LEVEL DECK. CRICKETS AT
    DRAINS ONLY, TREAT FIELD AS LEVEL.
3. BAR JOISTS RUN NORTH-SOUTH AT 5'-0" O.C., LINED
    UP WITH GRIDS 1 TO 5. SHOWN DASHED.
4. PARAPET 18" HIGH ON SOUTH, EAST AND WEST.
    COOLER BUILDING WALL ON NORTH.
5. TOP OF MEMBRANE IS 16'-6" ABOVE MECH ROOM
    FLOOR.
6. ALL EQUIPMENT HEIGHTS ARE ABOVE MEMBRANE.
7. NOTHING ELSE SHADES THE ROOF. OPEN LOT SOUTH.
LOCATIONS OFF GRID 1 / GRID D (TO CENTER)
ITEM
EAST OF 1
NORTH OF D
RTU-1
13'-0"
33'-6"
RTU-2
88'-0"
33'-6"
CU-1/CU-2
88'-0"
54'-0"
EF-1
45'-6"
37'-6"
ROOF HATCH
71'-6"
10'-0"
VTR-1
52'-0"
20'-0"
VTR-2
38'-0"
56'-0"
RD-1
12'-6"
16'-0"
RD-2
62'-6"
20'-0"
RD-3
12'-6"
56'-0"
RD-4
87'-6"
65'-0"
PIPE PEN.
70'-0"
54'-0"
N
PRYOR GAP MECHANICAL
LOCKWOOD, MONTANA

EMERALD HILLS CUSTOM MEATS
PROCESSING BUILDING
EXISTING ROOF PLAN

FIELD MEASURED: J. ROMERO   1/8/2026
PGM JOB 25-118     SHEET: R-1     REV 0
SCALE: 1" = 10'-0" ON 11x17     UNITS: INCHES
```

## PGM\_R-1\_existing\_roof.pdf

[Open the file](inputs/PGM_R-1_existing_roof.pdf) · PDF, 210 KB

1 drawn or scanned page (210 KB).

## PGM\_site\_survey\_EHCM.docx

[Open the file](inputs/PGM_site_survey_EHCM.docx) · Word document, 76 KB

#### Pryor Gap Mechanical: site survey

| **Job**   | PGM 25-118, Emerald Hills Custom Meats, solar preheat for wash-down water                                     |
|-----------|---------------------------------------------------------------------------------------------------------------|
| **Where** | Processing Building, Lockwood, MT                                                                             |
| **Visit** | January 8, 2026, 8:30 to 11:45. Jose Romero. On site: Pedro Okafor (plant manager), Brian Woods (maintenance) |

##### Plant and hot water

| **Hours**        | Monday to Friday, one shift. Wash-down starts about 2:30 and runs to about 5:00. Saturdays only in game season.                                          |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Use**          | All metered. See Pedro's log. Nothing else is on the meter.                                                                                              |
| **Peak draw**    | 24 gpm with four wash stations open. Timed it off the meter during wash-down.                                                                            |
| **Heaters**      | WH-1 and WH-2, gas, 100 gal, 199,000 Btu/h each, in parallel. 2019. Nameplate thermal efficiency 80%. Set at 140 °F. Both stay. Inlet rating 160 °F max. |
| **Sterilizers**  | 180 °F booster, electric, downstream of WH-1/WH-2. Not part of this.                                                                                     |
| **Recirc**       | 3/4 in return from wash stations, pump P-1. Ties into the cold inlet header at WH-1/WH-2. It stays at the heaters.                                       |
| **Cold feed**    | 1-1/2 in copper, 60 psi after the RPZ and PRV. RPZ is 2021. Existing 8 gal potable expansion tank serves the two heaters.                                |
| **Tie-in point** | Between the meter and the cold inlet header, ahead of the recirc tie-in. 6 ft of straight 1-1/2 in there with room to cut in tees.                       |

##### Mech room (ground floor, directly under the NE part of Grids 3-4)

| **Size**        | 24'-0" x 14'-0". Slab on grade, 6 in, good shape.                                                                                      |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **Headroom**    | 9'-2" clear under the sprinkler main over the whole open area.                                                                         |
| **Way in**      | Double door from the dock, 4'-6" clear x 7'-0". No other way in for anything big. Tanks can come in on their side and stand up inside. |
| **Open floor**  | 16'-0" x 6'-0" along the north wall.                                                                                                   |
| **Power**       | Panel LP-2, two spare 20 A 120 V breakers.                                                                                             |
| **Drain**       | 4 in floor drain, middle of the room.                                                                                                  |
| **Winter temp** | About 60 °F. Never freezes.                                                                                                            |

(picture)

Sketch, not to exact scale. North is up.

##### Pipe runs

| **Run**                                                                             | **Length** |
|-------------------------------------------------------------------------------------|------------|
| Roof penetration to pump station on north wall (one way, includes drop and offsets) | 28 ft      |
| Solar heat exchanger to far tank (one way)                                          | 22 ft      |
| Solar tanks to cold feed tie-in (one way)                                           | 26 ft      |
| Pressure gauge at pump station, above floor                                         | 4'-0"      |
| Top of membrane above mech room floor                                               | 16'-6"     |

##### Roof

- Measured and drawn on R-1. Roof plan is good to about an inch.

- PGM sets the two pipe sleeves where R-1 shows them, in the bay with the mech room right below.

- Brian says snow stays on the roof about a foot deep in a bad winter, less on the south half.

- Roof warranty needs the roofer to flash every standoff. Pedro has the contact.
