# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-07\_Screw\_Conveyors\_RevF.docx

[Open the file](inputs/DS-07_Screw_Conveyors_RevF.docx) · Word document, 41 KB

Applies to 6 in through 12 in stainless sectional-flight screws we build for grain, grist and spent grain. Rev F, 2 March 2026. Approved: A. Howell.

| **Rev** | **Date**    | **Change**                                                                                  |
|---------|-------------|---------------------------------------------------------------------------------------------|
| D       | 14 Oct 2022 | Incline table split by pitch                                                                |
| E       | 9 Jan 2024  | 3-1/2 in pipe added; spare blank of each size now standard                                  |
| F       | 2 Mar 2026  | Coupling bolt stress reduced to 6,000 psi; DXF layer names changed for the new plasma table |

#### 1 Capacity and speed

Volume per revolution is the annulus between screw OD and pipe OD times the pitch, times the trough loading, times the incline factor. Flight thickness is ignored.

| **Material**              | **Bulk density, lb/ft³** | **Trough loading** | **Max speed 6 in** | **Max speed 9 in** | **Max speed 12 in** |
|---------------------------|--------------------------|--------------------|--------------------|--------------------|---------------------|
| Malt, whole               | 34                       | 45%                | 165 rpm            | 155 rpm            | 145 rpm             |
| Grist, dry milled         | 26                       | 45%                | 165 rpm            | 155 rpm            | 145 rpm             |
| Flour fines               | 30                       | 30%                | 120 rpm            | 100 rpm            | 90 rpm              |
| Spent grain, wet, drained | 55                       | 30%                | 120 rpm            | 100 rpm            | 90 rpm              |

| **Incline from horizontal**  | **0°** | **10°** | **15°** | **20°** | **25°** | **30°** |
|------------------------------|--------|---------|---------|---------|---------|---------|
| Full pitch (P = D)           | 1.00   | 0.90    | 0.80    | 0.70    | 0.60    | 0.50    |
| Two-thirds pitch (P = 2/3 D) | 1.00   | 0.95    | 0.90    | 0.83    | 0.77    | 0.70    |

- Flooded flight under a hopper runs 100% full, so the last flooded section sets the delivery. The full-pitch section after it may not run more than 50% full.

- A screw fed by another screw is sized on what the feeding screw actually delivers at its final speed, not on the duty rate.

- Fixed-speed screws run at or above the duty speed and not more than 10% above it.

#### 2 Pipe

Pipe is 304/304L seamless, Sch 40. Use the smallest size that passes every check and takes the shaft from section 3.

| **Pipe** | **OD, in** | **Wall, in** | **Weight, lb/ft** | **I, in⁴** | **End shafts that fit, in** |
|----------|------------|--------------|-------------------|------------|-----------------------------|
| 2        | 2.375      | 0.154        | 3.72              | 0.666      | 1-1/2                       |
| 2-1/2    | 2.875      | 0.203        | 5.91              | 1.530      | 1-1/2, 2                    |
| 3        | 3.500      | 0.216        | 7.73              | 3.017      | 2, 2-7/16                   |
| 3-1/2    | 4.000      | 0.226        | 9.29              | 4.788      | 2, 2-7/16                   |
| 4        | 4.500      | 0.237        | 11.01             | 7.233      | 2-7/16, 3                   |

- Deflection: 0.25 in maximum at midspan. Simply supported at bearing centers, pipe and flight weight spread evenly over the span, checked as if horizontal. No credit for flight stiffness. E = 28,000,000 psi.

- Torsional stress: 6,700 psi maximum.

- 304 stainless weighs 0.290 lb/in³. Flight weight is ring weight times the number of rings on the screw before rounding up.

#### 3 End shafts, coupling bolts, keys

Design torque for every part is gearmotor nameplate hp at the final screw speed. Take nothing off for losses.

| **End shaft, in** | **Coupling bolt, in** | **Bolt spacing, in** | **Key, in (square)** |
|-------------------|-----------------------|----------------------|----------------------|
| 1-1/2             | 1/2                   | 3                    | 3/8                  |
| 2                 | 5/8                   | 3                    | 1/2                  |
| 2-7/16            | 5/8                   | 3                    | 5/8                  |
| 3                 | 3/4                   | 3                    | 3/4                  |

