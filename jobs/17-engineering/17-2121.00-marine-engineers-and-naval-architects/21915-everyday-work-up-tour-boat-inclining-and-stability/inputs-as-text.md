# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FE-STD-07\_Rev5\_Intact\_Stability\_Basis.docx

[Open the file](inputs/FE-STD-07_Rev5_Intact_Stability_Basis.docx) · Word document, 39 KB

#### FE-STD-07 Intact Stability Basis for Passenger Vessels

Rev 5, 03 March 2025. Owner: M. Sorensen, Director, Fleet Engineering. Regulatory review: W. Kaplan.

Applies to company passenger vessels over 65 ft or carrying more than 49 passengers, on protected waters, reviewed under 46 CFR Subchapter S. Units are feet, long tons (2,240 lb) and degrees.

##### 1. Inclining tests

Reduce tests per ASTM F1321. Use displacement and KM for the floating waterline at the test, with trim. Plot heeling moment against tangent for every pendulum. Take the as-inclined condition to light ship with the weight survey. Light ship is the vessel complete and ready for service with machinery liquids at operating level and no fuel, water, sewage, stores, crew or passengers. Light ship is used as found, with no added margin.

##### 2. Loading conditions

Check five conditions as a minimum. Percentages are of full tank gallons or of full stores weight.

| No. | Condition                | Passengers | Fuel | Potable water | Sewage | Stores |
|-----|--------------------------|------------|------|---------------|--------|--------|
| 1   | Departure                | Full       | 98%  | 98%           | 10%    | 100%   |
| 2   | Mid trip                 | Full       | 50%  | 50%           | 50%    | 50%    |
| 3   | Arrival                  | Full       | 10%  | 10%           | 95%    | 25%    |
| 4   | Departure, no passengers | 0          | 98%  | 98%           | 10%    | 100%   |
| 5   | Arrival, no passengers   | 0          | 10%  | 10%           | 95%    | 25%    |

Crew are aboard in every condition.

##### 3. Deadweight

- Persons: 185 lb each, including effects. VCG 3.0 ft above the deck they stand on.

- Passengers: LCG at the centroid of the passenger area of that deck, from the general arrangement.

- Stores and bar stock: at the location given by Operations. VCG 2.5 ft above deck.

- Free surface: count every fuel, water and sewage tank as slack in every condition, at its tabulated slack free surface moment.

- Trim: use drafts and KM at the equilibrium trim.

##### 4. Criteria

GM below is the available GM after free surface correction. Every condition must meet 4.1, 4.2 and 4.3.

###### 4.1 Weather, 46 CFR 170.170

GM required = P A H / (Δ tan T)

| Symbol | Meaning                                                                                       |
|--------|-----------------------------------------------------------------------------------------------|
| P      | 0.0025 + (L/14,200)² LT/ft² for protected waters, L = length between perpendiculars, ft       |
| A      | Projected lateral area above the waterline, ft²                                               |
| H      | Vertical distance from the centroid of A to half draft, ft                                    |
| Δ      | Displacement, LT                                                                              |
| T      | 14 degrees, or the angle that immerses half the freeboard to the deck edge, whichever is less |

###### 4.2 Passenger heel, 46 CFR 171.050

GM required = (W/Δ)(2/3)(b) / tan T

| Symbol | Meaning                                                                                                                                                      |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| W      | Total weight of passengers, LT                                                                                                                               |
| b      | Distance from centerline to the geometric center of the passenger deck on one side, ft. With two passenger decks use the mean weighted by passengers on each |
| T      | 14 degrees, or the angle at which the deck edge is first submerged, whichever is less                                                                        |

###### 4.3 Damage

KG corrected for free surface not above the maximum KG in the current damage calculation for the vessel.

##### 5. Windage and freeboard

- Count the hull, deckhouse, wheelhouse, canopy, solid bulwarks and side curtains as solid. Take curtains as rolled down (closed).

- Open rails, mast and antennas: add 3% to the solid area, at the same centroid.

- Use the waterline at the midships draft. Trim may be ignored for A and H.

- Freeboard for T: the least freeboard along the main deck edge with the vessel at its equilibrium trim. Use half the molded beam at deck.

##### 6. Presentation

Calculations go to the Marine Safety Center as a workbook and a PDF print. Show source, units and method on each sheet. Give light ship weight to 0.1 LT and centers and GM to 0.01 ft. Passenger limits are whole persons.

## HH-101\_RevD\_Profile\_and\_Decks.dxf

[Open the file](inputs/HH-101_RevD_Profile_and_Decks.dxf) · CAD drawing (DXF), 96 KB

```
Drawing with 211 objects on the layers 0, Defpoints, OUTL-HULL, OUTL-HOUSE, OUTL-UPPER BULWARK, OUTL-CURTAINS, OUTL-CANOPY, OUTL-WHEELHOUSE, DETAIL, RAIL-MAST, WL, CL, PAX-AREA, DECK, FRAMES, DIM, TEXT, TITLE
Text in the drawing:
skeg/rudder shown for ref.
DWL 4'-0"
BL
Fr 0
Fr 5
Fr 10
Fr 15
Fr 20
Fr 25
Fr 30
Fr 35
Fr 40
SALOON (MAIN DECK)
UPPER DECK BULWARK, SOLID
ROLL-DOWN CLEAR CURTAINS (REV D)
CANOPY, HARD TOP (REV D)
W/H
OUTBOARD PROFILE, STBD SIDE
CL
STAIR UP
GALLEY
HEADS
MAIN DECK PASSENGER AREA
MAIN DECK PLAN, DECK 7.0 FT ABV BL IN WAY OF HOUSE
CL
STAIR DN
WHEELHOUSE
BAR
UPPER DECK PASSENGER AREA
UPPER DECK PLAN, DECK 14.8 FT ABV BL
NOTES
1. DIMENSIONS IN DECIMAL FEET. MODEL UNITS ARE FEET, 1:1.
2. PROFILE ORIGIN IS FP (STA 0) AT BASELINE. X POSITIVE AFT.
3. FRAME SPACING 2'-0". FR 0 AT FP, FR 41 AT AP.
4. DECK EDGE IS LEVEL AT 7.0 FT ABV BL FROM X = 41 FT TO AP.
5. PASSENGER AREAS SHOWN DASHED, LESS STAIR OPENING.
6. WHEELHOUSE DECK IS UPPER DECK.
REVISIONS
A  05-12-2008  ISSUED FOR COI
B  02-20-2014  HEADS REARRANGED
C  11-08-2019  UPPER BAR ADDED
D  10-17-2025  HARD TOP CANOPY, CURTAINS, W/H RAISED, NEW BAR.  DRN CK
OCOTILLO RANGE RESORTS & ATTRACTIONS, INC.
FLEET ENGINEERING, PHOENIX, AZ
M/V HAVASU HERON, HULL 214
OUTBOARD PROFILE AND DECK PLANS
DWG HH-101   REV D
SHEET 1 OF 1
DRAWN: C. KENNEDY  10-17-2025
SCALE 3/16" = 1'-0" ON 22 X 34
```

