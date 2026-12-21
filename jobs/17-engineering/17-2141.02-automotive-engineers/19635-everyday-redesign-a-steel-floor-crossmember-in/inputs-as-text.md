# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 41-2207\_RevD\_crossmember\_steel.dxf

[Open the file](inputs/41-2207_RevD_crossmember_steel.dxf) · CAD drawing (DXF), 88 KB

```
Drawing with 79 objects on the layers 0, Defpoints, OBJECT, HIDDEN, CENTER, DIM, TEXT, BORDER, TITLE, PHANTOM, HATCH, VPORT
Text in the drawing:
```

## 41-2207\_RevD\_crossmember\_steel.pdf

[Open the file](inputs/41-2207_RevD_crossmember_steel.pdf) · PDF, 290 KB

1 drawn or scanned page (290 KB).

## 41-9014\_RevB\_floor\_mount\_section.pdf

[Open the file](inputs/41-9014_RevB_floor_mount_section.pdf) · PDF, 314 KB

1 drawn or scanned page (314 KB).

## CM-28\_floor\_layout\_and\_loads.xlsx

[Open the file](inputs/CM-28_floor_layout_and_loads.xlsx) · Excel workbook, 9 KB

**Sheet: Layout**

| CM-28 floor layout, body order 2270 (Gallatin Valley Transit bid) |   |   |   |   |   |
|---|---|---|---|---|---|
| Stations in inches aft of front sill face. A. Kowalski 08/11/2026 |   |   |   |   |   |
| Sta no. | Station (in) | Part no. | Description | Tributary length (in) | Remarks |
| 0 | 0 | 41-2201 | Front sill | 10 | Bolts to cab bulkhead |
| 1 | 20 | 41-2210 | Stepwell crossmember, RH cut | 20 | Stays steel |
| 2 | 40 | 41-2207 | Standard crossmember | 20 |   |
| 3 | 60 | 41-2207 | Standard crossmember | 20 |   |
| 4 | 80 | 41-2207 | Standard crossmember | 20 |   |
| 5 | 100 | 41-2207 | Standard crossmember | 20 |   |
| 6 | 120 | 41-2207 | Standard crossmember | 21.5 |   |
| 7 | 143 | 41-2207 | Standard crossmember | 23 | Fwd of wheelhouse |
| 8 | 166 | 41-2209 | Wheelhouse crossmember | 23 | Stays steel |
| 9 | 189 | 41-2209 | Wheelhouse crossmember | 23 | Stays steel |
| 10 | 212 | 41-2207 | Standard crossmember | 21.5 | Aft of wheelhouse |
| 11 | 232 | 41-2207 | Standard crossmember | 20 |   |
| 12 | 252 | 41-2207 | Standard crossmember | 20 |   |
| 13 | 272 | 41-2207 | Standard crossmember | 20 |   |
| 14 | 292 | 41-2207 | Standard crossmember | 20 |   |
| 15 | 312 | 41-2211 | Lift bay crossmember | 20 | Stays steel |
| 16 | 332 | 41-2202 | Rear sill | 10 |   |
| 41-2207 qty per body |   | 11 |   |   |   |
| One part for all 41-2207 stations, so size for the longest tributary among them. |   |   |   |   |   |

**Sheet: Loads**

| CM-28 floor loads for crossmember design (1 g, static) |   |   |   |   |   |
|---|---|---|---|---|---|
| Lateral positions are from body CL. All loads are the same left and right. |   |   |   |   |   |
| ID | Item | Value | Unit | Where it lands on the crossmember | Basis |
| D1 | Floor: 3/4 ply, vinyl, adhesive, insulation | 3.6 | lb/sq ft | Spread over full length | Weighed panel, 04/2025 |
| D2 | Crossmember self weight | by section | lb/ft | Spread over full length | Use the section picked |
| D3 | Sidewall, glass, half roof, empty parcel rack | 58 | lb/ft of body, each side | Sill, at end plate, +/-45.75 | CM-28 weight sheet rev 6 |
| L1 | Parcel rack contents | 15 | lb/ft of body, each side | Sill, at end plate, +/-45.75 | Rack placard |
| D4 | Double seat, with belts | 64 | lb per seat | Half to sill (+/-45.75), half to seat track (+/-14.50) | Seat vendor cut sheet |
| L2 | Passengers, 2 per double seat | 200 | lb each | Same split as seat | 175 lb + 25 lb carry-on |
| - | Seat row pitch (one double seat each side per row) | 31 | in |   | Floor plan FP-28-32 |
| L3 | Aisle crowd load, between seat tracks | 75 | lb/sq ft | Spread, -14.50 to +14.50 | Boarding only |
| Load cases |   |   |   |   |   |
| Case | Description | D1-D4 | L1 | L2 | L3 |
| LC1 | Full coach on the road: all seats and racks full, aisle clear | Yes | Yes | Yes | No |
| LC2 | Boarding: seats and racks empty, aisle crowded | Yes | No | No | Yes |
| Seats and passengers may be spread evenly along the body (per-row load x tributary / 31) since the seat track and sill carry between crossmembers. |   |   |   |   |   |
| Dynamic factors and allowables are in DS-014. |   |   |   |   |   |