- End shafts are 304, 6,000 psi maximum in torsion on the full diameter. The figure already allows for the keyseat and bolt holes. Use the smallest shaft that passes. Both ends are the same.

- Coupling bolts are 304 in double shear, 6,000 psi maximum on nominal area. Two bolts minimum, three maximum.

- Keys run the full length of the sprocket hub. 12,000 psi maximum in shear.

#### 4 Chain drive

| **Chain (ANSI)** | **Pitch, in** | **Allowable working load, lb** |
|------------------|---------------|--------------------------------|
| 40               | 0.500         | 810                            |
| 50               | 0.625         | 1,430                          |
| 60               | 0.750         | 1,980                          |
| 80               | 1.000         | 3,300                          |

- Single strand. Chain pull is design torque at the screw sprocket pitch radius times a 1.4 service factor, and must not exceed the allowable load.

- Use sprockets on the shelf, bored to suit. Max bore must cover the shaft it goes on. Driver 17 teeth or more.

- Use the smallest chain that carries the pull with a pair we have. If several pairs suit, take the one with the lowest acceptable screw speed.

- Chain is an even number of pitches, nearest to the layout centers. No offset links. Give the corrected center distance to 0.01 in. Motor bases are slotted 3/4 in each way from the layout centers.

#### 5 Flight blanks

- Flight bore is pipe OD plus 1/16 in. Develop each blank from the helix lengths at screw OD and flight bore with the flight height held constant. No allowance for stretch.

- One blank size per pitch. Give ring OD and ID to 0.01 in.

- Cut full rings with one radial slit. No wedge is taken out, so each ring makes a little more than one turn. Neglect the slit width.

- Quantity is whole rings to cover the section, rounded up, plus one spare of each size.

- All screws are right hand unless the data sheet says otherwise.

| **Finished screw**                 | **Tolerance**      |
|------------------------------------|--------------------|
| Screw OD                           | +0 / -1/8 in       |
| Pitch, any one turn                | ± 1/4 in           |
| Flighted length and section length | ± 1/4 in           |
| Pipe length                        | ± 1/16 in          |
| Straightness, full length          | 1/8 in TIR at pipe |

#### 6 Specification sheet

One letter-size sheet per screw, headed with job, screw number, customer, revision and date, with spaces for drawn and checked. It carries:

- Service: material, duty rate, actual rate, actual trough loading, incline

- Screw: OD, hand, pitch and length of each section, flight thickness, pipe size and cut length, bearing centers, material, tolerances

- Final speed, and rotation seen from the drive end

- End shaft diameter, coupling bolt size, number and spacing, key

- Gearmotor, chain size, both sprockets by part number with finished bore, chain length in pitches, corrected centers

- Flight blanks: mark, ring OD and ID, thickness, quantity including spare

- Design torque, and the calculated and allowable figure for each check

#### 7 DXF files for the plasma table

- One file per blank size, inches, full size, ring centered on 0,0.

- Layer CUT: the two circles and the slit, slit on the +X axis. Layer MARK: the blank mark as text on the ring. Nothing else in the file. Kerf is set at the table.

- File name is the blank mark: job, screw, section letter if there is more than one pitch. Example: J2588-201A.dxf.

## J2614-SK1\_Layout\_RevB.pdf

[Open the file](inputs/J2614-SK1_Layout_RevB.pdf) · PDF, 8 KB

```
104 BRG CTRS
A  30
B  30
C  36
GRIST HOPPER
60 OUTLET
SC-101
DRIVE
END
172 BRG CTRS
SC-102
30°
DRIVE END
MASH TUN
(existing)
RAKE-OUT DOOR
160 BRG CTRS
SC-103
15°
TOTE
DRIVE END
FLOOR
ELEVATION   SCALE 3/8" = 1'-0"
NOTES
1.  DIMENSIONS IN INCHES.
2.  BEARING CENTERS AND INCLINES ARE FIXED BY THE BUILDING AND THE EXISTING TUN.
3.  SEE SCREW DATA SHEET J2614 FOR FLIGHTED LENGTHS, PITCHES AND GEARMOTORS.
4.  SC-101 DRIVEN AT THE HOPPER END. SC-102 AND SC-103 DRIVEN AT THE DISCHARGE END.
5.  GEARMOTOR SITS ON TOP OF THE HOUSING. CHAIN CENTERS: SC-101 24, SC-102 20, SC-103 26.
6.  GUARDS, LEGS AND CHUTES SHOWN FOR REFERENCE ONLY.
PATROON KETTLE & MILL WORKS, INC.   ALBANY, NY
GRIST AND SPENT GRAIN HANDLING, LAYOUT
FOX KILL DISTILLING CO., SCHOHARIE, NY      JOB J2614
DRAWING
J2614-SK1
BY / DATE
PC  12 AUG 26
REV
B
SHEET
1 OF 1
B
SC-102 DRIVE MOVED TO DISCHARGE END
12 AUG 26
A
FIRST ISSUE
29 JUL 26
REV
DESCRIPTION
DATE
```