## HH-101\_RevD\_Profile\_and\_Decks.pdf

[Open the file](inputs/HH-101_RevD_Profile_and_Decks.pdf) · PDF, 207 KB

1 drawn or scanned page (207 KB).

## Hull214\_Hydrostatics\_Tanks\_Rev3.xlsx

[Open the file](inputs/Hull214_Hydrostatics_Tanks_Rev3.xlsx) · Excel workbook, 13 KB

**Sheet: Hydrostatics**

| Trim by stern, ft | Draft at midships, ft | Displ, LT FW | LCB, ft | KB, ft | LCF, ft | TPI, LT/in | MT1, ft-LT/in | KMT, ft | KML, ft |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 64.68 | 43.21 | 1.989 | 45.59 | 3.037 | 16.38 | 16.416 | 251.2 |
| 0 | 3.1 | 68.33 | 43.33 | 2.046 | 45.53 | 3.047 | 16.5 | 15.782 | 239.6 |
| 0 | 3.2 | 71.99 | 43.44 | 2.102 | 45.46 | 3.056 | 16.61 | 15.214 | 229.1 |
| 0 | 3.3 | 75.66 | 43.54 | 2.158 | 45.41 | 3.066 | 16.72 | 14.705 | 219.6 |
| 0 | 3.4 | 79.35 | 43.63 | 2.213 | 45.35 | 3.075 | 16.83 | 14.246 | 210.9 |
| 0 | 3.5 | 83.04 | 43.7 | 2.268 | 45.29 | 3.084 | 16.93 | 13.831 | 202.9 |
| 0 | 3.6 | 86.75 | 43.77 | 2.323 | 45.24 | 3.093 | 17.03 | 13.455 | 195.5 |
| 0 | 3.7 | 90.47 | 43.83 | 2.377 | 45.19 | 3.102 | 17.13 | 13.113 | 188.7 |
| 0 | 3.8 | 94.19 | 43.88 | 2.432 | 45.14 | 3.111 | 17.23 | 12.801 | 182.5 |
| 0 | 3.9 | 97.93 | 43.93 | 2.486 | 45.09 | 3.12 | 17.33 | 12.516 | 176.6 |
| 0 | 4 | 101.68 | 43.97 | 2.54 | 45.04 | 3.129 | 17.43 | 12.256 | 171.2 |
| 0 | 4.1 | 105.44 | 44.01 | 2.594 | 44.99 | 3.138 | 17.53 | 12.016 | 166.2 |
| 0 | 4.2 | 109.21 | 44.04 | 2.647 | 44.94 | 3.147 | 17.63 | 11.797 | 161.5 |
| 0 | 4.3 | 112.99 | 44.07 | 2.701 | 44.89 | 3.155 | 17.73 | 11.595 | 157.1 |
| 0 | 4.4 | 116.79 | 44.09 | 2.755 | 44.84 | 3.164 | 17.82 | 11.409 | 152.9 |
| 0 | 4.5 | 120.59 | 44.12 | 2.808 | 44.79 | 3.173 | 17.92 | 11.238 | 149.1 |
| 0 | 4.6 | 124.4 | 44.14 | 2.861 | 44.74 | 3.182 | 18.03 | 11.08 | 145.5 |
| 0 | 4.7 | 128.23 | 44.15 | 2.915 | 44.69 | 3.191 | 18.13 | 10.934 | 142 |
| 0 | 4.8 | 132.06 | 44.17 | 2.968 | 44.64 | 3.201 | 18.23 | 10.799 | 138.8 |
| 0 | 4.9 | 135.91 | 44.18 | 3.021 | 44.59 | 3.21 | 18.34 | 10.675 | 135.8 |
| 0 | 5 | 139.76 | 44.19 | 3.075 | 44.53 | 3.219 | 18.45 | 10.56 | 133 |
| 0.5 | 3 | 65.71 | 44.73 | 2.01 | 45.78 | 3.027 | 16.18 | 16.201 | 244.2 |
| 0.5 | 3.1 | 69.35 | 44.79 | 2.066 | 45.7 | 3.037 | 16.31 | 15.594 | 233.4 |
| 0.5 | 3.2 | 73 | 44.83 | 2.121 | 45.64 | 3.047 | 16.43 | 15.048 | 223.6 |
| 0.5 | 3.3 | 76.67 | 44.87 | 2.177 | 45.57 | 3.057 | 16.55 | 14.557 | 214.6 |
| 0.5 | 3.4 | 80.34 | 44.9 | 2.232 | 45.51 | 3.067 | 16.66 | 14.114 | 206.3 |
| 0.5 | 3.5 | 84.03 | 44.92 | 2.286 | 45.45 | 3.076 | 16.77 | 13.712 | 198.7 |
| 0.5 | 3.6 | 87.72 | 44.94 | 2.341 | 45.39 | 3.086 | 16.88 | 13.347 | 191.7 |
| 0.5 | 3.7 | 91.43 | 44.96 | 2.395 | 45.34 | 3.095 | 16.98 | 13.015 | 185.2 |
| 0.5 | 3.8 | 95.15 | 44.98 | 2.449 | 45.29 | 3.104 | 17.09 | 12.712 | 179.1 |
| 0.5 | 3.9 | 98.88 | 44.99 | 2.503 | 45.24 | 3.113 | 17.19 | 12.435 | 173.5 |
| 0.5 | 4 | 102.62 | 44.99 | 2.556 | 45.19 | 3.122 | 17.29 | 12.18 | 168.3 |
| 0.5 | 4.1 | 106.37 | 45 | 2.61 | 45.14 | 3.13 | 17.38 | 11.947 | 163.4 |
| 0.5 | 4.2 | 110.14 | 45 | 2.663 | 45.09 | 3.139 | 17.48 | 11.733 | 158.9 |
| 0.5 | 4.3 | 113.91 | 45.01 | 2.717 | 45.04 | 3.148 | 17.58 | 11.536 | 154.6 |
| 0.5 | 4.4 | 117.69 | 45.01 | 2.77 | 44.99 | 3.157 | 17.68 | 11.354 | 150.6 |
| 0.5 | 4.5 | 121.48 | 45 | 2.823 | 44.94 | 3.166 | 17.78 | 11.187 | 146.8 |
| 0.5 | 4.6 | 125.29 | 45 | 2.876 | 44.89 | 3.175 | 17.88 | 11.032 | 143.3 |
| 0.5 | 4.7 | 129.1 | 45 | 2.93 | 44.84 | 3.184 | 17.98 | 10.89 | 139.9 |
| 0.5 | 4.8 | 132.93 | 44.99 | 2.983 | 44.79 | 3.193 | 18.08 | 10.758 | 136.8 |
| 0.5 | 4.9 | 136.77 | 44.99 | 3.036 | 44.74 | 3.202 | 18.18 | 10.636 | 133.8 |
| 0.5 | 5 | 140.61 | 44.98 | 3.089 | 44.69 | 3.211 | 18.28 | 10.523 | 131 |
| 1 | 3 | 66.79 | 46.19 | 2.04 | 45.99 | 3.014 | 15.95 | 15.988 | 237 |
| 1 | 3.1 | 70.42 | 46.18 | 2.095 | 45.9 | 3.026 | 16.09 | 15.409 | 227 |
| 1 | 3.2 | 74.06 | 46.17 | 2.149 | 45.82 | 3.037 | 16.23 | 14.887 | 217.8 |
| 1 | 3.3 | 77.71 | 46.15 | 2.204 | 45.75 | 3.048 | 16.36 | 14.415 | 209.4 |
| 1 | 3.4 | 81.37 | 46.13 | 2.258 | 45.68 | 3.058 | 16.48 | 13.987 | 201.6 |
| 1 | 3.5 | 85.05 | 46.11 | 2.312 | 45.62 | 3.068 | 16.6 | 13.599 | 194.4 |
| 1 | 3.6 | 88.73 | 46.09 | 2.366 | 45.55 | 3.077 | 16.71 | 13.246 | 187.7 |
| 1 | 3.7 | 92.43 | 46.06 | 2.419 | 45.5 | 3.087 | 16.82 | 12.923 | 181.5 |
| 1 | 3.8 | 96.14 | 46.04 | 2.473 | 45.44 | 3.096 | 16.93 | 12.629 | 175.7 |
| 1 | 3.9 | 99.86 | 46.02 | 2.526 | 45.39 | 3.105 | 17.03 | 12.359 | 170.4 |
| 1 | 4 | 103.59 | 45.99 | 2.579 | 45.33 | 3.114 | 17.14 | 12.112 | 165.4 |
| 1 | 4.1 | 107.34 | 45.97 | 2.632 | 45.28 | 3.123 | 17.24 | 11.884 | 160.7 |
| 1 | 4.2 | 111.09 | 45.95 | 2.686 | 45.23 | 3.132 | 17.34 | 11.675 | 156.3 |
| 1 | 4.3 | 114.85 | 45.92 | 2.738 | 45.18 | 3.141 | 17.44 | 11.482 | 152.1 |
| 1 | 4.4 | 118.63 | 45.9 | 2.791 | 45.13 | 3.15 | 17.53 | 11.305 | 148.2 |
| 1 | 4.5 | 122.41 | 45.87 | 2.844 | 45.08 | 3.159 | 17.63 | 11.141 | 144.6 |
| 1 | 4.6 | 126.21 | 45.85 | 2.897 | 45.03 | 3.167 | 17.73 | 10.99 | 141.1 |