**Sheet: Weights**

| Weights, current steel floor |   |   |   |   |
|---|---|---|---|---|
| Part no. | Description | Weight ea (lb) | Qty per body | Remarks |
| 41-2207 | Standard crossmember, steel, welded assy | 49.5 | 11 | From drawing |
| 41-2212 | Riser, formed steel, under crossmember foot | 2.6 | 22 | 2 per standard crossmember only. Other crossmembers sit on their own feet. |
| 41-2209 | Wheelhouse crossmember | 38.2 | 2 |   |
| 41-2210 | Stepwell crossmember | 44.7 | 1 |   |
| 41-2211 | Lift bay crossmember | 61.3 | 1 | Doubled tube |
| 41-2201 | Front sill | 52 | 1 |   |
| 41-2202 | Rear sill | 57.4 | 1 |   |

## DS-014\_RevC\_aluminum\_body\_structure.pdf

[Open the file](inputs/DS-014_RevC_aluminum_body_structure.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PRYOR CREEK COACH WORKS
DS-014  Rev C  02/17/2026
Aluminum Body Structure, Design Standard
Page 1
DS-014 Aluminum Body Structure
Owner: S. Burton. Approved: D. Turner. Applies to aluminum parts in the body floor, sidewall and roof frames. It
does not apply to chassis frame parts.
1. Material properties
Alloy / temper
Form
Fty (ksi)
Ftu (ksi)
Fty, welded
(ksi)
Ftu, welded
(ksi)
6061-T6
Extrusion, std shapes
35
38
15
24
6061-T6, T651
Plate, flat bar
35
42
15
24
6063-T52
Extrusion
16
22
8
17
5052-H32
Sheet
23
31
9.5
25
E = 10,000 ksi. Density = 0.098 lb/cu in. Welded values apply to all metal within 1.0 in of a weld.
2. Loads and limits
Check
Load
Limit
Strength
3.0 x 1 g static, down
Bending stress not over Fty / 1.5 and not over Ftu / 1.95.
Use net section where holes fall in a flange.
Uplift at body mounts
1.5 x 1 g static reaction, up
Bolts and flange
Stiffness, floor
crossmembers
1 g static
Sill point may not move more than 0.140 in relative to the
body mounts (side glass seals). Gross section.
Fatigue
Stress range = 1.0 x 1 g static
6.0 ksi at bolt holes (net section). 1.8 ksi at the toe of any
fillet weld.
Take the crossmember as a beam on two simple supports at the body mount centerlines, with both ends
overhanging. Do not count the plywood as part of the section.
3. Local and lateral buckling
The full limits in Section 2 may be used for 6061-T6 and 6063-T52 if all of these are met. If not, reduce per the
Aluminum Design Manual.
Element
Maximum
Flange outstand / thickness (one edge supported)
6.7
Tube flange flat width / thickness (both edges supported)
20.8
Web clear height / thickness, in bending
33
Unbraced length of compression flange / ry. Body mounts and sills count as brace points. The
plywood braces the top flange only.
60
4. Body mounts
4.1 Bolt aluminum crossmembers to the mount pad. No welds within 6.0 in of a body mount centerline.
4.2 Use at least four 3/8 in bolts per mount, balanced about the mount centerline and about the web. Bolt
straight through the bottom flange where the section allows. Hollow sections need crush sleeves.
4.3 The joint needs a pad 26-0310 or 26-0311 between the crossmember and the steel (Section 7).

--- page 2 of 2 ---
PRYOR CREEK COACH WORKS
DS-014  Rev C  02/17/2026
Aluminum Body Structure, Design Standard
Page 2
5. Holes and fasteners
Bolt
Hole dia
Washer OD
Use
1/4-20
.281
.625
Trim, brackets
5/16-18
.344
.688
Seat track to crossmember. Through bolt and lock nut. No rivet nuts in
aluminum.
3/8-16
.406
.812
Body mounts, sill joints
1/2-13
.531
1.062
Where called out
5.1 Edge distance, hole center to edge: 2 bolt diameters. 1.5 is allowed in extruded flanges. Spacing at least 3
diameters.
5.2 Washers must lie flat and clear of root fillets and weld toes.
5.3 Round holes in a web: diameter no more than half the section depth, centered within the middle two thirds of
the depth, and no closer than 4 in to a body mount centerline.
5.4 Grade 8 bolts, zinc flake coated. 3/8 in: 4,100 lb allowable tension, 2,400 lb allowable shear.
6. Welding
6.1 AWS D1.2. GMAW, ER5356 filler. Fillet leg .13 minimum, and no more than the thickness of the thinner part
on webs under .19. Allowable shear on the fillet throat 6.5 ksi.
6.2 End plates on crossmembers: 6061-T6, .25 minimum, fillet welded all around the section.
7. Isolation from steel
Part no.
Description
Weight
Use
26-0310
UHMW pad, .125 x 4.00 x 6.00, black
.10 lb
Body mounts
26-0311
UHMW pad, .250 x 4.00 x 6.00, black
.20 lb
Body mounts
26-0325
EPDM tape, .062 x 4.00, adhesive one side
.02 lb/ft
End plate to steel sill
26-0340
Nylon flanged bushing for 3/8 bolt in .406 hole
nil
Under head and nut at any steel
to aluminum joint
Wherever aluminum meets steel, one of these goes between them. Aluminum floor parts are left mill finish. Do
not e-coat.
8. Drawings
Aluminum part drawings carry the alloy, temper and ASTM spec for each item, weld standard and filler, the
isolation parts by number, finish, calculated weight and the part number replaced. Views, dimensions and
tolerances as for steel parts. Plot on the B-size border. New parts start at Rev A.
```

## Magic\_City\_Metals\_aluminum\_stock\_2026-08.xlsx

[Open the file](inputs/Magic_City_Metals_aluminum_stock_2026-08.xlsx) · Excel workbook, 9 KB

**Sheet: Aluminum**

| MAGIC CITY METALS SUPPLY   Billings, MT |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aluminum stock list for Pryor Creek Coach Works. Effective 08/03/2026. Prices good 30 days, mill finish, delivered. Saw cutting extra. |   |   |   |   |   |   |   |   |   |   |   |   |
| Dimensions in inches. d = depth, b = width or flange width, tf = flange, tw = web or wall. C shapes have sloped flanges, tf is average. |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Shape | Size | Alloy / temper | Spec | d | b | tf | tw | lb / ft | Stock length (ft) | On hand (pcs) | \$ / ft |
| IB-3-164 | I-beam, AA std | 3 x 2.5 x 1.64 | 6061-T6 | ASTM B308 | 3 | 2.5 | 0.2 | 0.13 | 1.637 | 25 | 22 | 7.61 |
| IB-3-203 | I-beam, AA std | 3 x 2.5 x 2.03 | 6061-T6 | ASTM B308 | 3 | 2.5 | 0.26 | 0.15 | 2.03 | 25 | 8 | 9.44 |
| IB-4-231 | I-beam, AA std | 4 x 3 x 2.31 | 6061-T6 | ASTM B308 | 4 | 3 | 0.23 | 0.15 | 2.311 | 25 | 46 | 10.74 |
| IB-4-279 | I-beam, AA std | 4 x 3 x 2.79 | 6061-T6 | ASTM B308 | 4 | 3 | 0.29 | 0.17 | 2.793 | 25 | 14 | 12.98 |
| IB-5-370 | I-beam, AA std | 5 x 3.5 x 3.70 | 6061-T6 | ASTM B308 | 5 | 3.5 | 0.32 | 0.19 | 3.7 | 25 | 12 | 17.2 |
| IB-6-403 | I-beam, AA std | 6 x 4 x 4.03 | 6061-T6 | ASTM B308 | 6 | 4 | 0.29 | 0.19 | 4.03 | 25 | 18 | 18.73 |
| CA-3-114 | Channel, AA std | 3 x 1.75 x 1.14 | 6061-T6 | ASTM B308 | 3 | 1.75 | 0.17 | 0.13 | 1.135 | 25 | 30 | 5.09 |
| CA-3-160 | Channel, AA std | 3 x 1.75 x 1.60 | 6061-T6 | ASTM B308 | 3 | 1.75 | 0.26 | 0.17 | 1.597 | 25 | 16 | 7.16 |
| CA-4-174 | Channel, AA std | 4 x 2 x 1.74 | 6061-T6 | ASTM B308 | 4 | 2 | 0.23 | 0.15 | 1.738 | 25 | 28 | 7.79 |
| CA-5-221 | Channel, AA std | 5 x 2.25 x 2.21 | 6061-T6 | ASTM B308 | 5 | 2.25 | 0.26 | 0.15 | 2.212 | 25 | 20 | 9.91 |
| CA-6-283 | Channel, AA std | 6 x 2.5 x 2.83 | 6061-T6 | ASTM B308 | 6 | 2.5 | 0.29 | 0.17 | 2.834 | 25 | 9 | 12.7 |
| CS-3-142 | Channel, Am. std (C) | 3 x 1.41 x 1.42 | 6061-T6 | ASTM B308 | 3 | 1.41 | 0.273 | 0.17 | 1.42 | 25 | 12 | 6.36 |
| CS-4-185 | Channel, Am. std (C) | 4 x 1.58 x 1.85 | 6061-T6 | ASTM B308 | 4 | 1.58 | 0.296 | 0.18 | 1.85 | 25 | 24 | 8.29 |
| CS-4-216 | Channel, Am. std (C) | 4 x 1.647 x 2.16 | 6061-T6 | ASTM B308 | 4 | 1.647 | 0.296 | 0.247 | 2.16 | 25 | 6 | 9.68 |
| CS-5-232 | Channel, Am. std (C) | 5 x 1.75 x 2.32 | 6061-T6 | ASTM B308 | 5 | 1.75 | 0.32 | 0.19 | 2.32 | 25 | 10 | 10.4 |
| RT-2-1-125A | Rect tube | 2 x 1 x 0.125 | 6063-T52 | ASTM B221 | 2 | 1 | 0.125 | 0.125 | 0.808 | 24 | 60 | 3.44 |
| SQ-2-2-125 | Square tube | 2 x 2 x 0.125 | 6061-T6 | ASTM B221 | 2 | 2 | 0.125 | 0.125 | 1.103 | 24 | 55 | 5.49 |
| SQ-2-2-250 | Square tube | 2 x 2 x 0.25 | 6061-T6 | ASTM B221 | 2 | 2 | 0.25 | 0.25 | 2.058 | 24 | 18 | 10.25 |
| RT-3-1.5-125A | Rect tube | 3 x 1.5 x 0.125 | 6063-T52 | ASTM B221 | 3 | 1.5 | 0.125 | 0.125 | 1.249 | 24 | 34 | 5.32 |
| RT-3-2-125 | Rect tube | 3 x 2 x 0.125 | 6061-T6 | ASTM B221 | 3 | 2 | 0.125 | 0.125 | 1.396 | 24 | 40 | 6.95 |
| RT-3-2-188 | Rect tube | 3 x 2 x 0.1875 | 6061-T6 | ASTM B221 | 3 | 2 | 0.1875 | 0.1875 | 2.04 | 24 | 26 | 10.16 |
| RT-3-2-250 | Rect tube | 3 x 2 x 0.25 | 6061-T6 | ASTM B221 | 3 | 2 | 0.25 | 0.25 | 2.646 | 24 | 12 | 13.18 |
| SQ-3-3-125 | Square tube | 3 x 3 x 0.125 | 6061-T6 | ASTM B221 | 3 | 3 | 0.125 | 0.125 | 1.69 | 24 | 22 | 8.42 |
| SQ-3-3-250 | Square tube | 3 x 3 x 0.25 | 6061-T6 | ASTM B221 | 3 | 3 | 0.25 | 0.25 | 3.234 | 24 | 14 | 16.11 |
| RT-4-1.75-125A | Rect tube | 4 x 1.75 x 0.125 | 6063-T52 | ASTM B221 | 4 | 1.75 | 0.125 | 0.125 | 1.617 | 24 | 31 | 6.89 |
| RT-4-2-125 | Rect tube | 4 x 2 x 0.125 | 6061-T6 | ASTM B221 | 4 | 2 | 0.125 | 0.125 | 1.69 | 24 | 38 | 8.42 |
| RT-4-2-188 | Rect tube | 4 x 2 x 0.1875 | 6061-T6 | ASTM B221 | 4 | 2 | 0.1875 | 0.1875 | 2.481 | 24 | 20 | 12.36 |
| RT-4-2-250 | Rect tube | 4 x 2 x 0.25 | 6061-T6 | ASTM B221 | 4 | 2 | 0.25 | 0.25 | 3.234 | 24 | 15 | 16.11 |
| RT-4-3-188 | Rect tube | 4 x 3 x 0.1875 | 6061-T6 | ASTM B221 | 4 | 3 | 0.1875 | 0.1875 | 2.922 | 24 | 9 | 14.55 |
| SQ-4-4-250 | Square tube | 4 x 4 x 0.25 | 6061-T6 | ASTM B221 | 4 | 4 | 0.25 | 0.25 | 4.41 | 24 | 11 | 21.96 |
| RT-5-2-125A | Rect tube | 5 x 2 x 0.125 | 6063-T52 | ASTM B221 | 5 | 2 | 0.125 | 0.125 | 1.984 | 24 | 16 | 8.45 |
| RT-6-2-188 | Rect tube | 6 x 2 x 0.1875 | 6061-T6 | ASTM B221 | 6 | 2 | 0.1875 | 0.1875 | 3.363 | 24 | 10 | 16.75 |
| LA-1.5-1.5-125 | Angle | 1.5 x 1.5 x 0.125 | 6061-T6 | ASTM B308 | 1.5 | 1.5 |   | 0.125 | 0.423 | 25 | 40 | 1.67 |
| LA-2-2-188 | Angle | 2 x 2 x 0.1875 | 6061-T6 | ASTM B308 | 2 | 2 |   | 0.1875 | 0.841 | 25 | 36 | 3.32 |
| LA-2-2-250 | Angle | 2 x 2 x 0.25 | 6061-T6 | ASTM B308 | 2 | 2 |   | 0.25 | 1.103 | 25 | 24 | 4.35 |
| LA-3-2-250 | Angle | 3 x 2 x 0.25 | 6061-T6 | ASTM B308 | 3 | 2 |   | 0.25 | 1.396 | 25 | 17 | 5.5 |
| LA-3-3-250 | Angle | 3 x 3 x 0.25 | 6061-T6 | ASTM B308 | 3 | 3 |   | 0.25 | 1.69 | 25 | 21 | 6.66 |
| LA-3-3-375 | Angle | 3 x 3 x 0.375 | 6061-T6 | ASTM B308 | 3 | 3 |   | 0.375 | 2.481 | 25 | 8 | 9.78 |
| LA-4-3-250 | Angle | 4 x 3 x 0.25 | 6061-T6 | ASTM B308 | 4 | 3 |   | 0.25 | 1.984 | 25 | 6 | 7.82 |
| FB-250-2 | Flat bar | 0.25 x 2 | 6061-T6 | ASTM B221 |   | 2 |   | 0.25 | 0.588 | 12 | 50 | 2.32 |
| FB-250-3 | Flat bar | 0.25 x 3 | 6061-T6 | ASTM B221 |   | 3 |   | 0.25 | 0.882 | 12 | 32 | 3.48 |
| FB-188-4 | Flat bar | 0.1875 x 4 | 6061-T6 | ASTM B221 |   | 4 |   | 0.1875 | 0.882 | 12 | 15 | 3.48 |
| FB-250-4 | Flat bar | 0.25 x 4 | 6061-T6 | ASTM B221 |   | 4 |   | 0.25 | 1.176 | 12 | 44 | 4.64 |
| FB-250-6 | Flat bar | 0.25 x 6 | 6061-T6 | ASTM B221 |   | 6 |   | 0.25 | 1.764 | 12 | 19 | 6.95 |
| FB-375-4 | Flat bar | 0.375 x 4 | 6061-T6 | ASTM B221 |   | 4 |   | 0.375 | 1.764 | 12 | 16 | 6.95 |
| FB-375-6 | Flat bar | 0.375 x 6 | 6061-T6 | ASTM B221 |   | 6 |   | 0.375 | 2.646 | 12 | 12 | 10.43 |
| FB-500-4 | Flat bar | 0.5 x 4 | 6061-T6 | ASTM B221 |   | 4 |   | 0.5 | 2.352 | 12 | 10 | 9.27 |
| AA std shapes have flat flanges and filleted roots: R .25 on 3 to 5 in, R .30 on 6 in. |   |   |   |   |   |   |   |   |   |   |   |   |
| Plate and sheet (5052-H32, 6061-T651) on separate list. Non-stock shapes: 10 to 14 weeks, mill minimums apply. |   |   |   |   |   |   |   |   |   |   |   |   |

## PCCW\_B-size\_border.dxf

[Open the file](inputs/PCCW_B-size_border.dxf) · CAD drawing (DXF), 40 KB

```
Drawing with 0 objects on the layers 0, Defpoints, OBJECT, HIDDEN, CENTER, DIM, TEXT, BORDER, TITLE, PHANTOM, HATCH, VPORT
Text in the drawing:
```