## J2614\_Screw\_Data\_Sheet.xlsx

[Open the file](inputs/J2614_Screw_Data_Sheet.xlsx) · Excel workbook, 7 KB

**Sheet: Duty and layout**

| Patroon Kettle &amp; Mill Works, Inc. |   |   |   |
|---|---|---|---|
| Screw conveyor data sheet |   |   |   |
| Job | J2614  Grist and spent grain handling |   |   |
| Customer | Fox Kill Distilling Co., Schoharie, NY (contact Glenda Johnson) |   |   |
| Prepared by | P. Crabtree, 14 Aug 2026, Rev 1 |   |   |
| Layout | J2614-SK1 Rev B |   |   |
| Item | SC-101 | SC-102 | SC-103 |
| Service | Grist hopper discharge | Grist transfer to mash tun | Spent grain, mash tun to tote |
| Material handled (DS-07 table) | Grist, dry milled | Grist, dry milled | Spent grain, wet, drained |
| Batch, lb | 1500 | From SC-101 | 3900 |
| Time to move batch, min | 30 | From SC-101 | 40 |
| Incline, degrees | 0 | 30 | 15 |
| Screw OD, in | 9 | 6 | 9 |
| Pitch, in | See sections below | 4 | 9 |
| Flighted length, in | 96 | 162 | 150 |
| Pipe cut length, in | 98 | 164 | 152 |
| Bearing centers, in | 104 | 172 | 160 |
| Flight material | 304, 3/16 plate | 304, 10 ga (0.135) | 304, 3/16 plate |
| Housing | U-trough, 10 in wide | Tube, 7 in OD x 11 ga | U-trough, 10 in wide |
| Drive end | Tail (hopper) end | Head (discharge) end | Head (discharge) end |
| Layout chain centers, in | 24 | 20 | 26 |
| Gearmotor | GM-1 | GM-2 | GM-3 |
| SC-101 pitch sections, from the tail end |   |   |   |
| Section | Length, in | Pitch, in | Where |
| A | 30 | 2.25 | Under hopper outlet, flooded |
| B | 30 | 4.5 | Under hopper outlet, flooded |
| C | 36 | 9 | Closed trough to discharge |
| Notes |   |   |   |
| Hopper outlet is 60 in long. A and B are stepped 1:2 so it draws evenly along the outlet. |   |   |   |
| SC-101 trough is bolted to the hopper. SC-102 takes everything SC-101 sends it. |   |   |   |
| Customer runs one mash at a time. SC-103 never runs with SC-101 or SC-102. |   |   |   |
| Pipe size is open on all three. Housings clear any pipe in DS-07. |   |   |   |

**Sheet: Gearmotors**

| Gearmotors on order for J2614 (PO 8871, due 3 Sep 2026) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tag | Drives | Type | hp | Output speed, rpm (60 Hz) | Output shaft, in | Key, in | Volts / phase | Mounting |
| GM-1 | SC-101 | Helical-bevel, TEFC washdown | 0.75 | 29 | 1.25 | 1/4 sq | 208-230/460, 3 ph | Foot, slotted base |
| GM-2 | SC-102 | Helical inline, TEFC washdown | 1.5 | 175 | 1.125 | 1/4 sq | 208-230/460, 3 ph | Foot, slotted base |
| GM-3 | SC-103 | Helical-bevel, TEFC washdown | 2 | 45 | 1.5 | 3/8 sq | 208-230/460, 3 ph | Foot, slotted base |
| All run across the line at fixed speed. Any of them can be wired for either rotation. |   |   |   |   |   |   |   |   |

## sprocket\_stock\_2026-08-17.csv

[Open the file](inputs/sprocket_stock_2026-08-17.csv) · CSV table, 4 KB