… (25 more rows in the original file)

**Sheet: Tanks**

| Tank | Sounding, in | Gallons | Weight, LT | VCG, ft | LCG, ft | TCG, ft (+S) | Slack FSM, ft-LT |
|---|---|---|---|---|---|---|---|
| FO-P | 0 | 0 | 0 | 2.25 | 62 | -5.2 | 0.51 |
| FO-P | 3 | 29.3 | 0.093 | 2.38 | 62 | -5.2 | 0.51 |
| FO-P | 6 | 58.6 | 0.186 | 2.5 | 62 | -5.2 | 0.51 |
| FO-P | 9 | 88 | 0.279 | 2.62 | 62 | -5.2 | 0.51 |
| FO-P | 12 | 117.3 | 0.372 | 2.75 | 62 | -5.2 | 0.51 |
| FO-P | 15 | 146.6 | 0.465 | 2.88 | 62 | -5.2 | 0.51 |
| FO-P | 18 | 175.9 | 0.558 | 3 | 62 | -5.2 | 0.51 |
| FO-P | 21 | 205.3 | 0.651 | 3.12 | 62 | -5.2 | 0.51 |
| FO-P | 24 | 234.6 | 0.744 | 3.25 | 62 | -5.2 | 0.51 |
| FO-P | 27 | 263.9 | 0.837 | 3.38 | 62 | -5.2 | 0.51 |
| FO-P | 30 | 293.2 | 0.929 | 3.5 | 62 | -5.2 | 0.51 |
| FO-P | 31.72 | 310 | 0.983 | 3.57 | 62 | -5.2 | 0.51 |
| FO-S | 0 | 0 | 0 | 2.25 | 62 | 5.2 | 0.51 |
| FO-S | 3 | 29.3 | 0.093 | 2.38 | 62 | 5.2 | 0.51 |
| FO-S | 6 | 58.6 | 0.186 | 2.5 | 62 | 5.2 | 0.51 |
| FO-S | 9 | 88 | 0.279 | 2.62 | 62 | 5.2 | 0.51 |
| FO-S | 12 | 117.3 | 0.372 | 2.75 | 62 | 5.2 | 0.51 |
| FO-S | 15 | 146.6 | 0.465 | 2.88 | 62 | 5.2 | 0.51 |
| FO-S | 18 | 175.9 | 0.558 | 3 | 62 | 5.2 | 0.51 |
| FO-S | 21 | 205.3 | 0.651 | 3.12 | 62 | 5.2 | 0.51 |
| FO-S | 24 | 234.6 | 0.744 | 3.25 | 62 | 5.2 | 0.51 |
| FO-S | 27 | 263.9 | 0.837 | 3.38 | 62 | 5.2 | 0.51 |
| FO-S | 30 | 293.2 | 0.929 | 3.5 | 62 | 5.2 | 0.51 |
| FO-S | 31.72 | 310 | 0.983 | 3.57 | 62 | 5.2 | 0.51 |
| PW-C | 0 | 0 | 0 | 1.35 | 50.5 | 0 | 1.93 |
| PW-C | 3 | 50.4 | 0.188 | 1.48 | 50.5 | 0 | 1.93 |
| PW-C | 6 | 100.8 | 0.375 | 1.6 | 50.5 | 0 | 1.93 |
| PW-C | 9 | 151.2 | 0.563 | 1.73 | 50.5 | 0 | 1.93 |
| PW-C | 12 | 201.6 | 0.751 | 1.85 | 50.5 | 0 | 1.93 |
| PW-C | 15 | 252 | 0.938 | 1.98 | 50.5 | 0 | 1.93 |
| PW-C | 18 | 302.4 | 1.126 | 2.1 | 50.5 | 0 | 1.93 |
| PW-C | 21 | 352.8 | 1.314 | 2.23 | 50.5 | 0 | 1.93 |
| PW-C | 23.81 | 400 | 1.489 | 2.34 | 50.5 | 0 | 1.93 |
| SEW-C | 0 | 0 | 0 | 1.35 | 35 | 0 | 3.07 |
| SEW-C | 3 | 66 | 0.25 | 1.48 | 35 | 0 | 3.07 |
| SEW-C | 6 | 132 | 0.501 | 1.6 | 35 | 0 | 3.07 |
| SEW-C | 9 | 197.9 | 0.751 | 1.73 | 35 | 0 | 3.07 |
| SEW-C | 12 | 263.9 | 1.001 | 1.85 | 35 | 0 | 3.07 |
| SEW-C | 15 | 329.9 | 1.252 | 1.98 | 35 | 0 | 3.07 |
| SEW-C | 18 | 395.9 | 1.502 | 2.1 | 35 | 0 | 3.07 |
| SEW-C | 21 | 461.8 | 1.753 | 2.23 | 35 | 0 | 3.07 |
| SEW-C | 22.73 | 499.9 | 1.897 | 2.3 | 35 | 0 | 3.07 |

