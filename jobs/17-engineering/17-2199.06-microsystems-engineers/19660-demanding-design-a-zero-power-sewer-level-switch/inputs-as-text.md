# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP-CSOI\_design\_guide\_rev4.2.pdf

[Open the file](inputs/AP-CSOI_design_guide_rev4.2.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Alder Point Microsystems   AP-CSOI design guide rev 4.2   January 2026
page 1
AP-CSOI shared-run process
Design guide, revision 4.2, January 2026. Alder Point Microsystems.
1 What the process makes
A shallow cavity is etched in a handle wafer and capped by the device layer of an SOI wafer, which becomes a
diaphragm. A metal contact can be placed on the cavity floor and on the facing side of the diaphragm. An optional
via opens the cavity to the back of the chip. Layers are shown in Figure 1 and listed in section 2.
top nitride
device layer (diaphragm)
retained oxide
handle wafer
diaphragm diameter
depth
vent via
lower / upper contact
Figure 1. Cavity-SOI section, vertical scale exaggerated
2 Layers
Layer
Nominal
Tolerance (3 sigma,
all lots)
Notes
Device layer, option SOI10
10.0 um
±0.5 um
p-type (100), flat on <110>
Device layer, option SOI25
25.0 um
±0.5 um
as above. Measured values in the lot
extract
Device layer, option SOI50
50.0 um
±1.0 um
as above
Retained oxide, cavity side
0.60 um
±0.02 um
thermal. Covers the whole diaphragm.
Needed for isolation, cannot be removed.
Stress 280 to 320 MPa compressive
Top nitride
0.20 um
±0.01 um
LPCVD low stress. Covers the whole
chip, opened at pads. Stress 190 to 240
MPa tensile
Cavity
2.0 to 5.0 um in 0.5 um
steps
±0.15 um
one depth per cell. See section 3
Vent via
100 to 200 um dia.
±5 um
optional, section 5
The oxide and nitride are in place on the SOI wafer before the cavity is etched and bonded.
3 Cavity and diaphragm
Cavity depth is measured from the bonded face of the handle wafer to the cavity floor. The diaphragm is the part of
the device layer over the cavity. The etched cavity comes out larger than drawn by 4 um per side, ±1 um. The bond
holds to the cavity edge. Design stress in the diaphragm is limited to 300 MPa. The cavity floor carries 1 um pitch
dimples so that a diaphragm pressed on to the floor lets go.
Bond is plasma-activated, under vacuum, with a 300 C anneal. A cavity without a vent via is at 10 Pa or less after
bond.

--- page 2 of 2 ---
Alder Point Microsystems   AP-CSOI design guide rev 4.2   January 2026
page 2
4 Contacts
The contact set is one upper pad, floating, bridging two lower pads. Three 20 um bumps on the lower pads define
where metal meets metal. The lower thickness below includes the bump. Place the set within 50 um of the
diaphragm centre.
Metal
Lower, um
Upper, um
Remarks
Au
0.50
0.30
default
AuNi5
0.53
0.32
declare on run form
Ru on Au
0.45
0.28
declare on run form. Package must be purged
Thickness is held to ±0.03 um on the pair. Resistance, pull-off and cycling data for the three metals are in TN-118.
Minimum open gap between metals is 1.0 um.
5 Vent module
One via per cavity through the handle wafer, at least 250 um from the contact centre and at least 200 um inside the
cavity edge. The via opens on the back of the chip, so the die attach must leave it clear.
6 Layout rules
Rule
Subject
Value
R1
Shared-run cell
5.00 x 5.00 mm. Saw street takes 0.10 mm off each side
R2
Cavities per cell
one depth. Any number of cavities that meets R3 to R5
R3
Bond frame, drawn cavity edge to chip
edge
0.35 mm minimum, every side
R4
Pad shelf
0.25 mm along one side, between chip edge and bond frame
R5
Cavity to cavity
0.30 mm minimum
R6
Drawn dimensions
10 um grid for cavities, 1 um grid elsewhere
cell, 5.00 mm square
chip after saw
area open to cavities (R3, R4)
pad shelf, one side
Figure 2. Cell, plan view
7 Die attach and handling
Parts are shipped as sawn chips on tape. Alder Point does not recommend a die attach. Diaphragms of low stiffness
feel the package, and customers should check their own attach over temperature.
Run form items: layer option, cavity depth, drawn cavity outline, contact metal, vent via position and diameter.
```

## APM\_TN-118\_contact\_options.xlsx

[Open the file](inputs/APM_TN-118_contact_options.xlsx) · Excel workbook, 10 KB

**Sheet: Resistance vs force**

| Alder Point Microsystems  TN-118 rev 2  Contact option characterization, three-bump set (20 um bumps), dry N2 and 40 C / 90 %RH |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Resistance of the whole contact set at total force F, ohm. n = 40 sets per metal, 3.6 V open circuit, 5 uA. 'unstable' = more than 1 set in 40 over 1 kohm or intermittent. |   |   |   |   |   |   |
| Total force, uN | Au median | Au worst | AuNi5 median | AuNi5 worst | Ru median | Ru worst |
| 20 | 2.9 | 38 | unstable | unstable | unstable | unstable |
| 50 | 1.1 | 4.6 | 31 | unstable | unstable | unstable |
| 100 | 0.62 | 1.5 | 7.4 | 64 | unstable | unstable |
| 150 | 0.48 | 0.9 | 3.1 | 17 | 210 | unstable |
| 200 | 0.41 | 0.7 | 1.9 | 7.8 | 88 | unstable |
| 300 | 0.33 | 0.55 | 1.2 | 3.3 | 31 | 420 |
| 500 | 0.27 | 0.41 | 0.8 | 1.6 | 9.5 | 58 |
| 700 | 0.23 | 0.36 | 0.63 | 1.1 | 4.6 | 9.4 |
| 1000 | 0.2 | 0.31 | 0.52 | 0.9 | 3 | 5.7 |
| 2000 | 0.16 | 0.24 | 0.39 | 0.6 | 1.7 | 2.8 |
| 10000 | 0.09 | 0.13 | 0.2 | 0.29 | 0.7 | 1.1 |

**Sheet: Pull-off vs peak load**

| Pull-off force of the whole set after a single loading to the peak force shown, then 60 s dwell. n = 24 sets. Second loading to a lower force gives the same pull-off within scatter. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Peak force, mN | Au mean, mN | Au max, mN | AuNi5 mean, mN | AuNi5 max, mN | Ru mean, mN | Ru max, mN |
| 0.3 | 0.095 | 0.12 | 0.034 | 0.043 | 0.0073 | 0.0093 |
| 1 | 0.2 | 0.26 | 0.059 | 0.074 | 0.012 | 0.015 |
| 3 | 0.38 | 0.49 | 0.098 | 0.12 | 0.019 | 0.024 |
| 10 | 0.77 | 1 | 0.17 | 0.21 | 0.032 | 0.04 |
| 30 | 1.6 | 2 | 0.27 | 0.35 | 0.05 | 0.064 |
| 60 | 2.2 | 3 | 0.39 | 0.49 | 0.068 | 0.086 |
| 100 | 3.1 | 4.1 | 0.47 | 0.62 | 0.082 | 0.11 |
| 200 | 5 | 6.1 | 0.68 | 0.85 | 0.11 | 0.14 |
| Peak forces to 3 mN by MEMS force probe; 10 mN and above by nanoindenter on die-level coupons. |   |   |   |   |   |   |

**Sheet: Cycling**

| Cold-switched cycles at 0.5 mN to first reading above 100 ohm (5 % failure point) |   |   |
|---|---|---|
| Metal | Cycles | Remark |
| Au | 2100000 | failures were stuck closed |
| AuNi5 | 14000000 | resistance drift |
| Ru | 60000000 | resistance climbs after 1e6 in unpurged packages, brown film on bumps |

## APM\_metrology\_extract\_2026-04-09.xlsx

[Open the file](inputs/APM_metrology_extract_2026-04-09.xlsx) · Excel workbook, 12 KB

**Sheet: Device layer**

| Alder Point Microsystems - in-line metrology extract, process AP-CSOI, SOI25 option |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Device layer silicon thickness after all processing, um. FTIR reflectance, 9 sites per wafer, gauge repeatability 0.02 um. Extract pulled 09-Apr-2026. |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Wafer | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | Wafer mean |
| L2537 | W01 | 24.74 | 25.05 | 24.93 | 24.77 | 25.14 | 24.57 | 24.87 | 25.04 | 24.96 | 24.9 |
| L2537 | W02 | 24.73 | 24.49 | 24.96 | 24.75 | 24.72 | 24.65 | 24.79 | 24.92 | 24.74 | 24.75 |
| L2537 | W03 | 25.04 | 24.75 | 24.55 | 25.07 | 25.15 | 24.97 | 24.95 | 25.1 | 24.92 | 24.94 |
| L2537 | W04 | 24.89 | 24.59 | 24.64 | 24.91 | 24.9 | 24.95 | 24.53 | 25.04 | 25 | 24.83 |
| L2537 | W05 | 24.93 | 24.9 | 24.74 | 24.95 | 25.13 | 24.87 | 24.78 | 24.99 | 24.8 | 24.9 |
| L2537 | W06 | 24.82 | 24.84 | 24.82 | 24.86 | 24.85 | 24.81 | 24.9 | 24.97 | 24.7 | 24.84 |
| L2602 | W01 | 25.17 | 25.18 | 25.58 | 25.21 | 25.28 | 25.29 | 25.35 | 25.22 | 25.3 | 25.29 |
| L2602 | W02 | 25.09 | 25.01 | 25.1 | 25.3 | 25.33 | 25.13 | 25.36 | 25.27 | 25.12 | 25.19 |
| L2602 | W03 | 24.84 | 24.94 | 24.94 | 25.21 | 25.15 | 24.84 | 25.03 | 24.93 | 25.25 | 25.01 |
| L2602 | W04 | 24.81 | 25.04 | 25.11 | 25.12 | 25.02 | 25.08 | 25.1 | 25.24 | 25.26 | 25.09 |
| L2602 | W05 | 25.06 | 25.25 | 25.23 | 24.94 | 24.94 | 25.25 | 24.94 | 25.1 | 25.33 | 25.12 |
| L2602 | W06 | 25.16 | 25.18 | 24.61 | 24.85 | 24.97 | 25.2 | 24.99 | 24.86 | 25.42 | 25.03 |
| L2608 | W01 | 24.78 | 24.82 | 24.73 | 24.64 | 24.82 | 24.74 | 24.6 | 24.55 | 24.56 | 24.69 |
| L2608 | W02 | 24.57 | 24.65 | 24.84 | 24.61 | 24.73 | 24.47 | 24.49 | 24.72 | 24.78 | 24.65 |
| L2608 | W03 | 24.89 | 24.8 | 24.68 | 24.93 | 24.91 | 24.87 | 24.81 | 24.78 | 24.87 | 24.84 |
| L2608 | W04 | 24.46 | 24.5 | 24.81 | 24.5 | 24.38 | 24.65 | 24.61 | 24.54 | 24.69 | 24.57 |
| L2608 | W05 | 24.66 | 24.72 | 25.04 | 24.9 | 24.76 | 24.6 | 24.68 | 24.81 | 24.68 | 24.76 |
| L2608 | W06 | 24.84 | 24.7 | 24.78 | 24.51 | 24.61 | 24.97 | 24.5 | 24.9 | 24.88 | 24.74 |
| L2611 | W01 | 25.52 | 25.28 | 25.79 | 25.37 | 25.41 | 25.72 | 25.61 | 25.58 | 25.5 | 25.53 |
| L2611 | W02 | 25.28 | 25.55 | 25.21 | 25.31 | 25.38 | 25.16 | 25.33 | 25.4 | 25.32 | 25.33 |
| L2611 | W03 | 25.3 | 25.45 | 25.15 | 25.38 | 25.45 | 25.4 | 25.66 | 25.11 | 25.25 | 25.35 |
| L2611 | W04 | 25.4 | 25.38 | 25.47 | 25.48 | 25.46 | 25.39 | 25.42 | 25.74 | 25.3 | 25.45 |
| L2611 | W05 | 25.43 | 25.3 | 25.4 | 25.58 | 25.5 | 25.51 | 25.79 | 25.54 | 25.11 | 25.46 |
| L2611 | W06 | 25.23 | 25.44 | 25.49 | 25.45 | 25.37 | 25.24 | 25.26 | 25.33 | 25.24 | 25.34 |

**Sheet: Cavity depth**

| Cavity etch depth by step-height on drop-in structures, um. Target depth is the depth on the run form. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lot | Wafer | Target depth | Site N | Site E | Site S | Site W | Site C |
| L2537 | W01 | 3 | 3.04 | 3.03 | 2.98 | 3.09 | 3.08 |
| L2537 | W02 | 3 | 3.05 | 3.11 | 3.01 | 3.04 | 2.99 |
| L2537 | W03 | 3 | 2.97 | 3.01 | 3.14 | 3.08 | 2.98 |
| L2537 | W04 | 3 | 3.02 | 3 | 3.06 | 3.04 | 3.03 |
| L2537 | W05 | 3 | 3.09 | 2.95 | 3.06 | 3.02 | 3.04 |
| L2537 | W06 | 3 | 3.07 | 3.07 | 3.08 | 3.03 | 2.99 |
| L2602 | W01 | 2 | 2.13 | 2.07 | 1.99 | 2.07 | 2.06 |
| L2602 | W02 | 2 | 2.03 | 2.07 | 2.06 | 2.07 | 2.04 |
| L2602 | W03 | 4 | 4.07 | 4.02 | 4.05 | 4.04 | 4.04 |
| L2602 | W04 | 4 | 4.05 | 4.06 | 4.04 | 4 | 3.98 |
| L2602 | W05 | 5 | 4.96 | 5.03 | 5.02 | 5.02 | 5.05 |
| L2602 | W06 | 5 | 5.11 | 5.09 | 5.1 | 5.1 | 5.07 |
| L2608 | W01 | 3 | 3.1 | 3.01 | 3.03 | 3.04 | 2.98 |
| L2608 | W02 | 3 | 3.07 | 3.05 | 2.99 | 2.98 | 3.13 |
| L2608 | W03 | 3.5 | 3.51 | 3.46 | 3.52 | 3.55 | 3.49 |
| L2608 | W04 | 3.5 | 3.51 | 3.54 | 3.48 | 3.53 | 3.55 |
| L2608 | W05 | 4.5 | 4.52 | 4.63 | 4.49 | 4.62 | 4.64 |
| L2608 | W06 | 4.5 | 4.52 | 4.51 | 4.5 | 4.48 | 4.6 |
| L2611 | - |   | cavity wafers not yet started; depth is set by the run form |   |   |   |   |

**Sheet: Film monitors**

| Blanket film monitors, wafer-bow method. Tensile positive. |   |   |   |   |   |
|---|---|---|---|---|---|
| Lot | Retained oxide, um | Oxide stress, MPa | Top nitride, um | Nitride stress, MPa | Monitor wafer date |
| L2537 | 0.602 | -299 | 0.2 | 221 | 2025-08-19 |
| L2602 | 0.597 | -311 | 0.203 | 206 | 2026-01-22 |
| L2608 | 0.604 | -292 | 0.198 | 231 | 2026-02-26 |
| L2611 | 0.601 | -304 | 0.199 | 226 | 2026-04-02 |
| Oxide and nitride go on when the SOI wafer is prepared, ahead of cavity bond. Monitor uncertainty about +/-15 MPa. |   |   |   |   |   |

## Crawford\_pilot\_site\_notes.docx

[Open the file](inputs/Crawford_pilot_site_notes.docx) · Word document, 37 KB

#### Pilot sites, SW-100 Rev A, winter 25/26 - R. Crawford

Typed up from my book for Joan, 8 April. Data files are separate, one per site.

6-7 Nov. Installed all three. Brackets set with the stick, housing at mid-slot, same as the drawing. Checked each switch with a bucket before it went down, all three closed and opened.

25 Nov, HB-112. Node says closed. Looked down the hole, the pipe is less than half full. Pulled the switch, hosed it, put it back. Still closed. Opened by itself a few days later.

5 Dec, HB-127. Same story. Swapped the bracket in case the stick was off. Made no difference.

11-12 Jan. The big one. HB-140 went under. Ultrasonic was blind for half a day. When I got there on the 13th there was rag and grease on the ladder rungs up to 5.1 m over the invert, I put a tape on it. The node box had been under too. Wet outside, bone dry inside, so the gasket held.

18 Jan, HB-140. Water back down to normal. Switch closed. I think these contacts are sticking, that is what it looks like to me.

Late Feb. All three have been closed since about the 11th and have not let go. Before Christmas HB-112 and HB-127 used to open now and then, no pattern I could see. I got more calls on the dry days than the wet ones.

31 Mar. Pulled A2-03 (HB-112) and A2-07 (HB-140). Bernice ran them on the pressure pot with the cap off. A2-03 closed at 2.53 kPa and opened at 2.31. A2-07 closed at 2.70 but hung on until 1.95. She ran it three times, same each time. No grit in either one, gel looks clean.

General. Nobody wants to stay down there longer than they have to. The bracket has the slot and a scale scribed on it and it takes one wrench, so moving the housing is not the hard part. The hard part is me having to think about it.

## FW\_run\_26-2\_form\_due\_24\_April.eml

[Open the file](inputs/FW_run_26-2_form_due_24_April.eml) · email, 3 KB

```
From: Judy Hill <jhill@jonesfallsinstrument.com>
To: Joan Delgado <jdelgado@jonesfallsinstrument.com>
Cc: Duane Espinoza <despinoza@jonesfallsinstrument.com>
Date: Wed, 15 Apr 2026 15:52:10 -0400
Subject: FW: RE: run 26-2 - form due 24 April

Joan, Duane, forwarding the thread so it is in one place. PO 26-0331 covers one
5 x 5 cell, six wafers, vent module included in the price. Olga confirmed the
cell count closed on the 10th, so no buying our way to a bigger one.

Judy

-----Original Message-----
From: Olga Wright <owright@alderpointmicro.com>
Sent: Wednesday, April 15, 2026 2:31 PM
To: Judy Hill
Subject: RE: run 26-2 - form due 24 April

Hi Judy,

Form is due end of day Friday the 24th. You are on lot L2611, SOI25 start
material. SOI10 and SOI50 are open on 26-2 as well if Duane wants to move, same
price, tell me on the form. I need layer option, cavity depth, drawn diaphragm
diameter, contact metal and vent yes/no.

All three contact metals are the same price. Most people take the gold. It has
the lowest resistance of the three and Rev A was gold, so if I hear nothing I
will put gold. TN-118 has the numbers.

I attached the current metrology extract.

Olga Wright
Applications, Alder Point Microsystems

-----Original Message-----
From: Bernice Baker <bbaker@jonesfallsinstrument.com>
Sent: Tuesday, April 14, 2026 11:06 AM
To: Joan Delgado
Cc: Judy Hill; Andrea Okafor
Subject: RE: Rev B test

Every unit goes on the pressure pot for the leak check anyway, so I can ramp it
once and write down where it closes. Gauge is good to 0.03 kPa. The room is 22
to 24 C. I can laser a number on the housing if somebody tells me what number.
What I can't do is adjust a switch and run it again, or put it in the cold
chamber. That is a day per dozen.

Bernice

-----Original Message-----
From: Andrea Okafor <aokafor@jonesfallsinstrument.com>
Sent: Monday, April 13, 2026 9:18 AM
To: Joan Delgado
Cc: Bernice Baker; Judy Hill
Subject: RE: Rev B test

The pull-up on the wake line is one resistor and I can change its value up to
the day we order boards. No room for another IC. The budget sheet is current
apart from that line, which I carried over from Rev A.

Andrea

-----Original Message-----
From: Harold Alexander <halexander@middlebranchutility.com>
Sent: Friday, April 10, 2026 4:40 PM
To: Joan Delgado
Subject: pilot extension

Joan,

To repeat what I said on the call. A node that cries wolf is worse than no node,
the crews stop rolling. I can live with a lot of things but the 460 is the crown
of the pipe and it is what the reporting hangs on. If something about the
install has to change, tell me now while I can still write it into the crew
instructions for September.

Harold
```

## JFI-D-2208\_switch\_housing\_and\_bracket\_revC.pdf

[Open the file](inputs/JFI-D-2208_switch_housing_and_bracket_revC.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
JONES FALLS INSTRUMENT COMPANY   BALTIMORE, MD
SWITCH IN MANHOLE, ELEVATION
DWG JFI-D-2208  REV C
DRAWN D. PARKER   2025-09-22   DIMS IN mm
SHEET 1 OF 2
PIPE INVERT (0)
PIPE CROWN 457 (18 in PIPE, ALL PILOT SITES)
CHANNEL WALL
SW-100 HOUSING, SEE SHEET 2
2-CORE CABLE TO NODE
150 ±5  INVERT TO BRACKET PIN
62  PIN TO PORT FACE
SLOT, ±20 TRAVEL
NOTES
1. SET THE BRACKET PIN 150 ABOVE INVERT WITH SETTING STICK T-114.
2. FIT HOUSING WITH PIN AT MID-SLOT. DIMS SHOWN ARE MID-SLOT.
3. SLOT HAS 1 mm SCALE SCRIBED EACH WAY FROM MID-SLOT.
    UP ON THE SCALE RAISES THE HOUSING.
4. PORT FACES DOWN. CHECK PORT IS CLEAR OF THE CHANNEL.
5. TIE CABLE TO THE LADDER, NO LOOPS BELOW THE CROWN.
PILOT SITES (HEIGHTS ABOVE INVERT, m)
SITE
PIPE
RIM
UNDERSIDE OF NODE BOX
CABLE, m
HB-112
18 in PVC
3.35
2.80
3.5
HB-127
18 in VCP
4.70
4.10
5.0
HB-140
18 in VCP
5.60
4.65
5.5
ELEVATION TO SCALE APART FROM CABLE.

--- page 2 of 2 ---
JONES FALLS INSTRUMENT COMPANY   BALTIMORE, MD
SWITCH HOUSING, SECTION
DWG JFI-D-2208  REV C
DRAWN D. PARKER   2025-09-22   DIMS IN mm
SHEET 2 OF 2
CAP, O-RING AND BOND. FIT AT ROOM TEMPERATURE.
LEAK CHECK WITH HOUSING UNDER WATER, 60 kPa, 5 MIN
CABLE GLAND M12, 2-CORE PUR CABLE, NO AIR PATH
INTERIOR, DRY AIR, 190 cc LESS PARTS. TERMINALS ONLY.
CERAMIC HEADER, 1.0 HOLE ON CENTRE LINE
HOLE TO LINE UP WITH VENT VIA IN DIE
SW-100 DIE, DIAPHRAGM DOWN, RTV ALL ROUND
KEEP RTV OUT OF THE HOLE
PORT, FILLED FLUSH WITH SILICONE GEL, 0.97 g/cc
22 ±0.3
DIAPHRAGM
PORT FACE
NOTES
1. BODY ACETAL. CAP ACETAL. GLAND PLATED BRASS.
2. CAP STAYS ON FOR LIFE.
```

## JFI-REQ-0417\_issue\_B.docx

[Open the file](inputs/JFI-REQ-0417_issue_B.docx) · Word document, 37 KB

#### JFI-REQ-0417 SW-100 Rev B level switch element

Issue B, 7 April 2026. Owner: J. Delgado. Agreed with H. Alexander (Middle Branch Utility Services) on the 2 April call.

The SW-100 is the level switch in the R3 manhole node. It sits low in the sewer and wakes the node when the pipe surcharges. The node sleeps the rest of the time. There is no powered level sensor in the production node; the ultrasonic heads at the pilot sites are there for comparison only and come out in June.

##### Musts

| **No.** | **Requirement**                                                                                                                                                                                                           |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M-1     | Alarm at 460 mm water level above invert, within ±15 mm, for every installed node, all causes counted, water 5 to 28 °C, any day of the year.                                                                             |
| M-2     | Contact set at or below 10 ohm before the water has risen another 15 mm.                                                                                                                                                  |
| M-3     | Reopens before the water has fallen 40 mm below the level at which it closed. Holds for the life of the node. The end time of each event goes to the state.                                                               |
| M-4     | No damage and no change in alarm level after 6 m of water over the invert.                                                                                                                                                |
| M-5     | The element takes no power of its own. Average current in the switch loop, open and closed states both counted, no more than 1.0 µA at 3.6 V at any pilot site over a period like the one logged. Five years on one cell. |
| M-6     | The R3 node is certified intrinsically safe for Class I, Division 1, Group D. The switch must not reopen that certificate.                                                                                                |
| M-7     | One die per 5.00 × 5.00 mm cell on Alder Point run 26-2. The cell is bought and the size is fixed. No second mask spin in 2026.                                                                                           |

##### Wants

In no particular order. Musts win.

| **No.** | **Requirement**                                                                               |
|---------|-----------------------------------------------------------------------------------------------|
| W-1     | Keep the two-core cable and the capped, sealed housing of Rev A. Nothing open to the manhole. |
| W-2     | Every switch fitted at the same setting. No per-unit numbers for the field crew.              |
| W-3     | Keep the Rev A contact metal, which we already have bench and field data on.                  |
| W-4     | Keep the Rev A housing body and bracket (drawing JFI-D-2208).                                 |
| W-5     | No more than one added step in production test.                                               |

##### Volumes

60 nodes for the pilot extension in September, about 400 a year after that. Run 26-2 returns roughly 210 die.

## R3\_node\_current\_budget\_rev7.xlsx

[Open the file](inputs/R3_node_current_budget_rev7.xlsx) · Excel workbook, 7 KB

**Sheet: R3 budget**

| R3 node current budget, rev 7, A. Okafor, 13-Apr-2026 |   |   |   |   |
|---|---|---|---|---|
| Supply, V | 3.6 |   |   |   |
| Cell | AA Li-SOCl2, 2.4 Ah nameplate |   |   |   |
| Usable after temperature, pulse and self-discharge, Ah | 1.35 |   |   |   |
| Life, years | 5 |   |   |   |
| Average current available, uA | 30.8219 |   |   |   |
| Load | Value | Unit | Average, uA | Basis |
| MCU sleep | 1.9 | uA | 1.9 | measured, 10 boards |
| RTC | 0.3 | uA | 0.3 | data sheet max |
| Supervisor | 0.6 | uA | 0.6 | data sheet max |
| Battery sense divider | 0.4 | uA | 0.4 | measured |
| Daily heartbeat, LTE-M | 1440 | mC/day | 16.6667 | 180 mA for 8 s |
| Event messages, LTE-M | 720 | mC/day | 8.3333 | one at closing, one at reset, 0.25 events a day at the busiest site |
| Switch loop, closed | 0.36 | uA | 0.36 | from Rev A, pull-up and closed fraction below |
| Reserve | 1.5 | uA | 1.5 |   |
| Total |   |   | 30.06 |   |
| Margin, uA |   |   | 0.7619 |   |
| Wake line |   |   |   |   |
| Pull-up, ohm | 100000 |   |   | Rev A value |
| Closed fraction of the time | 0.01 |   |   | guess, from before the pilot |
| Wake input leakage, max, uA | 0.2 |   |   | flows from the line into the pin, 28 C |
| Cable and gland insulation, min, Mohm | 10 |   |   | core to core, after a year wet |
| Wake input high threshold, min | 2.52 | V |   | below this the node reads the switch as closed |
| Switch to ground, pull-up to supply. Closed = low. |   |   |   |   |

## SW-100\_RevA\_bench\_results.xlsx

[Open the file](inputs/SW-100_RevA_bench_results.xlsx) · Excel workbook, 12 KB

**Sheet: Trip 23C**

| SW-100 Rev A bench results - D. Parker |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Lot L2537, SOI25, cavity target 3.0 um, Au contacts, vent module. RTV die attach unless noted. Housing cap off, so both sides see the room; gauge pressure on the water side. Contact sensed on an R3 node input. |   |   |   |   |   |   |   |   |
| A1 = diaphragm drawn 2700 um dia, design trip 10.0 kPa.   A2 = drawn 3540 um dia, design trip 3.43 kPa. |   |   |   |   |   |   |   |   |
| Up-ramp to about 1.5x trip, 3 ramps averaged. Thickness from FTIR at the die site, depth from the nearest drop-in. |   |   |   |   |   |   |   |   |
| Serial | Wafer | Drawn dia, um | Device layer, um | Cavity depth, um | Trip, kPa gauge | Reset, kPa gauge | R closed, ohm | Note |
| A1-01 | W02 | 2700 | 24.78 | 3.07 | 8.445 | 7.998 | 0.32 |   |
| A1-02 | W02 | 2700 | 25.09 | 3.01 | 8.553 | 8.132 | 0.23 |   |
| A1-03 | W02 | 2700 | 24.51 | 2.99 | 7.898 | 7.458 | 0.26 |   |
| A1-04 | W03 | 2700 | 24.87 | 3 | 8.335 | 7.854 | 0.28 |   |
| A1-05 | W01 | 2700 | 24.8 | 3.08 | 8.539 | 8.153 | 0.32 |   |
| A1-06 | W05 | 2700 | 24.93 | 3.03 | 8.469 | 8.056 | 0.23 |   |
| A1-07 | W06 | 2700 | 24.88 | 3.04 | 8.526 | 8.146 | 0.25 |   |
| A1-08 | W03 | 2700 | 24.81 | 3.02 | 8.232 | 7.912 | 0.28 |   |
| A1-09 | W02 | 2700 | 24.71 | 3.03 | 8.253 | 7.81 | 0.25 |   |
| A1-10 | W05 | 2700 | 24.76 | 3.12 | 8.652 | 8.263 | 0.37 |   |
| A1-11 | W06 | 2700 | 25.05 | 3.06 | 8.735 | 8.356 | 0.36 |   |
| A1-12 | W04 | 2700 | 24.95 | 3.04 | 8.512 | 8.087 | 0.29 |   |
| A1-13 | W04 | 2700 | 24.97 | 3.01 | 8.465 | 8.075 | 0.36 |   |
| A1-14 | W02 | 2700 | 24.84 | 3 | 8.266 | 7.875 | 0.35 |   |
| A1-15 | W01 | 2700 | 25.05 | 2.98 | 8.403 | 7.971 | 0.27 |   |
| A1-16 | W02 | 2700 | 24.63 | 3.07 | 8.356 | 7.956 | 0.32 |   |
| A1-17 | W05 | 2700 | 24.61 | 2.98 | 7.914 | 7.548 | 0.3 |   |
| A1-18 | W03 | 2700 | 24.95 | 3 | 8.342 | 7.927 | 0.33 |   |
| A1-19 | W05 | 2700 | 24.99 | 2.95 | 8.192 | 7.783 | 0.35 | chip on saw edge, leak OK |
| A1-20 | W06 | 2700 | 24.48 | 3.08 | 8.212 | 7.754 | 0.27 |   |
| A1-21 | W04 | 2700 | 24.67 | 3.11 | 8.468 | 8.02 | 0.28 |   |
| A1-22 | W01 | 2700 | 24.81 | 2.99 | 8.215 | 7.788 | 0.25 |   |
| A1-23 | W05 | 2700 | 24.45 | 3.03 | 7.893 | 7.501 | 0.24 |   |
| A1-24 | W05 | 2700 | 24.52 | 3.04 | 8.062 | 7.603 | 0.3 |   |
| A2-01 | W04 | 3540 | 25.16 | 3.01 | 2.739 | 2.555 | 0.34 |   |
| A2-02 | W05 | 3540 | 24.72 | 3.05 | 2.642 | 2.478 | 0.3 |   |
| A2-03 | W05 | 3540 | 24.66 | 2.98 | 2.527 | 2.343 | 0.27 |   |
| A2-04 | W03 | 3540 | 25.2 | 2.98 | 2.721 | 2.537 | 0.29 |   |
| A2-05 | W01 | 3540 | 24.8 | 3.05 | 2.66 | 2.456 | 0.25 |   |
| A2-06 | W04 | 3540 | 24.79 | 3 | 2.611 | 2.434 | 0.36 |   |
| A2-07 | W02 | 3540 | 24.81 | 3.05 | 2.697 | 2.554 | 0.34 |   |
| A2-08 | W05 | 3540 | 25.08 | 3.09 | 2.837 | 2.676 | 0.27 |   |
| A2-09 | W04 | 3540 | 24.81 | 3.03 | 2.639 | 2.485 | 0.32 |   |
| A2-10 | W04 | 3540 | 25.01 | 3.05 | 2.753 | 2.572 | 0.28 |   |
| A2-11 | W01 | 3540 | 24.92 | 3.05 | 2.702 | 2.534 | 0.24 | cap weeping, repeated 14-Oct |
| A2-12 | W05 | 3540 | 25.01 | 3.09 | 2.773 | 2.583 | 0.33 |   |
| A2-13 | W02 | 3540 | 25.02 | 3.06 | 2.753 | 2.562 | 0.31 |   |
| A2-14 | W03 | 3540 | 25.09 | 2.98 | 2.691 | 2.549 | 0.25 |   |
| A2-15 | W05 | 3540 | 24.61 | 3.03 | 2.589 | 2.449 | 0.33 |   |
| A2-16 | W04 | 3540 | 24.56 | 3.12 | 2.671 | 2.507 | 0.38 |   |
| A2-17 | W03 | 3540 | 24.94 | 2.99 | 2.664 | 2.515 | 0.36 |   |
| A2-18 | W05 | 3540 | 25.04 | 2.96 | 2.668 | 2.514 | 0.26 |   |
| A2-19 | W05 | 3540 | 24.76 | 3.03 | 2.646 | 2.494 | 0.31 |   |
| A2-20 | W02 | 3540 | 24.87 | 3.13 | 2.793 | 2.629 | 0.33 |   |
| A2-21 | W01 | 3540 | 25.01 | 3 | 2.675 | 2.477 | 0.27 |   |
| A2-22 | W03 | 3540 | 24.78 | 3.03 | 2.625 | 2.452 | 0.22 |   |
| A2-23 | W01 | 3540 | 24.78 | 3.01 | 2.615 | 2.451 | 0.36 |   |
| A2-24 | W02 | 3540 | 25.06 | 3.09 | 2.792 | 2.646 | 0.31 |   |

**Sheet: Trip vs temperature**

| A2 parts in the chamber, trip kPa gauge, vented fixture. RTV = fluorosilicone, 0.15 mm bond line. EPX = filled epoxy, 150 C cure. |   |   |   |   |   |
|---|---|---|---|---|---|
| Serial | Die attach | 5 C | 14 C | 23 C | 30 C |
| A2-02 | RTV | 2.598 | 2.622 | 2.642 | 2.658 |
| A2-05 | RTV | 2.611 | 2.645 | 2.657 | 2.677 |
| A2-09 | RTV | 2.595 | 2.615 | 2.639 | 2.651 |
| A2-14 | RTV | 2.634 | 2.674 | 2.688 | 2.703 |
| A2-17 | RTV | 2.62 | 2.643 | 2.66 | 2.683 |
| A2-22 | RTV | 2.578 | 2.609 | 2.628 | 2.643 |
| A2-25 | EPX | 2.34 | 2.483 | 2.629 | 2.729 |
| A2-26 | EPX | 2.278 | 2.411 | 2.559 | 2.666 |
| A2-27 | EPX | 2.345 | 2.49 | 2.624 | 2.737 |
| A2-28 | EPX | 2.33 | 2.467 | 2.623 | 2.742 |
| A2-29 | EPX | 2.138 | 2.274 | 2.415 | 2.519 |
| A2-30 | EPX | 2.313 | 2.452 | 2.596 | 2.7 |
| Epoxy parts were made to see if we could drop the RTV step. Not shipped. |   |   |   |   |   |

**Sheet: Field allocation**

| Serial | Site | Cap fitted and sealed | Installed |
|---|---|---|---|
| A2-03 | HB-112 | 2025-10-29 | 2025-11-06 |
| A2-12 | HB-127 | 2025-10-29 | 2025-11-06 |
| A2-07 | HB-140 | 2025-10-29 | 2025-11-07 |

## site\_HB-112\_2025-11-10\_2026-03-29.csv

[Open the file](inputs/site_HB-112_2025-11-10_2026-03-29.csv) · CSV table, 459 KB

| # site HB-112  node R3  switch SW-100 Rev A s/n A2-03 |   |   |   |   |
|---|---|---|---|---|
| # level\_mm: ultrasonic | above invert at switch bracket. -1 = lost echo. 9999 = target inside blanking distance (water at or near the ultrasonic head) |   |   |   |
| # sw: 1 = closed |   |   |   |   |
| timestamp\_EST | level\_mm | water\_C | baro\_hPa | sw |
| 2025-11-10 00:00 | 179 | 18.3 | 1019.2 | 0 |
| 2025-11-10 00:15 | 177 | 18.2 | 1019.3 | 0 |
| 2025-11-10 00:30 | 181 | 18.1 | 1019.4 | 0 |
| 2025-11-10 00:45 | 174 | 18.0 | 1019.2 | 0 |
| 2025-11-10 01:00 | 172 | 18.0 | 1019.2 | 0 |
| 2025-11-10 01:15 | 170 | 18.1 | 1019.4 | 0 |
| 2025-11-10 01:30 | 170 | 18.0 | 1019.5 | 0 |
| 2025-11-10 01:45 | 169 | 18.1 | 1019.6 | 0 |
| 2025-11-10 02:00 | 164 | 18.1 | 1019.3 | 0 |
| 2025-11-10 02:15 | 163 | 18.1 | 1019.5 | 0 |
| 2025-11-10 02:30 | 154 | 18.2 | 1019.6 | 0 |
| 2025-11-10 02:45 | 156 | 18.2 | 1019.7 | 0 |
| 2025-11-10 03:00 | 160 | 18.1 | 1019.7 | 0 |
| 2025-11-10 03:15 | 153 | 18.0 | 1019.8 | 0 |
| 2025-11-10 03:30 | 152 | 18.1 | 1019.7 | 0 |
| 2025-11-10 03:45 | 162 | 18.0 | 1019.4 | 0 |
| 2025-11-10 04:00 | 160 | 18.0 | 1019.9 | 0 |
| 2025-11-10 04:15 | 168 | 18.0 | 1019.8 | 0 |
| 2025-11-10 04:30 | 165 | 18.1 | 1019.9 | 0 |
| 2025-11-10 04:45 | 177 | 18.0 | 1019.7 | 0 |
| 2025-11-10 05:00 | 173 | 18.1 | 1019.9 | 0 |
| 2025-11-10 05:15 | 179 | 17.9 | 1019.8 | 0 |
| 2025-11-10 05:30 | 188 | 18.1 | 1019.8 | 0 |
| 2025-11-10 05:45 | 191 | 18.0 | 1020.1 | 0 |
| 2025-11-10 06:00 | 200 | 18.0 | 1019.9 | 1 |
| 2025-11-10 06:15 | 207 | 17.9 | 1019.6 | 1 |
| 2025-11-10 06:30 | 212 | 18.0 | 1019.7 | 1 |
| 2025-11-10 06:45 | 216 | 18.1 | 1019.8 | 1 |
| 2025-11-10 07:00 | 223 | 18.1 | 1019.5 | 1 |
| 2025-11-10 07:15 | 229 | 18.0 | 1019.8 | 1 |
| 2025-11-10 07:30 | 234 | 18.0 | 1019.5 | 1 |
| 2025-11-10 07:45 | 241 | 17.9 | 1019.1 | 1 |
| 2025-11-10 08:00 | 232 | 17.9 | 1019.4 | 1 |
| 2025-11-10 08:15 | 242 | 17.7 | 1019.1 | 1 |
| 2025-11-10 08:30 | 245 | 17.8 | 1019.2 | 1 |
| 2025-11-10 08:45 | 241 | 17.7 | 1019.0 | 1 |
| 2025-11-10 09:00 | 242 | 17.9 | 1019.1 | 1 |
| 2025-11-10 09:15 | 237 | 17.9 | 1019.0 | 1 |
| 2025-11-10 09:30 | 238 | 17.9 | 1019.0 | 1 |
| 2025-11-10 09:45 | 228 | 17.8 | 1018.8 | 1 |
| 2025-11-10 10:00 | 236 | 17.7 | 1018.7 | 1 |
| 2025-11-10 10:15 | 222 | 17.6 | 1018.7 | 1 |
| 2025-11-10 10:30 | 218 | 17.7 | 1018.6 | 1 |
| 2025-11-10 10:45 | 210 | 17.8 | 1018.7 | 1 |
| 2025-11-10 11:00 | 214 | 17.8 | 1018.6 | 1 |
| 2025-11-10 11:15 | 211 | 17.7 | 1018.6 | 1 |
| 2025-11-10 11:30 | 213 | 17.5 | 1018.4 | 1 |
| 2025-11-10 11:45 | 212 | 17.8 | 1018.5 | 1 |
| 2025-11-10 12:00 | 217 | 17.8 | 1018.3 | 1 |
| 2025-11-10 12:15 | 211 | 17.7 | 1018.3 | 1 |
| 2025-11-10 12:30 | 212 | 17.8 | 1018.3 | 1 |
| 2025-11-10 12:45 | 212 | 17.9 | 1018.1 | 1 |
| 2025-11-10 13:00 | 206 | 18.0 | 1018.2 | 1 |
| 2025-11-10 13:15 | 205 | 18.0 | 1018.4 | 1 |
| 2025-11-10 13:30 | 207 | 18.1 | 1018.1 | 1 |
| 2025-11-10 13:45 | 206 | 18.2 | 1018.1 | 0 |

… (13,384 more rows in the original file)

## site\_HB-127\_2025-11-10\_2026-03-29.csv

[Open the file](inputs/site_HB-127_2025-11-10_2026-03-29.csv) · CSV table, 459 KB

| # site HB-127  node R3  switch SW-100 Rev A s/n A2-12 |   |   |   |   |
|---|---|---|---|---|
| # level\_mm: ultrasonic | above invert at switch bracket. -1 = lost echo. 9999 = target inside blanking distance (water at or near the ultrasonic head) |   |   |   |
| # sw: 1 = closed |   |   |   |   |
| timestamp\_EST | level\_mm | water\_C | baro\_hPa | sw |
| 2025-11-10 00:00 | 223 | 18.3 | 1019.5 | 0 |
| 2025-11-10 00:15 | 220 | 18.3 | 1019.4 | 0 |
| 2025-11-10 00:30 | 213 | 18.2 | 1019.2 | 0 |
| 2025-11-10 00:45 | 212 | 18.1 | 1019.2 | 0 |
| 2025-11-10 01:00 | 207 | 18.2 | 1019.6 | 0 |
| 2025-11-10 01:15 | 209 | 18.1 | 1019.5 | 0 |
| 2025-11-10 01:30 | 201 | 18.1 | 1019.3 | 0 |
| 2025-11-10 01:45 | 203 | 18.2 | 1019.6 | 0 |
| 2025-11-10 02:00 | 206 | 18.2 | 1019.8 | 0 |
| 2025-11-10 02:15 | 197 | 18.2 | 1019.4 | 0 |
| 2025-11-10 02:30 | 197 | 18.3 | 1019.8 | 0 |
| 2025-11-10 02:45 | 199 | 18.1 | 1019.4 | 0 |
| 2025-11-10 03:00 | 194 | 18.1 | 1019.7 | 0 |
| 2025-11-10 03:15 | 195 | 18.2 | 1019.6 | 0 |
| 2025-11-10 03:30 | 189 | 18.1 | 1019.8 | 0 |
| 2025-11-10 03:45 | 190 | 18.0 | 1019.9 | 0 |
| 2025-11-10 04:00 | 197 | 18.1 | 1019.7 | 0 |
| 2025-11-10 04:15 | 202 | 18.1 | 1019.9 | 0 |
| 2025-11-10 04:30 | 204 | 17.9 | 1019.7 | 0 |
| 2025-11-10 04:45 | 204 | 18.2 | 1019.8 | 0 |
| 2025-11-10 05:00 | 205 | 18.0 | 1019.9 | 0 |
| 2025-11-10 05:15 | 212 | 17.9 | 1019.6 | 0 |
| 2025-11-10 05:30 | 224 | 18.0 | 1019.9 | 1 |
| 2025-11-10 05:45 | 231 | 17.8 | 1019.8 | 1 |
| 2025-11-10 06:00 | 236 | 17.7 | 1019.8 | 1 |
| 2025-11-10 06:15 | 247 | 17.7 | 1019.8 | 1 |
| 2025-11-10 06:30 | 248 | 17.8 | 1019.8 | 1 |
| 2025-11-10 06:45 | 255 | 17.7 | 1019.5 | 1 |
| 2025-11-10 07:00 | 266 | 17.5 | 1019.6 | 1 |
| 2025-11-10 07:15 | 275 | 17.6 | 1019.4 | 1 |
| 2025-11-10 07:30 | 275 | 17.6 | 1019.5 | 1 |
| 2025-11-10 07:45 | 276 | 17.8 | 1019.4 | 1 |
| 2025-11-10 08:00 | 277 | 17.8 | 1019.2 | 1 |
| 2025-11-10 08:15 | 285 | 17.9 | 1019.1 | 1 |
| 2025-11-10 08:30 | 293 | 17.9 | 1019.2 | 1 |
| 2025-11-10 08:45 | 290 | 17.7 | 1019.2 | 1 |
| 2025-11-10 09:00 | 286 | 17.7 | 1019.0 | 1 |
| 2025-11-10 09:15 | 283 | 17.9 | 1019.0 | 1 |
| 2025-11-10 09:30 | 283 | 17.9 | 1018.7 | 1 |
| 2025-11-10 09:45 | 278 | 17.9 | 1019.1 | 1 |
| 2025-11-10 10:00 | 269 | 18.0 | 1018.8 | 1 |
| 2025-11-10 10:15 | 264 | 17.9 | 1018.7 | 1 |
| 2025-11-10 10:30 | 255 | 17.8 | 1018.8 | 1 |
| 2025-11-10 10:45 | 256 | 17.8 | 1018.4 | 1 |
| 2025-11-10 11:00 | 261 | 17.8 | 1018.2 | 1 |
| 2025-11-10 11:15 | 247 | 17.8 | 1018.6 | 1 |
| 2025-11-10 11:30 | 241 | 17.8 | 1018.4 | 1 |
| 2025-11-10 11:45 | 239 | 17.8 | 1018.3 | 1 |
| 2025-11-10 12:00 | 237 | 17.7 | 1018.3 | 1 |
| 2025-11-10 12:15 | 236 | 17.6 | 1018.4 | 1 |
| 2025-11-10 12:30 | 231 | 17.7 | 1018.3 | 1 |
| 2025-11-10 12:45 | 235 | 17.7 | 1018.2 | 1 |
| 2025-11-10 13:00 | 227 | 17.8 | 1018.1 | 1 |
| 2025-11-10 13:15 | 236 | 17.9 | 1018.2 | 1 |
| 2025-11-10 13:30 | 227 | 17.9 | 1018.3 | 1 |
| 2025-11-10 13:45 | 237 | 18.0 | 1017.9 | 1 |

… (13,384 more rows in the original file)

## site\_HB-140\_2025-11-10\_2026-03-29.csv

[Open the file](inputs/site_HB-140_2025-11-10_2026-03-29.csv) · CSV table, 459 KB

| # site HB-140  node R3  switch SW-100 Rev A s/n A2-07 |   |   |   |   |
|---|---|---|---|---|
| # level\_mm: ultrasonic | above invert at switch bracket. -1 = lost echo. 9999 = target inside blanking distance (water at or near the ultrasonic head) |   |   |   |
| # sw: 1 = closed |   |   |   |   |
| timestamp\_EST | level\_mm | water\_C | baro\_hPa | sw |
| 2025-11-10 00:00 | 261 | 18.3 | 1019.3 | 1 |
| 2025-11-10 00:15 | 259 | 18.3 | 1019.4 | 1 |
| 2025-11-10 00:30 | 259 | 18.2 | 1019.2 | 1 |
| 2025-11-10 00:45 | 243 | 18.1 | 1019.5 | 1 |
| 2025-11-10 01:00 | 242 | 18.1 | 1019.5 | 1 |
| 2025-11-10 01:15 | 235 | 17.9 | 1019.5 | 1 |
| 2025-11-10 01:30 | 232 | 18.1 | 1019.4 | 1 |
| 2025-11-10 01:45 | 229 | 18.2 | 1019.5 | 1 |
| 2025-11-10 02:00 | 232 | 18.2 | 1019.6 | 1 |
| 2025-11-10 02:15 | 230 | 18.2 | 1019.4 | 1 |
| 2025-11-10 02:30 | 232 | 18.3 | 1019.7 | 1 |
| 2025-11-10 02:45 | 220 | 18.0 | 1019.5 | 1 |
| 2025-11-10 03:00 | -1 | 18.1 | 1019.7 | 1 |
| 2025-11-10 03:15 | -1 | 18.2 | 1019.7 | 1 |
| 2025-11-10 03:30 | -1 | 18.1 | 1019.8 | 1 |
| 2025-11-10 03:45 | -1 | 18.0 | 1019.8 | 1 |
| 2025-11-10 04:00 | 220 | 18.1 | 1019.8 | 1 |
| 2025-11-10 04:15 | 222 | 18.0 | 1019.8 | 1 |
| 2025-11-10 04:30 | 228 | 18.0 | 1019.8 | 1 |
| 2025-11-10 04:45 | 233 | 17.8 | 1020.0 | 1 |
| 2025-11-10 05:00 | 240 | 18.0 | 1019.9 | 1 |
| 2025-11-10 05:15 | 244 | 17.8 | 1019.8 | 1 |
| 2025-11-10 05:30 | 244 | 17.9 | 1019.8 | 1 |
| 2025-11-10 05:45 | 254 | 17.8 | 1019.9 | 1 |
| 2025-11-10 06:00 | 258 | 17.7 | 1019.7 | 1 |
| 2025-11-10 06:15 | 264 | 18.0 | 1019.7 | 1 |
| 2025-11-10 06:30 | 273 | 17.8 | 1019.8 | 1 |
| 2025-11-10 06:45 | 280 | 17.6 | 1019.7 | 1 |
| 2025-11-10 07:00 | 288 | 17.5 | 1019.5 | 1 |
| 2025-11-10 07:15 | 296 | 17.6 | 1019.7 | 1 |
| 2025-11-10 07:30 | 301 | 17.5 | 1019.4 | 1 |
| 2025-11-10 07:45 | 308 | 17.4 | 1019.4 | 1 |
| 2025-11-10 08:00 | 308 | 17.5 | 1019.0 | 1 |
| 2025-11-10 08:15 | 305 | 17.5 | 1019.1 | 1 |
| 2025-11-10 08:30 | 315 | 17.5 | 1019.0 | 1 |
| 2025-11-10 08:45 | 310 | 17.6 | 1019.3 | 1 |
| 2025-11-10 09:00 | 313 | 17.5 | 1019.0 | 1 |
| 2025-11-10 09:15 | 306 | 17.6 | 1019.0 | 1 |
| 2025-11-10 09:30 | 308 | 17.7 | 1018.9 | 1 |
| 2025-11-10 09:45 | 301 | 17.7 | 1018.9 | 1 |
| 2025-11-10 10:00 | 292 | 17.9 | 1019.0 | 1 |
| 2025-11-10 10:15 | 290 | 17.8 | 1018.7 | 1 |
| 2025-11-10 10:30 | 290 | 17.9 | 1018.8 | 1 |
| 2025-11-10 10:45 | 281 | 17.8 | 1018.5 | 1 |
| 2025-11-10 11:00 | 275 | 17.8 | 1018.6 | 1 |
| 2025-11-10 11:15 | 274 | 17.7 | 1018.4 | 1 |
| 2025-11-10 11:30 | 270 | 17.6 | 1018.6 | 1 |
| 2025-11-10 11:45 | 262 | 17.6 | 1018.5 | 1 |
| 2025-11-10 12:00 | 262 | 17.7 | 1018.3 | 1 |
| 2025-11-10 12:15 | 263 | 17.8 | 1018.1 | 1 |
| 2025-11-10 12:30 | 251 | 17.7 | 1018.2 | 1 |
| 2025-11-10 12:45 | 257 | 17.8 | 1018.2 | 1 |
| 2025-11-10 13:00 | 256 | 17.8 | 1018.3 | 1 |
| 2025-11-10 13:15 | 256 | 17.6 | 1018.3 | 1 |
| 2025-11-10 13:30 | 253 | 17.7 | 1018.2 | 1 |
| 2025-11-10 13:45 | 250 | 17.7 | 1018.3 | 1 |

… (13,384 more rows in the original file)