| Part no | Chain | Teeth | Type | Max bore in | Hub LTB in | On hand | Bin | Last count |
|---|---|---|---|---|---|---|---|---|
| 40B15 | 40 | 15 | B, steel, plain bore | 1.125 | 0.875 | 2 | C1-01 | 2026-08-12 |
| 40B16 | 40 | 16 | B, steel, plain bore | 1.25 | 0.875 | 2 | C1-01 | 2026-07-28 |
| 40B17 | 40 | 17 | B, steel, plain bore | 1.375 | 0.875 | 1 | C1-01 | 2026-08-12 |
| 40B18 | 40 | 18 | B, steel, plain bore | 1.5 | 0.875 | 3 | C1-01 | 2026-08-12 |
| 40B19 | 40 | 19 | B, steel, plain bore | 1.625 | 0.875 | 2 | C1-01 | 2026-07-28 |
| 40B20 | 40 | 20 | B, steel, plain bore | 1.75 | 0.875 | 1 | C1-02 | 2026-07-28 |
| 40B21 | 40 | 21 | B, steel, plain bore | 1.75 | 0.875 | 1 | C1-02 | 2026-08-12 |
| 40B22 | 40 | 22 | B, steel, plain bore | 1.75 | 0.875 | 1 | C1-02 | 2026-08-13 |
| 40B24 | 40 | 24 | B, steel, plain bore | 1.75 | 0.875 | 2 | C1-02 | 2026-08-12 |
| 40B25 | 40 | 25 | B, steel, plain bore | 1.75 | 0.875 | 0 | C1-02 | 2026-08-12 |
| 40B26 | 40 | 26 | B, steel, plain bore | 1.75 | 1.0 | 3 | C1-03 | 2026-08-13 |
| 40B28 | 40 | 28 | B, steel, plain bore | 1.75 | 1.0 | 1 | C1-03 | 2026-07-28 |
| 40B30 | 40 | 30 | B, steel, plain bore | 1.75 | 1.0 | 1 | C1-03 | 2026-08-12 |
| 40B32 | 40 | 32 | B, steel, plain bore | 1.75 | 1.0 | 4 | C1-03 | 2026-07-28 |
| 40B36 | 40 | 36 | B, steel, plain bore | 1.75 | 1.0 | 3 | C1-03 | 2026-08-12 |
| 40B40 | 40 | 40 | B, steel, plain bore | 1.75 | 1.0 | 3 | C1-04 | 2026-07-28 |
| 40B48 | 40 | 48 | B, steel, plain bore | 1.75 | 1.0 | 2 | C1-04 | 2026-08-12 |
| 50B13 | 50 | 13 | B, steel, plain bore | 1.25 | 1.0 | 1 | C2-01 | 2026-08-12 |
| 50B15 | 50 | 15 | B, steel, plain bore | 1.5 | 1.0 | 3 | C2-01 | 2026-08-12 |
| 50B16 | 50 | 16 | B, steel, plain bore | 1.625 | 1.0 | 2 | C2-01 | 2026-08-13 |
| 50B17 | 50 | 17 | B, steel, plain bore | 1.75 | 1.0 | 1 | C2-01 | 2026-07-28 |
| 50B18 | 50 | 18 | B, steel, plain bore | 1.875 | 1.0 | 1 | C2-01 | 2026-07-28 |
| 50B19 | 50 | 19 | B, steel, plain bore | 2.0 | 1.0 | 2 | C2-02 | 2026-07-28 |
| 50B20 | 50 | 20 | B, steel, plain bore | 2.0 | 1.0 | 4 | C2-02 | 2026-08-12 |
| 50B21 | 50 | 21 | B, steel, plain bore | 2.0 | 1.0 | 1 | C2-02 | 2026-07-28 |
| 50B22 | 50 | 22 | B, steel, plain bore | 2.0 | 1.0 | 3 | C2-02 | 2026-07-28 |
| 50B23 | 50 | 23 | B, steel, plain bore | 2.0 | 1.0 | 0 | C2-02 | 2026-08-13 |
| 50B24 | 50 | 24 | B, steel, plain bore | 2.0 | 1.0 | 1 | C2-03 | 2026-07-28 |
| 50B25 | 50 | 25 | B, steel, plain bore | 2.0 | 1.0 | 4 | C2-03 | 2026-08-12 |
| 50B26 | 50 | 26 | B, steel, plain bore | 2.0 | 1.25 | 3 | C2-03 | 2026-08-12 |
| 50B28 | 50 | 28 | B, steel, plain bore | 2.0 | 1.25 | 3 | C2-03 | 2026-08-12 |
| 50B30 | 50 | 30 | B, steel, plain bore | 2.0 | 1.25 | 2 | C2-03 | 2026-07-28 |
| 50B32 | 50 | 32 | B, steel, plain bore | 2.0 | 1.25 | 0 | C2-04 | 2026-08-13 |
| 50B35 | 50 | 35 | B, steel, plain bore | 2.0 | 1.25 | 2 | C2-04 | 2026-08-13 |
| 50B36 | 50 | 36 | B, steel, plain bore | 2.0 | 1.25 | 3 | C2-04 | 2026-08-13 |
| 50B40 | 50 | 40 | B, steel, plain bore | 2.0 | 1.25 | 2 | C2-04 | 2026-08-13 |
| 50B45 | 50 | 45 | B, steel, plain bore | 2.0 | 1.25 | 1 | C2-04 | 2026-08-12 |
| 60B13 | 60 | 13 | B, steel, plain bore | 1.5 | 1.25 | 4 | C3-01 | 2026-08-12 |
| 60B15 | 60 | 15 | B, steel, plain bore | 1.75 | 1.25 | 1 | C3-01 | 2026-07-28 |
| 60B16 | 60 | 16 | B, steel, plain bore | 1.875 | 1.25 | 2 | C3-01 | 2026-07-28 |
| 60B17 | 60 | 17 | B, steel, plain bore | 2.125 | 1.25 | 2 | C3-01 | 2026-08-13 |
| 60B18 | 60 | 18 | B, steel, plain bore | 2.25 | 1.25 | 4 | C3-01 | 2026-08-13 |
| 60B19 | 60 | 19 | B, steel, plain bore | 2.375 | 1.25 | 2 | C3-02 | 2026-07-28 |
| 60B20 | 60 | 20 | B, steel, plain bore | 2.4375 | 1.25 | 0 | C3-02 | 2026-08-12 |
| 60B21 | 60 | 21 | B, steel, plain bore | 2.4375 | 1.25 | 3 | C3-02 | 2026-08-13 |
| 60B22 | 60 | 22 | B, steel, plain bore | 2.4375 | 1.25 | 1 | C3-02 | 2026-08-13 |
| 60B24 | 60 | 24 | B, steel, plain bore | 2.4375 | 1.25 | 1 | C3-02 | 2026-08-13 |
| 60B25 | 60 | 25 | B, steel, plain bore | 2.4375 | 1.25 | 2 | C3-03 | 2026-08-12 |
| 60B26 | 60 | 26 | B, steel, plain bore | 2.4375 | 1.5 | 4 | C3-03 | 2026-08-12 |
| 60B28 | 60 | 28 | B, steel, plain bore | 2.4375 | 1.5 | 3 | C3-03 | 2026-07-28 |
| 60B30 | 60 | 30 | B, steel, plain bore | 2.4375 | 1.5 | 2 | C3-03 | 2026-08-13 |
| 60B32 | 60 | 32 | B, steel, plain bore | 2.4375 | 1.5 | 4 | C3-03 | 2026-08-13 |
| 60B35 | 60 | 35 | B, steel, plain bore | 2.4375 | 1.5 | 3 | C3-04 | 2026-08-13 |
| 60B36 | 60 | 36 | B, steel, plain bore | 2.4375 | 1.5 | 3 | C3-04 | 2026-08-13 |
| 60B40 | 60 | 40 | B, steel, plain bore | 2.4375 | 1.5 | 0 | C3-04 | 2026-08-12 |
| 60B42 | 60 | 42 | B, steel, plain bore | 2.4375 | 1.5 | 2 | C3-04 | 2026-08-13 |
| 60B48 | 60 | 48 | B, steel, plain bore | 2.4375 | 1.5 | 4 | C3-04 | 2026-07-28 |
| 80B13 | 80 | 13 | B, steel, plain bore | 2.0 | 1.5 | 1 | C4-01 | 2026-08-12 |
| 80B15 | 80 | 15 | B, steel, plain bore | 2.375 | 1.5 | 4 | C4-01 | 2026-07-28 |

… (9 more rows in the original file)