**Sheet: Damage KG limit**

| Displ, LT FW | Max KG, ft (incl. free surface) |
|---|---|
| 90 | 8.86 |
| 95 | 8.79 |
| 100 | 8.72 |
| 105 | 8.655 |
| 110 | 8.595 |
| 115 | 8.54 |
| 120 | 8.49 |

## Incl\_Test\_Record\_Havasu\_Heron\_2026-01-08.xlsx

[Open the file](inputs/Incl_Test_Record_Havasu_Heron_2026-01-08.xlsx) · Excel workbook, 13 KB

**Sheet: 1 General**

| INCLINING TEST RECORD - GENERAL |   |
|---|---|
| M/V HAVASU HERON    Incl. test 08 Jan 2026    Form BCBW-31 rev 4 |   |
| Item | Entry |
| Vessel | M/V HAVASU HERON, hull 214, O.N. 1208846 |
| Owner | Ocotillo Range Resorts &amp; Attractions, Inc., Phoenix, AZ |
| Location | Bridgewater Channel Boat Works, Slip 3, Lake Havasu City, AZ |
| Date / time on site | Thu 08 Jan 2026, 0715 to 1115 |
| Test conductor | Nathan Novak, BCBW |
| Pendulum readers | L. Hansen (P1, Ocotillo Range Fleet Eng.), yard hands (P2, P3) |
| USCG attendance | Marine inspector from MSD on site, witnessed all readings |
| Wind | Calm to 3 mph, on the bow |
| Water | Calm. Depth 13 ft at slip. 53 deg F, hydrometer 1.000 fwd and aft |
| Moorings | Single bow and stern line, slack for every reading. Shore cable slack, gangway off |
| Bilges and voids | Opened and dry, all compartments, 0740 |
| Machinery | Shut down. Engines, gears, coolers and lube systems at normal operating level (part of light ship) |
| Initial list | 0.2 deg to stbd by P2, not corrected |
| Test weights | A to D weighed on BCBW scale 07 Jan 2026, certs on file |
| Axes used on this form | LCG in ft aft of station 0 (FP). VCG in ft above baseline. Same as drawing HH-101 |
| Refit status | Canopy, wheelhouse, forward curtains, engines and generator all installed. Items still off the boat are on sheet 6 |

**Sheet: 2 Freeboards**

