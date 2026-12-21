# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DP-014\_revC.pdf

[Open the file](inputs/DP-014_revC.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
Yellow Mill Cable & Fiber, Bridgeport, CT     DP-014 Rev C
Page 1
DP-014 Single-mode fiber design calculations
Revision C, 18 May 2021. Owner: S. Spencer. Replaces Rev B, 2016.
1 Scope
The calculation set used for NL-125 and BI-9, our germania-core, silica-clad fibers, from rod
certificate to predicted loss. Constants in sections 3 to 7 were checked against tower and cable
records through 2020.
2 Index and modes
Index is given as delta, percent of undoped silica: ni = ns(1 + Δi/100). Use the certificate values
for the core rod. Take ns(λ) from the usual three-term Sellmeier fit for fused silica (Malitson), and
treat Δ as constant from 1250 to 1650 nm.
Solve the scalar (LP) wave equation for the radial field ψ(r). Overclad is undoped silica of the
same index as the rod cladding, so it is not entered. The rod cladding is taken as the outer
medium.
Mode field diameter is Petermann II. Effective area is the usual definition.
MFD = 2 [2∫ψ²r dr / ∫(dψ/dr)²r dr]1/2
Aeff = 2π (∫ψ²r dr)² / ∫ψ⁴r dr
3 Cutoff
Cable cutoff on 22 m runs at 0.935 times the theoretical LP11 cutoff of the index profile in the
fiber.
4 Attenuation, uncabled
α(λ) = Σ Γi Ai / λ⁴ + 7.81×1011 exp(−48.48/λ) + c dB/km, λ in µm
Γi is the fraction of mode power in layer i. Rayleigh coefficient by layer: Ai = A0(1 + 0.44 ΔGe +
0.41 |ΔF|), with Δ in percent. A0 is for undoped silica. c collects everything from the draw that
does not vary with wavelength. Fit A0 and c from current tower records. Both depend on the
glass, and c depends on how it was drawn.
5 Bending
For a bend of radius R, power loss per unit length is
2αb = (π3/2/2) · A² · γ−3/2 · Re
−1/2 · exp(−2γ³Re / 3β²)
where the field in the outer medium is ψ = A K0(γr), normalized so that 2π∫ψ²r dr = 1; γ² = β² −
k²no²; no is the index of the outer medium; and Re = 1.28 R allows for the strain in the bent
glass. Multiply nepers of power by 4.343 for dB. Against mandrel tests since 2016 this has held
within about 25 %.

--- page 2 of 2 ---
Yellow Mill Cable & Fiber, Bridgeport, CT     DP-014 Rev C
Page 2
6 Splices
Same fiber to same fiber: 0.03 dB. Different fibers: 0.03 dB plus the Gaussian mismatch, with w
= MFD/2:
−20 log10[2w1w2 / (w1² + w2²)] dB
7 Cabling
Added loss in the cable is microbending. With one coating and one fiber unit it goes as a power
of mode field diameter. Fit the power from the cabling log for the same construction, and do not
mix constructions.
8 Records
File the design with the release: profile, lots, draw conditions, predicted values at each operating
wavelength and at the limits of manufacture.
Rev
Date
Change
A
2009-02-11
First issue
B
2016-08-30
Bending factor 1.28 added; mandrel data
C
2021-05-18
Cutoff ratio moved from 0.95 to 0.935 after 22 m retest
```

## HSG-40-112\_rev2.pdf

[Open the file](inputs/HSG-40-112_rev2.pdf) · PDF, 46 KB

```
1
2
3
4
5
250
78
Ø38 former
R32 min. in tray
PLAN, COVER REMOVED   SCALE 1:1
SECTION, ITEM 2   SCALE 2:1
Ø38
Ø48
10
NOTES
1. Dimensions in millimeters. Machined features ±0.1.
2. One housing at the shore transition, one at Node A. Same build at both ends.
3. Stow 750 mm of each trunk fiber on item 2 in a single layer, bare 245 µm fiber.
    This length is for re-splicing and may not be shortened.
4. Route a further 400 mm of each trunk fiber in item 3 to the splice.
5. Item 2 is limited by the bore of the titanium shell. No larger former will fit.
6. Pigtail side of the splice is G.652.D, supplied with item 5.
7. Fill with silicone oil after splicing. No potting on fiber.
PARTS
1
Cable gland, 17 mm armored
1
2
Stow former, acetal, Ø38
1
3
Splice tray, 4 way
1
4
Splice protector, 40 mm
4
5
Bulkhead penetrator, 4 x G.652.D
1
Plum Gut Subsea LLC, New London, CT
HSG-40 END HOUSING, FIBER STOWAGE
DRAWING
HSG-40-112
REVISION
2
DATE
21 October 2026
SHEET
1 of 1
DRAWN
PGS design
APPROVED
L. Vasquez
```

## PGS-2287-FRS\_revB.docx

[Open the file](inputs/PGS-2287-FRS_revB.docx) · Word document, 38 KB

**Plum Gut Subsea LLC**

**Fiber Requirements Schedule PGS-2287-FRS**

Shinnecock Shelf Array, trunk cable, shore transition to Node A  
Revision B, 30 October 2026. Prepared by L. Vasquez. Purchase order PGS-PO-11640.

#### 1 System

One unrepeatered trunk runs from the shore transition to Node A. Route and slack are in PGS-2287_RPL_rev3. There is no optical amplification between the two ends and no power feed for any.

The cable ships in five sections joined by four factory joints before load-out. At each end the fibers enter an HSG-40 housing, stow on the former shown on drawing HSG-40-112, and splice to the pigtail of the bulkhead penetrator. Pigtails are G.652.D, mode field 10.4 µm at 1550 nm. They are supplied and fixed.

#### 2 Optical plan

| **Channel** | **Wavelength**  | **Use**                                                    | **Launch per fiber** |
|-------------|-----------------|------------------------------------------------------------|----------------------|
| Traffic     | 1550.12 nm      | One carrier, 100G DP-QPSK, each direction on its own fiber | +4 dBm               |
| Supervisory | 1510 nm ±6.5 nm | Node health, all fibers                                    | 0 dBm                |
| Monitor     | 1625 nm         | OTDR from shore, all fibers                                | Pulsed               |

#### 3 Fiber requirements

| **Line** | **Property**                                                                                                                             | **Limit**                                                                                |
|----------|------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| 3.1      | Installed loss at 1550 nm, each fiber, from pigtail splice to pigtail splice, both splices and both housings included, beginning of life | 20.8 dB max.                                                                             |
| 3.2      | Loss of the fiber stowed in each HSG-40, 1625 nm                                                                                         | 0.10 dB max.                                                                             |
| 3.3      | Macrobend, 100 turns at 30 mm radius, 1625 nm                                                                                            | 0.10 dB max.                                                                             |
| 3.4      | Cable cutoff wavelength, 22 m method                                                                                                     | 1480 nm max.                                                                             |
| 3.5      | Effective area at 1550 nm                                                                                                                | 125 µm² min.                                                                             |
| 3.6      | Glass diameter                                                                                                                           | 125 ±1 µm                                                                                |
| 3.7      | Coating diameter                                                                                                                         | 245 ±10 µm, dual acrylate                                                                |
| 3.8      | Proof test                                                                                                                               | 100 kpsi min.                                                                            |
| 3.9      | Quantity                                                                                                                                 | Four fibers over the full route, plus 10 % in spare lengths of at least one section each |

Limits apply to every fiber in every delivered section. Averages across fibers or sections will not be accepted.

#### 4 Delivery

Fiber proof tested and on spools for cabling by 29 January 2027.

#### 5 Revisions

| **Rev** | **Date**          | **Change**                                                                                                                          |
|---------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| A       | 14 September 2026 | First issue, from the PGS-2140 trunk schedule (eight carriers, +13 dBm per carrier).                                                |
| B       | 30 October 2026   | Optical plan cut to one carrier. Supervisory moved from 1490 to 1510 nm. Lines 3.2 and 3.4 revised to suit. HSG-40 replaces HSG-55. |

## PGS-2287\_RPL\_rev3.csv

[Open the file](inputs/PGS-2287_RPL_rev3.csv) · CSV table, 1 KB

| POS | EVENT | LAT\_N | LON\_W | DEPTH\_M | ROUTE\_SEG\_KM | ROUTE\_KP\_KM | SLACK\_PCT |
|---|---|---|---|---|---|---|---|
| 1 | Shore transition, HSG-40 | 40.8372 | 72.4871 | 0 |   | 0.00 |   |
| 2 | HDD bore exit | 40.8320 | 72.4843 | 9 | 0.62 | 0.62 | 0.5 |
| 3 | AC | 40.8119 | 72.4736 | 21 | 2.41 | 3.03 | 1.0 |
| 4 | AC | 40.7720 | 72.4419 | 31 | 5.18 | 8.21 | 1.0 |
| 5 | AC, cable crossing (power, as-laid 2024) | 40.7191 | 72.3894 | 38 | 7.36 | 15.57 | 1.5 |
| 6 | Joint 1-2 | 40.6873 | 72.3661 | 43 | 4.05 | 19.62 | 2.5 |
| 7 | AC | 40.6137 | 72.3007 | 50 | 9.87 | 29.49 | 1.5 |
| 8 | AC | 40.5585 | 72.2376 | 57 | 8.12 | 37.61 | 1.5 |
| 9 | Joint 2-3 | 40.5080 | 72.1894 | 62 | 6.94 | 44.55 | 1.5 |
| 10 | AC, sand wave field | 40.4358 | 72.1126 | 66 | 10.33 | 54.88 | 2.0 |
| 11 | AC, sand wave field | 40.3763 | 72.0711 | 71 | 7.49 | 62.37 | 3.5 |
| 12 | Joint 3-4 | 40.3295 | 72.0312 | 74 | 6.21 | 68.58 | 2.0 |
| 13 | AC | 40.2616 | 71.9617 | 79 | 9.58 | 78.16 | 2.0 |
| 14 | AC | 40.2048 | 71.8899 | 88 | 8.77 | 86.93 | 2.5 |
| 15 | Joint 4-5 | 40.1651 | 71.8522 | 101 | 5.46 | 92.39 | 3.0 |
| 16 | AC, head of slope | 40.1040 | 71.8042 | 134 | 7.92 | 100.31 | 3.0 |
| 17 | AC | 40.0514 | 71.7750 | 212 | 6.35 | 106.66 | 4.5 |
| 18 | AC | 40.0097 | 71.7573 | 318 | 4.88 | 111.54 | 5.5 |
| 19 | Node A, HSG-40 | 39.9629 | 71.7276 | 402 | 5.79 | 117.33 | 6.0 |

## RE\_hold\_on\_rod\_lot\_PR-2211.eml

[Open the file](inputs/RE_hold_on_rod_lot_PR-2211.eml) · email, 1 KB

```
From: Josiah Hill <jhill@yellowmillcable.com>
To: Peter Tesfaye <ptesfaye@yellowmillcable.com>
Cc: Ebony Khoury <ekhoury@yellowmillcable.com>, Randy Maldonado <rmaldonado@yellowmillcable.com>, Hiroshi Hudson <hhudson@yellowmillcable.com>
Date: Thu, 22 Oct 2026 16:41:00 -0400
Subject: RE: hold on rod lot PR-2211

Peter,

Please put PR-2211 on hold. Two preforms, two bad fibers. T-07 came in at 0.39 dB/km at 1550 and over 1 at 1625. Randy repeated it on the second rod at 45 g and T-08 is 0.27 and 0.60. T-02 off lot 2188 on the same tower in August was 0.164.

I think it is contamination in the deposited cladding. It has the highest fluorine of anything we have bought and the vendor had only just started making it. Winding is not it. Randy rewound T-07 at 25 g on the big drum and nothing moved. Drawing cooler or hotter doesn't fix it either.

I have asked the vendor for trace metals. Their certificate shows Fe, Cr and Cu all under 1 ppb, but they would say that.

Three rods left. I would send them back and not build on them. 2204 and 2217 are good lots and there is plenty of both.

Josiah

-----Original Message-----
From: Peter Tesfaye
Sent: Thursday, October 22, 2026 2:05 PM
To: Josiah Hill
Subject: hold on rod lot PR-2211

What am I holding and why? If anyone wants it lifted they need to show me what did cause the loss. I will sign it off the same day if it stands up.

P.
```

## cabling\_loss\_log.xlsx

[Open the file](inputs/cabling_loss_log.xlsx) · Excel workbook, 7 KB

**Sheet: Runs**

| Fiber loss before and after cabling, 1550 nm |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Mean of all fibers in the run. Same 245 um acrylate modulus class throughout. D. Chavez |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Cable | Fiber | MFD 1550 nm, um | Fiber unit | Armor | Cable length, km | On reel, dB/km | In cable, dB/km | Fiber excess length, % |
| C-2311 | 2023-03-14 | Tow cable, 22 mm | NL-125 | 10.26 | Gel-filled steel tube | Double steel | 18.2 | 0.189 | 0.1922 | 0.4 |
| C-2318 | 2023-06-06 | ROV tether | BI-9 | 8.62 | 0.9 mm tight buffer | Aramid | 3.4 | 0.1984 | 0.209 | 0 |
| C-2326 | 2023-09-19 | Mooring cable | NL-125 | 10.31 | Gel-filled PBT loose tube | Single steel | 9.6 | 0.1869 | 0.1887 | 0.15 |
| C-2402 | 2024-01-23 | Seabed lead, 17 mm | Customer G.654.C | 10.52 | Gel-filled steel tube | Double steel | 26.3 | 0.1707 | 0.1745 | 0.4 |
| C-2407 | 2024-03-12 | ROV tether | NL-125 | 10.24 | 0.9 mm tight buffer | Aramid | 4.1 | 0.1901 | 0.2082 | 0 |
| C-2413 | 2024-05-21 | Seabed trunk, 17 mm | Customer G.654.D | 12.38 | Gel-filled steel tube | Double steel | 25.1 | 0.1604 | 0.1708 | 0.4 |
| C-2419 | 2024-08-13 | Downhole lead | BI-9 | 8.6 | Gel-filled steel tube | Single steel | 5.2 | 0.1974 | 0.1986 | 0.4 |
| C-2425 | 2024-10-29 | Seabed trunk, 17 mm | Customer G.654.D | 12.95 | Gel-filled steel tube | Double steel | 24.4 | 0.1589 | 0.1724 | 0.4 |
| C-2503 | 2025-02-11 | Seabed lead, 17 mm | NL-125 | 10.28 | Gel-filled steel tube | Double steel | 21.7 | 0.1884 | 0.1916 | 0.4 |
| C-2509 | 2025-04-15 | Tow cable, 22 mm | Customer G.655 | 9.48 | Gel-filled steel tube | Double steel | 12.9 | 0.2007 | 0.2026 | 0.4 |
| C-2514 | 2025-06-24 | ROV tether | Customer G.654.D | 12.4 | 0.9 mm tight buffer | Aramid | 2.8 | 0.1613 | 0.2117 | 0 |
| C-2520 | 2025-09-09 | Seabed lead, 17 mm | Customer G.654.C | 11.46 | Gel-filled steel tube | Double steel | 23.8 | 0.1666 | 0.1724 | 0.4 |
| C-2527 | 2025-11-18 | Mooring cable | Customer G.654.C | 11.5 | Gel-filled PBT loose tube | Single steel | 8.8 | 0.1668 | 0.1704 | 0.15 |
| C-2604 | 2026-02-03 | Seabed trunk, 17 mm | Customer G.654.D | 11.92 | Gel-filled steel tube | Double steel | 25.6 | 0.1619 | 0.1695 | 0.4 |
| C-2611 | 2026-05-12 | Seabed lead, 17 mm | Customer G.654.C | 10.95 | Gel-filled steel tube | Double steel | 24 | 0.1683 | 0.1729 | 0.4 |
| C-2617 | 2026-07-21 | ROV tether | BI-9 | 8.64 | 0.9 mm tight buffer | Aramid | 3.9 | 0.1963 | 0.2077 | 0 |

**Sheet: PGS-2287**

| Job | PGS-2287, Plum Gut Subsea |
|---|---|
| Cable | Seabed trunk, 17 mm, double steel armor |
| Fiber unit | Gel-filled steel tube, 4 fibers |
| Line | Line 3, same tooling as C-2425 and C-2604 |
| Sections | Five, jointed on the floor before load-out |
| Planned start | 1 February 2027 |

## glass\_stock\_2026-11-06.xlsx

[Open the file](inputs/glass_stock_2026-11-06.xlsx) · Excel workbook, 8 KB

**Sheet: Core rods**

| Core rods on hand, 6 November 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Index by preform analyzer on the rod, percent of undoped silica. Dimensions as received. |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Core / cladding glass | Core delta, % | Cladding delta, % | Core dia., mm | Rod OD, mm | Rod length, mm | Qty | OH by certificate, ppm | Status | Location | Note |
| PR-2188 | Pure silica / F-silica | 0 | -0.37 | 8 | 33.6 | 0 | 0 | 0.02 | Consumed | - | Used on T-01 to T-04 |
| PR-2196 | GeO2-silica / silica | 0.34 | 0 | 5.8 | 34 | 900 | 11 | 0.03 | Released | Rack A1-A3 | Production rod for NL-125 |
| PR-2204 | Pure silica / F-silica | 0 | -0.34 | 8 | 33.6 | 750 | 4 | 0.02 | Released | Rack B1 |   |
| PR-2211 | Pure silica / F-silica | 0 | -0.41 | 8 | 33.8 | 700 | 3 | 0.02 | HOLD - QA | Cage | Hold raised 2026-10-22, J. Hill. Release by P. Tesfaye. Two rods used on T-07, T-08. |
| PR-2217 | Pure silica / F-silica | 0 | -0.3 | 8.6 | 33.4 | 800 | 4 | 0.03 | Released | Rack B2 |   |
| PR-2219 | Pure silica / F-silica | 0 | -0.35 | 10.2 | 29.6 | 900 | 5 | 0.02 | Released | Rack B2 | One rod used on T-06 |
| PR-2226 | Pure silica / F-silica | 0 | -0.36 | 6.2 | 34.9 | 750 | 5 | 0.02 | Released | Rack B4 | Received 2026-10-05 |

**Sheet: Overclad tubes**

| Overclad tubes on hand, 6 November 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Index percent of undoped silica, supplier certificate. |   |   |   |   |   |   |   |   |   |
| Lot | Glass | Delta, % | ID, mm | OD, mm | Length, mm | Qty | Status | Location | Note |
| FT-24 | F-silica | -0.24 | 26 | 66 | 1000 | 5 | Released | Rack C1 |   |
| FT-26 | F-silica | -0.26 | 26 | 66 | 1000 | 0 | Consumed | - | Used on T-01 to T-04 |
| FT-28 | F-silica | -0.285 | 26 | 64 | 1000 | 4 | Released | Rack C1 | One of the four has a chipped end, 640 mm usable |
| FT-30 | F-silica | -0.3 | 19 | 68 | 1000 | 4 | Released | Rack C2 | Thick wall |
| UT-66 | Undoped silica | 0 | 26 | 66 | 1200 | 14 | Released | Rack D1-D2 | Production tube |
| UT-70 | Undoped silica | 0 | 31.5 | 70 | 1200 | 6 | Released | Rack D3 |   |

**Sheet: Purchasing**

| Lead times |   |   |
|---|---|---|
| E. Khoury |   |   |
| Item | Lead time | Basis |
| Fluorine-doped tube, any size | 16 weeks | Quoted 2026-10-29 |
| Pure-silica-core rod | 14 to 18 weeks | Quoted 2026-10-29 |
| Undoped tube | 5 weeks | Blanket order |

## tower2\_trials\_2026.xlsx

[Open the file](inputs/tower2_trials_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Trial log**

| Tower 2 draw trials, August to October 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spectral loss in trial\_spectral\_loss.csv, index scans in trial\_RNF\_profiles.csv. All drawn with the standard 245 um dual acrylate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial | Date | Core rod lot | Sleeve (delta %) | Overclad tube | Draw tension, g | Line speed, m/min | Furnace, C | Fiber drawn, km | Core dia., um | Fluorine rod/sleeve clad dia., um | Glass OD, um | MFD 1550 nm, um | Cable cutoff (22 m), nm | Bend, 10 turns R15, 1550 nm, dB | Bend, 10 turns R15, 1625 nm, dB |
| T-01 | 2026-08-11 | PR-2188 | - | FT-26 | 45 | 320 | 2195 | 27.4 | 12.04 | 50.6 | 124.7 | 11.55 | 1227 | 0.25 | 0.86 |
| T-02 | 2026-08-13 | PR-2188 | - | FT-26 | 80 | 320 | 2120 | 31.2 | 11.96 | 50.2 | 124.8 | 11.69 | 1171 | 0.81 | 2.7 |
| T-03 | 2026-08-13 | PR-2188 | - | FT-26 | 115 | 320 | 2065 | 28.8 | 12 | 50.4 | 125.1 | 11.89 | 1116 | 2.4 | 6.4 |
| T-04 | 2026-08-14 | PR-2188 | - | FT-26 | 150 | 320 | 2025 | 14.6 | 12.02 | 50.4 | 125.2 | 12.05 | 1060 | 6.1 | 11 |
| T-05 | 2026-09-02 | PR-2196 | - | UT-66 | 80 | 600 | 2110 | 118.5 | 8.2 |   | 125.1 | 10.27 | 1200 | 0.52 | 2.6 |
| T-06 | 2026-09-23 | PR-2219 | - | FT-30 | 85 | 320 | 2110 | 33 | 11.6 | 33.6 | 125 | 11.69 | 1306 | 0.77 | 2.7 |
| T-07 | 2026-10-14 | PR-2211 | FS-41 (-0.41) | UT-66 | 85 | 320 | 2110 | 22.7 | 10.84 | 60.8 | 125 | 10.85 | 1437 | not run | not run |
| T-08 | 2026-10-20 | PR-2211 | FS-41 (-0.41) | UT-66 | 45 | 320 | 2190 | 19.8 | 10.88 | 61 | 124.9 | 10.7 | 1458 | not run | not run |

… (more columns in the original file)

**Sheet: Tower capability**

| Tower 2 capability |   |   |
|---|---|---|
| R. Maldonado, updated 2026-10-27 |   |   |
| Item | Value | Comment |
| Rod stretch, finished rod OD | 18 to 34 mm | Held to +/-0.1 mm over 1 m. Stretching scales core and cladding together. |
| Rod to tube clearance, on diameter | 0.6 to 1.2 mm | Below 0.6 the rod scuffs going in. Above 1.2 the collapse goes off center. |
| Overclads per preform | One | Sleeve plus overclad needs two passes on the lathe. FS-41 sleeves are used up. |
| Collapsed preform OD, furnace limit | 72 mm |   |
| Etching or grinding of rods and tubes | Not available |   |
| Usable preform length | Overclad tube length less 100 mm | Cone and tail. |
| Good fiber after start-up, breaks and 100 kpsi proof test | 88 % of usable glass | Pure-silica trials, T-01 to T-08. |
| Draw tension, working range | 40 to 160 g | Held to +/-8 g through a spool. |
| Glass OD | 125.0 +/-0.5 um |   |
| Core diameter in fiber | +/-1.0 % of nominal | Spool to spool and end to end. Limits, not sigma. |
| Index along a rod or tube | +/-0.005 % delta | About the certificate value. Limits. |
| Max. continuous length per spool | 50 km |   |

## trial\_RNF\_profiles.csv

[Open the file](inputs/trial_RNF_profiles.csv) · CSV table, 17 KB

| # Refracted near-field scans of drawn fiber. Index difference | percent of undoped silica. Reference: silica calibration block. One radius | averaged over two azimuths. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| radius\_um | T-01 | T-02 | T-03 | T-04 | T-05 | T-06 | T-07 | T-08 |
| 0.00 | -0.0234 | -0.0350 | -0.0636 | -0.0723 | 0.3409 | -0.0400 | -0.0442 | -0.0217 |
| 0.25 | -0.0248 | -0.0379 | -0.0584 | -0.0768 | 0.3423 | -0.0454 | -0.0413 | -0.0248 |
| 0.50 | -0.0228 | -0.0385 | -0.0564 | -0.0759 | 0.3350 | -0.0448 | -0.0402 | -0.0199 |
| 0.75 | -0.0219 | -0.0410 | -0.0541 | -0.0827 | 0.3430 | -0.0413 | -0.0473 | -0.0202 |
| 1.00 | -0.0207 | -0.0419 | -0.0577 | -0.0787 | 0.3418 | -0.0439 | -0.0448 | -0.0216 |
| 1.25 | -0.0195 | -0.0408 | -0.0564 | -0.0765 | 0.3402 | -0.0440 | -0.0416 | -0.0215 |
| 1.50 | -0.0200 | -0.0339 | -0.0568 | -0.0743 | 0.3388 | -0.0392 | -0.0414 | -0.0227 |
| 1.75 | -0.0247 | -0.0314 | -0.0610 | -0.0747 | 0.3398 | -0.0462 | -0.0372 | -0.0209 |
| 2.00 | -0.0215 | -0.0416 | -0.0549 | -0.0763 | 0.3443 | -0.0430 | -0.0389 | -0.0251 |
| 2.25 | -0.0219 | -0.0442 | -0.0541 | -0.0781 | 0.3406 | -0.0410 | -0.0431 | -0.0235 |
| 2.50 | -0.0236 | -0.0421 | -0.0560 | -0.0782 | 0.3381 | -0.0467 | -0.0409 | -0.0247 |
| 2.75 | -0.0200 | -0.0419 | -0.0609 | -0.0770 | 0.3400 | -0.0416 | -0.0455 | -0.0245 |
| 3.00 | -0.0197 | -0.0389 | -0.0601 | -0.0728 | 0.3404 | -0.0442 | -0.0426 | -0.0231 |
| 3.25 | -0.0216 | -0.0426 | -0.0538 | -0.0764 | 0.3417 | -0.0421 | -0.0403 | -0.0214 |
| 3.50 | -0.0215 | -0.0392 | -0.0558 | -0.0736 | 0.3361 | -0.0388 | -0.0467 | -0.0183 |
| 3.75 | -0.0222 | -0.0444 | -0.0537 | -0.0782 | 0.3154 | -0.0444 | -0.0433 | -0.0234 |
| 4.00 | -0.0193 | -0.0390 | -0.0597 | -0.0750 | 0.2258 | -0.0475 | -0.0424 | -0.0289 |
| 4.25 | -0.0195 | -0.0386 | -0.0552 | -0.0735 | 0.0853 | -0.0486 | -0.0405 | -0.0205 |
| 4.50 | -0.0171 | -0.0425 | -0.0593 | -0.0697 | 0.0178 | -0.0420 | -0.0465 | -0.0270 |
| 4.75 | -0.0226 | -0.0368 | -0.0601 | -0.0749 | 0.0067 | -0.0396 | -0.0478 | -0.0234 |
| 5.00 | -0.0238 | -0.0417 | -0.0571 | -0.0723 | -0.0010 | -0.0424 | -0.0637 | -0.0378 |
| 5.25 | -0.0273 | -0.0437 | -0.0550 | -0.0815 | 0.0018 | -0.0471 | -0.1245 | -0.0988 |
| 5.50 | -0.0321 | -0.0528 | -0.0644 | -0.0863 | -0.0007 | -0.0763 | -0.2778 | -0.2574 |
| 5.75 | -0.0674 | -0.0952 | -0.1014 | -0.1145 | -0.0038 | -0.1707 | -0.3811 | -0.3737 |
| 6.00 | -0.1843 | -0.2153 | -0.2169 | -0.2198 | -0.0001 | -0.2892 | -0.4072 | -0.4066 |
| 6.25 | -0.3178 | -0.3309 | -0.3248 | -0.3191 | 0.0035 | -0.3398 | -0.4077 | -0.4078 |
| 6.50 | -0.3605 | -0.3649 | -0.3576 | -0.3625 | 0.0038 | -0.3465 | -0.4094 | -0.4093 |
| 6.75 | -0.3648 | -0.3699 | -0.3671 | -0.3661 | 0.0019 | -0.3493 | -0.4115 | -0.4075 |
| 7.00 | -0.3715 | -0.3671 | -0.3671 | -0.3678 | -0.0031 | -0.3523 | -0.4134 | -0.4084 |
| 7.25 | -0.3688 | -0.3691 | -0.3702 | -0.3674 | 0.0020 | -0.3525 | -0.4095 | -0.4094 |
| 7.50 | -0.3691 | -0.3639 | -0.3699 | -0.3735 | -0.0006 | -0.3493 | -0.4086 | -0.4110 |
| 7.75 | -0.3682 | -0.3686 | -0.3727 | -0.3724 | -0.0019 | -0.3465 | -0.4099 | -0.4082 |
| 8.00 | -0.3703 | -0.3751 | -0.3738 | -0.3718 | -0.0003 | -0.3460 | -0.4123 | -0.4107 |
| 8.25 | -0.3708 | -0.3725 | -0.3654 | -0.3668 | 0.0018 | -0.3542 | -0.4051 | -0.4086 |
| 8.50 | -0.3692 | -0.3701 | -0.3693 | -0.3689 | -0.0016 | -0.3500 | -0.4109 | -0.4099 |
| 8.75 | -0.3685 | -0.3706 | -0.3679 | -0.3698 | -0.0026 | -0.3548 | -0.4119 | -0.4116 |
| 9.00 | -0.3679 | -0.3700 | -0.3711 | -0.3694 | 0.0059 | -0.3521 | -0.4100 | -0.4129 |
| 9.25 | -0.3669 | -0.3704 | -0.3710 | -0.3713 | -0.0031 | -0.3494 | -0.4150 | -0.4113 |
| 9.50 | -0.3704 | -0.3679 | -0.3712 | -0.3692 | 0.0010 | -0.3490 | -0.4078 | -0.4109 |
| 9.75 | -0.3689 | -0.3694 | -0.3692 | -0.3684 | -0.0022 | -0.3475 | -0.4089 | -0.4127 |
| 10.00 | -0.3711 | -0.3663 | -0.3641 | -0.3711 | 0.0021 | -0.3513 | -0.4105 | -0.4089 |
| 10.25 | -0.3709 | -0.3707 | -0.3694 | -0.3698 | -0.0028 | -0.3490 | -0.4144 | -0.4111 |
| 10.50 | -0.3640 | -0.3735 | -0.3647 | -0.3705 | 0.0005 | -0.3541 | -0.4111 | -0.4172 |
| 10.75 | -0.3640 | -0.3765 | -0.3686 | -0.3725 | -0.0018 | -0.3483 | -0.4122 | -0.4163 |
| 11.00 | -0.3739 | -0.3676 | -0.3728 | -0.3692 | -0.0003 | -0.3495 | -0.4122 | -0.4075 |
| 11.25 | -0.3683 | -0.3633 | -0.3693 | -0.3707 | -0.0027 | -0.3493 | -0.4091 | -0.4076 |
| 11.50 | -0.3695 | -0.3689 | -0.3684 | -0.3667 | -0.0019 | -0.3545 | -0.4154 | -0.4073 |
| 11.75 | -0.3669 | -0.3694 | -0.3699 | -0.3730 | -0.0066 | -0.3481 | -0.4138 | -0.4065 |
| 12.00 | -0.3681 | -0.3716 | -0.3690 | -0.3701 | -0.0044 | -0.3520 | -0.4081 | -0.4156 |
| 12.25 | -0.3689 | -0.3770 | -0.3736 | -0.3666 | -0.0043 | -0.3505 | -0.4069 | -0.4086 |
| 12.50 | -0.3700 | -0.3656 | -0.3699 | -0.3700 | 0.0038 | -0.3475 | -0.4092 | -0.4052 |
| 12.75 | -0.3701 | -0.3657 | -0.3660 | -0.3699 | -0.0053 | -0.3516 | -0.4102 | -0.4060 |
| 13.00 | -0.3692 | -0.3687 | -0.3730 | -0.3710 | 0.0024 | -0.3520 | -0.4147 | -0.4075 |
| 13.25 | -0.3648 | -0.3704 | -0.3730 | -0.3680 | 0.0017 | -0.3553 | -0.4085 | -0.4096 |
| 13.50 | -0.3724 | -0.3742 | -0.3706 | -0.3707 | 0.0001 | -0.3478 | -0.4095 | -0.4133 |
| 13.75 | -0.3690 | -0.3691 | -0.3667 | -0.3668 | 0.0014 | -0.3530 | -0.4108 | -0.4114 |
| 14.00 | -0.3680 | -0.3698 | -0.3691 | -0.3757 | 0.0013 | -0.3527 | -0.4110 | -0.4110 |
| 14.25 | -0.3726 | -0.3722 | -0.3686 | -0.3684 | -0.0005 | -0.3525 | -0.4069 | -0.4098 |

… (193 more rows in the original file)

## trial\_spectral\_loss.csv

[Open the file](inputs/trial_spectral_loss.csv) · CSV table, 5 KB

| # Yellow Mill Cable &amp; Fiber - Tower 2 trials - spectral attenuation | cutback | dB/km | uncabled on measurement drum |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| wavelength\_nm | T-01 | T-02 | T-03 | T-04 | T-05 | T-06 | T-07 | T-08 |
| 1250 | 0.3312 | 0.3280 | 0.3294 | 0.3367 | 0.3655 | 0.3375 | 0.3287 | 0.3309 |
| 1255 | 0.3254 | 0.3223 | 0.3258 | 0.3326 | 0.3597 | 0.3328 | 0.3240 | 0.3276 |
| 1260 | 0.3226 | 0.3185 | 0.3200 | 0.3266 | 0.3544 | 0.3301 | 0.3200 | 0.3201 |
| 1265 | 0.3172 | 0.3127 | 0.3158 | 0.3233 | 0.3478 | 0.3262 | 0.3153 | 0.3176 |
| 1270 | 0.3113 | 0.3088 | 0.3107 | 0.3168 | 0.3428 | 0.3210 | 0.3103 | 0.3132 |
| 1275 | 0.3065 | 0.3045 | 0.3058 | 0.3122 | 0.3357 | 0.3189 | 0.3060 | 0.3096 |
| 1280 | 0.3016 | 0.2990 | 0.2999 | 0.3089 | 0.3318 | 0.3157 | 0.3017 | 0.3032 |
| 1285 | 0.2988 | 0.2932 | 0.2967 | 0.3031 | 0.3277 | 0.3103 | 0.2965 | 0.2983 |
| 1290 | 0.2935 | 0.2888 | 0.2932 | 0.3009 | 0.3221 | 0.3093 | 0.2915 | 0.2933 |
| 1295 | 0.2898 | 0.2851 | 0.2881 | 0.2953 | 0.3169 | 0.3066 | 0.2871 | 0.2908 |
| 1300 | 0.2838 | 0.2829 | 0.2822 | 0.2894 | 0.3116 | 0.3046 | 0.2831 | 0.2862 |
| 1305 | 0.2815 | 0.2776 | 0.2802 | 0.2868 | 0.3074 | 0.3024 | 0.2785 | 0.2805 |
| 1310 | 0.2755 | 0.2750 | 0.2742 | 0.2807 | 0.3041 | 0.3017 | 0.2749 | 0.2775 |
| 1315 | 0.2734 | 0.2701 | 0.2723 | 0.2782 | 0.2988 | 0.3018 | 0.2722 | 0.2746 |
| 1320 | 0.2681 | 0.2659 | 0.2668 | 0.2767 | 0.2937 | 0.3022 | 0.2669 | 0.2688 |
| 1325 | 0.2651 | 0.2618 | 0.2668 | 0.2706 | 0.2905 | 0.3030 | 0.2661 | 0.2664 |
| 1330 | 0.2614 | 0.2590 | 0.2595 | 0.2675 | 0.2845 | 0.3081 | 0.2605 | 0.2620 |
| 1335 | 0.2586 | 0.2555 | 0.2567 | 0.2627 | 0.2825 | 0.3147 | 0.2574 | 0.2596 |
| 1340 | 0.2536 | 0.2532 | 0.2537 | 0.2630 | 0.2774 | 0.3238 | 0.2553 | 0.2562 |
| 1345 | 0.2508 | 0.2481 | 0.2505 | 0.2583 | 0.2741 | 0.3352 | 0.2512 | 0.2532 |
| 1350 | 0.2487 | 0.2474 | 0.2475 | 0.2545 | 0.2694 | 0.3563 | 0.2486 | 0.2506 |
| 1355 | 0.2456 | 0.2440 | 0.2431 | 0.2519 | 0.2677 | 0.3881 | 0.2462 | 0.2490 |
| 1360 | 0.2443 | 0.2416 | 0.2423 | 0.2516 | 0.2643 | 0.4420 | 0.2449 | 0.2460 |
| 1365 | 0.2435 | 0.2409 | 0.2417 | 0.2518 | 0.2629 | 0.5382 | 0.2458 | 0.2467 |
| 1370 | 0.2445 | 0.2448 | 0.2443 | 0.2552 | 0.2640 | 0.7287 | 0.2478 | 0.2484 |
| 1375 | 0.2529 | 0.2539 | 0.2519 | 0.2662 | 0.2705 | 1.1632 | 0.2580 | 0.2554 |
| 1380 | 0.2748 | 0.2800 | 0.2733 | 0.2967 | 0.2853 | 2.1315 | 0.2793 | 0.2772 |
| 1385 | 0.2850 | 0.2924 | 0.2837 | 0.3108 | 0.2952 | 2.6405 | 0.2890 | 0.2860 |
| 1390 | 0.2690 | 0.2731 | 0.2683 | 0.2913 | 0.2794 | 2.1375 | 0.2741 | 0.2712 |
| 1395 | 0.2513 | 0.2538 | 0.2502 | 0.2688 | 0.2653 | 1.5702 | 0.2595 | 0.2541 |
| 1400 | 0.2392 | 0.2404 | 0.2379 | 0.2528 | 0.2531 | 1.2046 | 0.2462 | 0.2446 |
| 1405 | 0.2320 | 0.2302 | 0.2288 | 0.2450 | 0.2466 | 0.9974 | 0.2401 | 0.2368 |
| 1410 | 0.2246 | 0.2266 | 0.2240 | 0.2362 | 0.2402 | 0.8612 | 0.2351 | 0.2312 |
| 1415 | 0.2198 | 0.2203 | 0.2177 | 0.2292 | 0.2355 | 0.7451 | 0.2312 | 0.2242 |
| 1420 | 0.2124 | 0.2134 | 0.2135 | 0.2228 | 0.2295 | 0.6393 | 0.2275 | 0.2211 |
| 1425 | 0.2094 | 0.2090 | 0.2082 | 0.2174 | 0.2238 | 0.5455 | 0.2243 | 0.2171 |
| 1430 | 0.2055 | 0.2030 | 0.2036 | 0.2141 | 0.2202 | 0.4715 | 0.2229 | 0.2134 |
| 1435 | 0.2008 | 0.1993 | 0.1993 | 0.2096 | 0.2162 | 0.4138 | 0.2204 | 0.2098 |
| 1440 | 0.1974 | 0.1955 | 0.1964 | 0.2061 | 0.2130 | 0.3707 | 0.2204 | 0.2075 |
| 1445 | 0.1945 | 0.1922 | 0.1932 | 0.2030 | 0.2097 | 0.3373 | 0.2209 | 0.2052 |
| 1450 | 0.1908 | 0.1903 | 0.1917 | 0.1984 | 0.2071 | 0.3110 | 0.2216 | 0.2053 |
| 1455 | 0.1888 | 0.1864 | 0.1883 | 0.1952 | 0.2030 | 0.2905 | 0.2211 | 0.2041 |
| 1460 | 0.1872 | 0.1824 | 0.1866 | 0.1932 | 0.1997 | 0.2725 | 0.2238 | 0.2010 |
| 1465 | 0.1834 | 0.1806 | 0.1846 | 0.1917 | 0.1986 | 0.2573 | 0.2242 | 0.2022 |
| 1470 | 0.1819 | 0.1803 | 0.1799 | 0.1886 | 0.1966 | 0.2474 | 0.2253 | 0.2012 |
| 1475 | 0.1811 | 0.1783 | 0.1796 | 0.1861 | 0.1932 | 0.2362 | 0.2302 | 0.2028 |
| 1480 | 0.1780 | 0.1760 | 0.1781 | 0.1849 | 0.1908 | 0.2275 | 0.2343 | 0.2032 |
| 1485 | 0.1763 | 0.1731 | 0.1755 | 0.1823 | 0.1887 | 0.2223 | 0.2392 | 0.2039 |
| 1490 | 0.1749 | 0.1734 | 0.1740 | 0.1822 | 0.1874 | 0.2136 | 0.2430 | 0.2038 |
| 1495 | 0.1728 | 0.1707 | 0.1719 | 0.1795 | 0.1860 | 0.2090 | 0.2496 | 0.2072 |
| 1500 | 0.1717 | 0.1688 | 0.1713 | 0.1785 | 0.1844 | 0.2040 | 0.2584 | 0.2081 |
| 1505 | 0.1695 | 0.1663 | 0.1691 | 0.1757 | 0.1816 | 0.1994 | 0.2678 | 0.2108 |
| 1510 | 0.1675 | 0.1649 | 0.1673 | 0.1763 | 0.1805 | 0.1945 | 0.2733 | 0.2140 |
| 1515 | 0.1682 | 0.1663 | 0.1679 | 0.1737 | 0.1799 | 0.1925 | 0.2839 | 0.2184 |
| 1520 | 0.1681 | 0.1639 | 0.1664 | 0.1742 | 0.1773 | 0.1875 | 0.2951 | 0.2220 |
| 1525 | 0.1652 | 0.1653 | 0.1664 | 0.1706 | 0.1772 | 0.1867 | 0.3085 | 0.2269 |
| 1530 | 0.1664 | 0.1624 | 0.1657 | 0.1719 | 0.1779 | 0.1855 | 0.3206 | 0.2326 |
| 1535 | 0.1656 | 0.1637 | 0.1647 | 0.1729 | 0.1749 | 0.1818 | 0.3356 | 0.2384 |

… (23 more rows in the original file)