| FREEBOARDS BEFORE FIRST MOVE, 0905 |   |   |   |   |   |
|---|---|---|---|---|---|
| M/V HAVASU HERON    Incl. test 08 Jan 2026    Form BCBW-31 rev 4 |   |   |   |   |   |
| Station, ft aft of FP | Half-breadth at deck edge, ft | Deck edge above baseline, ft (from HH-101) | Freeboard PORT | Freeboard STBD | Remarks |
| 5 | 6.2 | 8.18 | 4'-8 1/8" | 4'-7 3/4" |   |
| 22 | 9.54 | 7.34 | 3'-8 1/4" | 3'-7 5/8" |   |
| 41 | 9.75 | 7 | 3'-2" | 3'-1 3/8" |   |
| 60 | 9.75 | 7 | 2'-11 7/8" | 2'-11" |   |
| 80 | 9.24 | 7 | 2'-9 1/2" | 2'-8 5/8" |   |
| Measured with steel tape from deck edge to water, stilling tube used. All weights in start position, crew at test stations. |   |   |   |   |   |

**Sheet: 3 Pendulums**

| PENDULUM DETAILS |   |   |   |   |
|---|---|---|---|---|
| M/V HAVASU HERON    Incl. test 08 Jan 2026    Form BCBW-31 rev 4 |   |   |   |   |
| No. | Location | Length, pivot to batten, in | Batten mark at first reading, in (nominal) | Damping |
| P1 | Main deck, saloon fwd, Sta. x = 22 ft | 87.25 | 14 | Oil trough, finned bob |
| P2 | Main deck, saloon, x = 45 ft | 88.5 | 12 | Oil trough, finned bob |
| P3 | Upper deck aft, x = 67 ft | 84.75 | 12 | Oil trough, finned bob |
| Battens laid athwartships, scale reading increases to PORT. Read to 0.02 in, mean of swing. |   |   |   |   |

**Sheet: 4 Moves**

| WEIGHT MOVES AND PENDULUM READINGS |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| M/V HAVASU HERON    Incl. test 08 Jan 2026    Form BCBW-31 rev 4 |   |   |   |   |   |   |   |   |
| Move | Weight moved | From, ft off CL | To, ft off CL | P1 reading, in | P2 reading, in | P3 reading, in | Time | Remarks |
| 0 | - | - | - | 13.98 | 12 | 12 | 0931 | Start position |
| 1 | A | 7.50 S | 7.25 P | 15.46 | 13.5 | 13.4 | 0938 |   |
| 2 | B | 7.50 S | 7.25 P | 16.9 | 14.94 | 14.82 | 0946 |   |
| 3 | A | 7.25 P | 7.50 S | 15.44 | 13.48 | 13.4 | 0953 |   |
| 4 | B | 7.25 P | 7.50 S | 14 | 12 | 12.02 | 1001 | Returns to zero within 1/32 on all three |
| 5 | C | 7.50 P | 7.25 S | 12.54 | 10.52 | 10.58 | 1010 |   |
| 6 | D | 7.50 P | 7.25 S | 11.1 | 9.06 | 9.22 | 1024 | Wake from sheriff's boat; waited 4 min to settle, P3 re-read |
| 7 | C | 7.25 S | 7.50 P | 12.54 | 10.56 | 10.58 | 1032 |   |
| 8 | D | 7.25 S | 7.50 P | 14.02 | 12.04 | 12 | 1040 | Final zero |
| Wt | Weight, lb | Start, ft off CL |   |   |   |   |   |   |
| A | 1152 | 7.50 S |   |   |   |   |   |   |
| B | 1148 | 7.50 S |   |   |   |   |   |   |
| C | 1155 | 7.50 P |   |   |   |   |   |   |
| D | 1149 | 7.50 P |   |   |   |   |   |   |
| Weights moved athwartships only. Moved positions stop at 7.25 ft (edge of deck plate). |   |   |   |   |   |   |   |   |

**Sheet: 5 Tanks**

| TANKS AT TIME OF TEST |   |   |   |   |
|---|---|---|---|---|
| M/V HAVASU HERON    Incl. test 08 Jan 2026    Form BCBW-31 rev 4 |   |   |   |   |
| Tank | Contents | Sounding, in | Gallons | Remarks |
| FO-P | Diesel | 13.5 | see tank table | Slack |
| FO-S | Diesel | 13.25 | see tank table | Slack. Crossover shut |
| PW-C | Potable water | Full | 400 | Pressed up to vent, no free surface |
| SEW-C | Sewage | 0 | 0 | Pumped, flushed and opened 07 Jan |

**Sheet: 6 Off-On-Relocate**

| WEIGHT SURVEY AT TIME OF TEST |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| M/V HAVASU HERON    Incl. test 08 Jan 2026    Form BCBW-31 rev 4 |   |   |   |   |   |   |
| TO COME OFF (aboard at test, not part of light ship) |   |   |   |   |   |   |
| Ref | Item | Weight, lb | LCG, ft | VCG, ft |   |   |
| T-1 | Test weight A (steel ingot bundle), in start position | 1152 | 40 | 7.9 |   |   |
| T-2 | Test weight B, in start position | 1148 | 44 | 7.9 |   |   |
| T-3 | Test weight C, in start position | 1155 | 40 | 7.9 |   |   |
| T-4 | Test weight D, in start position | 1149 | 44 | 7.9 |   |   |
| D-1 | N. Novak, test conductor, main deck | 205 | 48 | 10.2 |   |   |
| D-2 | L. Hansen, pendulum 1 | 150 | 22 | 10.2 |   |   |
| D-3 | Yard hand, pendulum 2 | 190 | 45 | 10.2 |   |   |
| D-4 | Yard hand, pendulum 3, upper deck | 175 | 67 | 18 |   |   |
| D-5 | Weight crew, 2 men, main deck CL | 410 | 42 | 10.2 |   |   |
| D-6 | Pendulums, battens, oil troughs (3 sets) | 135 | 46 | 10 |   |   |
| D-7 | Pallet jack and steel deck plates | 465 | 42 | 7.6 |   |   |
| D-8 | Scaffold frames and planks, upper deck aft | 690 | 71 | 16.4 |   |   |
| D-9 | Contractor tool chests (2), upper deck | 380 | 30 | 16.1 |   |   |
| D-10 | Paint and sealant, saloon aft | 240 | 68 | 8.1 |   |   |
| D-11 | Shore cable and 2 portable heaters | 165 | 73 | 8.3 |   |   |
| TO GO ON (part of light ship, not aboard at test) |   |   |   |   |   |   |
| Ref | Item | Weight, lb | LCG, ft | VCG, ft |   |   |
| A-1 | Upper deck bench seats, 12 ea. (on dock) | 852 | 54 | 16.1 |   |   |
| A-2 | Upper bar top, back bar and undercounter coolers | 615 | 25.5 | 16.8 |   |   |
| A-3 | Saloon tables and chairs (in container ashore) | 1385 | 38 | 8.6 |   |   |
| A-4 | Life jackets, 165 adult + 17 child, in upper deck lockers | 348 | 60 | 15.6 |   |   |
| A-5 | Inflatable buoyant apparatus, 2 ea. w/ cradles (out for service) | 510 | 20 | 23.9 |   |   |
| A-6 | Side curtains, aft four bays (back-ordered) | 184 | 69 | 20 |   |   |
| A-7 | Portable extinguishers and fire locker gear | 128 | 47 | 9.5 |   |   |
| A-8 | Sound system and upper deck speakers | 96 | 48 | 21.3 |   |   |
| TO BE RELOCATED (part of light ship, aboard but not in final position) |   |   |   |   |   |   |
| Ref | Item | Weight, lb | LCG at test, ft | VCG at test, ft | Final LCG, ft | Final VCG, ft |
| R-1 | Anchor and 60 ft chain, lashed on aft deck | 312 | 79 | 7.6 | -1 | 9.4 |
| R-2 | Portable gangway | 224 | 50 | 15.2 | 75 | 8.1 |
| Tank liquids are on sheet 5 and are not repeated here. Walk-through done by N. Novak and L. Hansen, 0800 to 0850. |   |   |   |   |   |   |

## RE\_Heron\_operating\_loads.eml

[Open the file](inputs/RE_Heron_operating_loads.eml) · email, 1 KB

```
From: Raul Medina <raul.medina@ocotillorange.com>
To: Marilyn Sorensen <marilyn.sorensen@ocotillorange.com>
Cc: Cheyenne Jones <cheyenne.jones@ocotillorange.com>, William Kaplan <william.kaplan@ocotillorange.com>
Date: Tue, 13 Jan 2026 16:42:08 -0700
Subject: RE: Heron operating loads for the stability calc

Marilyn,

Here's how we run her, same for the lunch and sunset trips:

- Crew of 5. Captain and one deckhand in the wheelhouse (figure Fr 9 1/2). The other three work the main deck, call it Fr 22.
- Upper bar stock, ice and kegs when we leave the dock: 650 lb, right at the bar.
- Galley food, linens and supplies: 800 lb, all in the galley on the main deck.
- Fuel both sides, water and sewage as in the tank book. We top off fuel and water in the morning and pump out every night.

Nobody sits on the bow. It's chained off underway.

Curtains stay down a lot in February and March because of the wind, so please count them down.

Cheyenne's number is 85 upstairs and 64 down for the sunset trip. Today's sign says 60 up.

Raul Medina
Marine Operations Manager, Lake Havasu
Ocotillo Range Resorts & Attractions

> On Mon, 12 Jan 2026 at 10:15, Marilyn Sorensen wrote:
> Raul, can you send me crew count and where they stand, plus stores and bar stock
> in pounds? Need it for the new loading conditions.
```

## TM-0814-03\_Rev3\_Stability\_Booklet\_Extract.pdf

[Open the file](inputs/TM-0814-03_Rev3_Stability_Booklet_Extract.pdf) · PDF, 15 KB

```
--- page 1 of 5 ---
Tidewell & Marsh Naval Architects, San Diego, CA    TM-0814-03 Rev 3    Hull 214, M/V HAVASU HERON
Page 1
TRIM AND STABILITY BOOKLET, EXTRACT
M/V HAVASU HERON, Hull 214, O.N. 1208846
Document TM-0814-03, Rev 3, 24 October 2025
Prepared by: Marisol Reynolds, P.E., Tidewell & Marsh Naval Architects
Rev
Date
Change
0
09 Jun 2008
Issued with stability letter, as built
1
14 Mar 2014
Sewage tank added to tank tables
2
02 Dec 2019
Tank tables re-sounded
3
24 Oct 2025
Damage KG limit re-run at 185 lb per person, 149 passengers, for canopy refit
1. Particulars
Item
Value
Type
Twin screw steel passenger vessel, aluminum house, two passenger decks
Length between perpendiculars
82.0 ft (Sta 0 at FP, Fr 41 at AP)
Length overall
87.0 ft
Beam, molded, at deck
19.5 ft
Depth, molded, at midships
7.0 ft
Design draft
4.0 ft
Route (COI)
Lakes, Bays and Sounds: Lake Havasu. Protected waters
Persons (COI, 2008)
149 passengers, not more than 60 on the upper deck; 5 crew
Tonnage
Under 100 GRT
2. Conventions
LCG, LCB and LCF are in feet aft of the FP. VCG, KB and KM are in feet above the molded baseline, which is the
underside of keel at midships. Drafts are from baseline at midships (41.0 ft aft of FP). Trim is the difference in draft
over 82.0 ft, positive by the stern. Displacement is in long tons (2,240 lb) in fresh water at 35.9 cu ft per long ton. Shell
plating and appendages are included in the volumes. No hog or sag is applied.
3. Light ship of record (inclined 21 May 2008)
Weight, LT
LCG, ft
VCG, ft
Light ship 2008
86.90
45.60
7.62
The 2008 light ship and the 2008 intact loading conditions (160 lb per person) are superseded by the 2025-26 refit
and are given for reference.
4. Damage stability: maximum KG
Limit for one-compartment flooding at 149 passengers and 5 crew at 185 lb. Run with 90 passengers on the upper
deck, which envelopes all lower numbers. Hull and bulkheads are unchanged by the refit. Enter with total
displacement. The vertical center of gravity of the loaded vessel, including free surface correction, shall not exceed
the tabulated value. Interpolate linearly. This curve covers damage only. Intact criteria are to be checked separately.
Displacement, LT FW
90
95
100
105
110
115
120
Maximum KG, ft
8.860
8.790
8.720
8.655
8.595
8.540
8.490

--- page 2 of 5 ---
Tidewell & Marsh Naval Architects, San Diego, CA    TM-0814-03 Rev 3    Hull 214, M/V HAVASU HERON
Page 2
5.1 Hydrostatics, level trim
Draft
mid, ft
Displ
LT
LCB
ft
KB
ft
LCF
ft
TPI
LT/in
MT1
ft-LT/in
KMT
ft
KML
ft
3.0
64.68
43.21
1.989
45.59
3.037
16.38
16.416
251.2
3.1
68.33
43.33
2.046
45.53
3.047
16.50
15.782
239.6
3.2
71.99
43.44
2.102
45.46
3.056
16.61
15.214
229.1
3.3
75.66
43.54
2.158
45.41
3.066
16.72
14.705
219.6
3.4
79.35
43.63
2.213
45.35
3.075
16.83
14.246
210.9
3.5
83.04
43.70
2.268
45.29
3.084
16.93
13.831
202.9
3.6
86.75
43.77
2.323
45.24
3.093
17.03
13.455
195.5
3.7
90.47
43.83
2.377
45.19
3.102
17.13
13.113
188.7
3.8
94.19
43.88
2.432
45.14
3.111
17.23
12.801
182.5
3.9
97.93
43.93
2.486
45.09
3.120
17.33
12.516
176.6
4.0
101.68
43.97
2.540
45.04
3.129
17.43
12.256
171.2
4.1
105.44
44.01
2.594
44.99
3.138
17.53
12.016
166.2
4.2
109.21
44.04
2.647
44.94
3.147
17.63
11.797
161.5
4.3
112.99
44.07
2.701
44.89
3.155
17.73
11.595
157.1
4.4
116.79
44.09
2.755
44.84
3.164
17.82
11.409
152.9
4.5
120.59
44.12
2.808
44.79
3.173
17.92
11.238
149.1
4.6
124.40
44.14
2.861
44.74
3.182
18.03
11.080
145.5
4.7
128.23
44.15
2.915
44.69
3.191
18.13
10.934
142.0
4.8
132.06
44.17
2.968
44.64
3.201
18.23
10.799
138.8
4.9
135.91
44.18
3.021
44.59
3.210
18.34
10.675
135.8
5.0
139.76
44.19
3.075
44.53
3.219
18.45
10.560
133.0
5.2 Hydrostatics, trim 0.5 ft by the stern
Draft
mid, ft
Displ
LT
LCB
ft
KB
ft
LCF
ft
TPI
LT/in
MT1
ft-LT/in
KMT
ft
KML
ft
3.0
65.71
44.73
2.010
45.78
3.027
16.18
16.201
244.2
3.1
69.35
44.79
2.066
45.70
3.037
16.31
15.594
233.4
3.2
73.00
44.83
2.121
45.64
3.047
16.43
15.048
223.6
3.3
76.67
44.87
2.177
45.57
3.057
16.55
14.557
214.6
3.4
80.34
44.90
2.232
45.51
3.067
16.66
14.114
206.3
3.5
84.03
44.92
2.286
45.45
3.076
16.77
13.712
198.7
3.6
87.72
44.94
2.341
45.39
3.086
16.88
13.347
191.7
3.7
91.43
44.96
2.395
45.34
3.095
16.98
13.015
185.2
3.8
95.15
44.98
2.449
45.29
3.104
17.09
12.712
179.1
3.9
98.88
44.99
2.503
45.24
3.113
17.19
12.435
173.5
4.0
102.62
44.99
2.556
45.19
3.122
17.29
12.180
168.3
4.1
106.37
45.00
2.610
45.14
3.130
17.38
11.947
163.4
4.2
110.14
45.00
2.663
45.09
3.139
17.48
11.733
158.9
4.3
113.91
45.01
2.717
45.04
3.148
17.58
11.536
154.6
4.4
117.69
45.01
2.770
44.99
3.157
17.68
11.354
150.6
4.5
121.48
45.00
2.823
44.94
3.166
17.78
11.187
146.8
4.6
125.29
45.00
2.876
44.89
3.175
17.88
11.032
143.3
4.7
129.10
45.00
2.930
44.84
3.184
17.98
10.890
139.9
4.8
132.93
44.99
2.983
44.79
3.193
18.08
10.758
136.8
4.9
136.77
44.99
3.036
44.74
3.202
18.18
10.636
133.8
5.0
140.61
44.98
3.089
44.69
3.211
18.28
10.523
131.0

--- page 3 of 5 ---
Tidewell & Marsh Naval Architects, San Diego, CA    TM-0814-03 Rev 3    Hull 214, M/V HAVASU HERON
Page 3
5.3 Hydrostatics, trim 1.0 ft by the stern
Draft
mid, ft
Displ
LT
LCB
ft
KB
ft
LCF
ft
TPI
LT/in
MT1
ft-LT/in
KMT
ft
KML
ft
3.0
66.79
46.19
2.040
45.99
3.014
15.95
15.988
237.0
3.1
70.42
46.18
2.095
45.90
3.026
16.09
15.409
227.0
3.2
74.06
46.17
2.149
45.82
3.037
16.23
14.887
217.8
3.3
77.71
46.15
2.204
45.75
3.048
16.36
14.415
209.4
3.4
81.37
46.13
2.258
45.68
3.058
16.48
13.987
201.6
3.5
85.05
46.11
2.312
45.62
3.068
16.60
13.599
194.4
3.6
88.73
46.09
2.366
45.55
3.077
16.71
13.246
187.7
3.7
92.43
46.06
2.419
45.50
3.087
16.82
12.923
181.5
3.8
96.14
46.04
2.473
45.44
3.096
16.93
12.629
175.7
3.9
99.86
46.02
2.526
45.39
3.105
17.03
12.359
170.4
4.0
103.59
45.99
2.579
45.33
3.114
17.14
12.112
165.4
4.1
107.34
45.97
2.632
45.28
3.123
17.24
11.884
160.7
4.2
111.09
45.95
2.686
45.23
3.132
17.34
11.675
156.3
4.3
114.85
45.92
2.738
45.18
3.141
17.44
11.482
152.1
4.4
118.63
45.90
2.791
45.13
3.150
17.53
11.305
148.2
4.5
122.41
45.87
2.844
45.08
3.159
17.63
11.141
144.6
4.6
126.21
45.85
2.897
45.03
3.167
17.73
10.990
141.1
4.7
130.01
45.82
2.950
44.99
3.176
17.83
10.850
137.9
4.8
133.83
45.80
3.002
44.94
3.185
17.93
10.721
134.8
4.9
137.66
45.77
3.055
44.89
3.194
18.03
10.602
131.9
5.0
141.50
45.75
3.108
44.84
3.203
18.13
10.492
129.2
5.4 Hydrostatics, trim 1.5 ft by the stern
Draft
mid, ft
Displ
LT
LCB
ft
KB
ft
LCF
ft
TPI
LT/in
MT1
ft-LT/in
KMT
ft
KML
ft
3.0
67.92
47.59
2.078
46.22
3.000
15.69
15.774
229.4
3.1
71.53
47.52
2.132
46.12
3.013
15.85
15.224
220.2
3.2
75.15
47.45
2.185
46.03
3.025
16.00
14.727
211.7
3.3
78.79
47.38
2.239
45.94
3.037
16.15
14.275
203.9
3.4
82.44
47.32
2.292
45.86
3.048
16.28
13.865
196.7
3.5
86.10
47.25
2.345
45.79
3.058
16.41
13.491
189.9
3.6
89.78
47.19
2.398
45.72
3.068
16.53
13.150
183.6
3.7
93.46
47.13
2.451
45.66
3.078
16.65
12.837
177.7
3.8
97.16
47.08
2.503
45.60
3.088
16.76
12.551
172.3
3.9
100.87
47.02
2.556
45.54
3.097
16.87
12.289
167.1
4.0
104.60
46.97
2.609
45.49
3.107
16.98
12.048
162.3
4.1
108.33
46.91
2.661
45.43
3.116
17.08
11.827
157.8
4.2
112.07
46.86
2.713
45.38
3.125
17.19
11.623
153.6
4.3
115.83
46.82
2.766
45.33
3.134
17.29
11.435
149.6
4.4
119.60
46.77
2.818
45.28
3.143
17.39
11.261
145.9
4.5
123.37
46.72
2.871
45.23
3.151
17.49
11.101
142.4
4.6
127.16
46.68
2.923
45.18
3.160
17.59
10.953
139.0
4.7
130.96
46.63
2.975
45.13
3.169
17.68
10.816
135.9
4.8
134.76
46.59
3.027
45.08
3.178
17.78
10.690
132.9
4.9
138.58
46.55
3.080
45.03
3.187
17.88
10.573
130.0
5.0
142.41
46.50
3.132
44.98
3.196
17.98
10.465
127.4

--- page 4 of 5 ---
Tidewell & Marsh Naval Architects, San Diego, CA    TM-0814-03 Rev 3    Hull 214, M/V HAVASU HERON
Page 4
6. Tank tables
FO-P Fuel oil, port. LCG 62.0 ft, TCG 5.2 ft P. Free surface moment when slack 0.51 ft-LT. Diesel at 7.10 lb/gal.
Sounding, in
Gallons
Weight, LT
VCG, ft
0
0.0
0.000
2.25
3
29.3
0.093
2.38
6
58.6
0.186
2.50
9
88.0
0.279
2.62
12
117.3
0.372
2.75
15
146.6
0.465
2.88
18
175.9
0.558
3.00
21
205.3
0.651
3.12
24
234.6
0.744
3.25
27
263.9
0.837
3.38
30
293.2
0.929
3.50
31.72
310.0
0.983
3.57
FO-S Fuel oil, starboard. LCG 62.0 ft, TCG 5.2 ft S. Free surface moment when slack 0.51 ft-LT. Diesel at 7.10 lb/gal.
Sounding, in
Gallons
Weight, LT
VCG, ft
0
0.0
0.000
2.25
3
29.3
0.093
2.38
6
58.6
0.186
2.50
9
88.0
0.279
2.62
12
117.3
0.372
2.75
15
146.6
0.465
2.88
18
175.9
0.558
3.00
21
205.3
0.651
3.12
24
234.6
0.744
3.25
27
263.9
0.837
3.38
30
293.2
0.929
3.50
31.72
310.0
0.983
3.57
PW-C Potable water, centerline. LCG 50.5 ft. Free surface moment when slack 1.93 ft-LT. 8.34 lb/gal.
Sounding, in
Gallons
Weight, LT
VCG, ft
0
0.0
0.000
1.35
3
50.4
0.188
1.48
6
100.8
0.375
1.60
9
151.2
0.563
1.73
12
201.6
0.751
1.85
15
252.0
0.938
1.98
18
302.4
1.126
2.10
21
352.8
1.314
2.23
23.81
400.0
1.489
2.34

--- page 5 of 5 ---
Tidewell & Marsh Naval Architects, San Diego, CA    TM-0814-03 Rev 3    Hull 214, M/V HAVASU HERON
Page 5
SEW-C Sewage holding, centerline. LCG 35.0 ft. Free surface moment when slack 3.07 ft-LT. 8.50 lb/gal.
Sounding, in
Gallons
Weight, LT
VCG, ft
0
0.0
0.000
1.35
3
66.0
0.250
1.48
6
132.0
0.501
1.60
9
197.9
0.751
1.73
12
263.9
1.001
1.85
15
329.9
1.252
1.98
18
395.9
1.502
2.10
21
461.8
1.753
2.23
22.73
499.9
1.897
2.30
```
