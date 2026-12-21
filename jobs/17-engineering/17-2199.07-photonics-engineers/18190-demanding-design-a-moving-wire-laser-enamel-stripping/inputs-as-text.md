# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AEL-07\_approved\_equipment\_list.xlsx

[Open the file](inputs/AEL-07_approved_equipment_list.xlsx) · Excel workbook, 12 KB

**Sheet: Lasers**

| Approved equipment list, laser machining, AEL-07 issue 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Purchasing, L. Nunez, 2 March 2026. Prices are delivered Columbia, US dollars, firm to 30 June 2026. Lead times from order. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Type | Wavelength (nm) | Rated mean power (W) | Max pulse energy (mJ) | Pulse rate range (kHz) | Pulse length (ns) | M2 (max) | Collimated beam 1/e2 dia. at output (mm) | Pulse energy stability (+/- %) | Electrical input at full power (kW) | Lead time (wk) | Unit price (USD) | Notes |
| L200 | Pulsed fiber, MOPA | 1064 | 200 | 1 | 10 to 1000 | 120 | 1.5 | 4 | 3 | 0.75 | 8 | 39800 | On Line 1. Air cooled. Bulk isolator fixed to the end of a 5 m fiber. |
| L500 | Pulsed fiber, MOPA | 1064 | 500 | 2 | 20 to 1000 | 120 | 3 | 5 | 3 | 1.9 | 12 | 86400 | Water cooled. Bulk isolator fixed to the end of a 5 m fiber. Full power from 250 kHz up. |
| L1000 | Pulsed fiber | 1064 | 1000 | 10 | 10 to 100 | 120 | 10 | 15 | 3 | 3.8 | 16 | 171500 | Water cooled. Full power only at 100 kHz. |
| C400 | CO2, pulsed slab | 10600 | 400 | 400 | 0.1 to 100 | 10000 to 100000 | 1.2 | 8 | 5 | 6.5 | 14 | 64000 | Needs its own optics in ZnSe. None on this list yet. |

**Sheet: Scan heads**

| Two-axis galvanometer scan heads |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Scan head price does not include the control card. One card per head. Cards follow a moving wire from the encoder. |   |   |   |   |   |   |   |   |
| Item | Aperture (mm) | Max mean power at 1064 nm (W) | Top marking rate (rad/s) | Body along beam (mm) | Body width along wire (mm) | Body depth (mm) | Unit price (USD) | Notes |
| SH14 | 14 | 300 | 45 | 180 | 112 | 124 | 9900 |   |
| SH20 | 20 | 750 | 30 | 210 | 125 | 150 | 14600 | On Line 1 |
| SH30 | 30 | 2000 | 20 | 265 | 170 | 190 | 21500 |   |
| SC-M |   |   |   |   |   |   | 4800 | Control card with encoder tracking, one per head |

**Sheet: Lenses**

| F-theta lenses, 1030 to 1090 nm, fused silica |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Field is the usable square at focus. Not telecentric. Fit any scan head above. |   |   |   |   |   |   |   |   |   |   |
| Item | Focal length (mm) | Usable field (mm x mm) | Front of lens to focus (mm) | Lens length (mm) | Housing diameter (mm) | Beam angle at edge of field (deg) | Focus flatness over field (+/- mm) | Focus shift with 450 W through lens (mm) | Unit price (USD) | Notes |
| F163 | 163 | 100 x 100 | 190 | 74 | 102 | 17 | 0.3 | 0.5 | 2900 |   |
| F254 | 254 | 160 x 160 | 289 | 80 | 112 | 17 | 0.5 | 0.8 | 3600 | On Line 1 |
| F330 | 330 | 220 x 220 | 384 | 92 | 120 | 17 | 0.6 | 1 | 4700 |   |

**Sheet: Turnaround SH20**

| SH20: time lost at the end of each scan line |   |   |   |
|---|---|---|---|
| Stop, step one line pitch, run up to speed the other way. Laser is gated off. Maker's data, checked on Line 1 at 3 m/s. |   |   |   |
| Scan speed at focus (m/s) | F163 (ms) | F254 (ms) | F330 (ms) |
| 1 | 0.299 | 0.281 | 0.274 |
| 1.5 | 0.324 | 0.297 | 0.286 |
| 2 | 0.348 | 0.313 | 0.298 |
| 2.5 | 0.373 | 0.329 | 0.311 |
| 3 | 0.397 | 0.344 | 0.323 |
| 3.5 | 0.422 | 0.36 | 0.335 |
| 4 | 0.446 | 0.376 | 0.347 |
| 4.5 | 0.471 | 0.392 | 0.359 |
| 5 | over limit | 0.407 | 0.371 |
| 5.5 | over limit | 0.423 | 0.383 |
| 6 | over limit | 0.439 | 0.395 |
| 6.5 | over limit | 0.455 | 0.408 |
| 7 | over limit | 0.47 | 0.42 |
| 7.5 | over limit | 0.486 | 0.432 |
| 8 | over limit | over limit | 0.444 |
| 8.5 | over limit | over limit | 0.456 |
| 9 | over limit | over limit | 0.468 |
| 9.5 | over limit | over limit | 0.48 |
| 10 | over limit | over limit | 0.492 |

**Sheet: Beam path**

| Expanders, switches, losses |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Expanders multiply the collimated beam diameter. Switches share one laser between heads, one head at a time; the idle port is closed and the beam cannot go to or come back from it. |   |   |   |   |   |   |
| Item | Description | Transmission | Change-over time (ms) | Max mean power (W) | Unit price (USD) | Notes |
| BE1.2 | Beam expander x1.2 | 0.985 |   | 1000 | 1650 | Fits between laser and switch |
| BE1.4 | Beam expander x1.4 | 0.985 |   | 1000 | 1650 |   |
| BE1.6 | Beam expander x1.6 | 0.985 |   | 1000 | 1650 |   |
| BE2.0 | Beam expander x2.0 | 0.985 |   | 1000 | 1650 | On Line 1 |
| BS2 | Beam switch, 1 in 2 out | 0.97 | 12 | 600 | 12400 | 260 x 180 x 120 mm |
| BS4 | Beam switch, 1 in 4 out | 0.955 | 15 | 1200 | 27500 | 420 x 240 x 140 mm |
| Loss | Scan head mirrors | 0.97 |   |   |   | SH14, SH20, SH30 |
| Loss | F-theta lens | 0.98 |   |   |   | F163, F254, F330 |
| Loss | Cover glass | 0.985 |   |   |   | Part of item CX1 |

**Sheet: Station hardware**

| Everything else |   |   |   |   |
|---|---|---|---|---|
| Budget items are from Cell 3 purchase orders, 2025, brought up to date. |   |   |   |   |
| Item | Description | Unit | Unit price (USD) | Notes |
| CX1 | Cover glass in quick-change drawer with air cross-jet | each head | 1950 |   |
| FN1 | Fume capture nozzle with duct drop | each head | 850 |   |
| FX1 | Fume extractor, 1800 m3/h, pre-filter, HEPA, activated carbon, spark trap | station | 33500 |   |
| HM1 | Head mount, 3-axis adjust, pinned | each head | 3900 |   |
| BD1 | Beam dump plate, black anodized, finned, 300 x 200 | each | 900 |   |
| GC1 | Ceramic roller wire guide, four-side | each | 3100 | 60 mm long along wire including bracket |
| EN1 | Measuring wheel encoder, pair, 1 um | station | 6400 | +/- 0.03 % of travel |
| EC1 | Laser enclosure, steel, interlocked doors, OD7 window | station | 44000 |   |
| WP1 | Wire port, labyrinth | each | 2700 |   |
| FR1 | Base frame, stress relieved | station | 29500 |   |
| PL1 | Safety PLC, I/O, panel | station | 27800 |   |
| CH1 | Chiller, 5 kW | station | 14900 |   |
| VI1 | Fluorescence camera check, 4 view | station | 24500 | ES-4417 M1 in-line check |

## CS-0192\_scan\_recipe\_format.txt

[Open the file](inputs/CS-0192_scan_recipe_format.txt) · text, 2 KB

```
CS-0192   SCAN RECIPE FILE FORMAT, SC-M CONTROL CARD
Controls Engineering, A. Cruz            Issue 3, 14 January 2026

1. FILE
   Plain CSV, comma separated, decimal point, one header row. Lines that start
   with # are comments, except the HEAD and FEED lines in section 2.
   One row is one scan line in one zone type. Units are mm, m/s, kHz, mJ.

2. SET-UP LINES (top of file, one per head, then one per feed speed)
   #HEAD,head,laser,axis_x_mm,roll_deg
       head         H1, H2, ...
       laser        A, B, ...
       axis_x_mm    where the lens axis meets the wire, measured along the wire
                    from the ST-030 datum on LY-0430 (datum is x = 0)
       roll_deg     direction the head sits from the wire, looking along the
                    wire from ST-020 toward ST-040. 0 is straight above,
                    positive is clockwise, 180 is straight below.
   #FEED,zone_type,wire_speed_mm_s

3. COLUMNS
   head             as above
   zone_type        S18 or S31 (nominal zone length in mm)
   line_no          1, 2, 3 ... in firing order across the wire
   u_mm             position of the line across the beam, measured square to the
                    lens axis. 0 is the wire centerline. Looking from the head
                    toward the wire with ST-040 on your right, positive is up.
   z_start_mm       start and end of the line along the wire, measured from the
   z_end_mm         middle of the zone. The card adds the wire movement.
   speed_m_s        scan speed at focus
   prf_khz          pulse rate
   pulse_mj         laser setting, at the laser output
   passes           how many times this line is fired

4. HOW THE CARD RUNS IT
   Pass 1 fires every line in line_no order, alternate directions. Pass 2 fires
   every line that has passes of 2 or more, and so on. End-of-line time follows
   the SH20 table in AEL-07. The card opens a head's window when the whole zone is
   inside the field and shuts it when the zone starts to leave.
   If two heads share a laser the card finishes one head's zone before it
   changes over. It does not split a zone.

5. EXAMPLE (Line 1, head 1, shortened)
   #HEAD,H1,A,450.0,0
   #FEED,S20,0
   head,zone_type,line_no,u_mm,z_start_mm,z_end_mm,speed_m_s,prf_khz,pulse_mj,passes
   H1,S20,1,-1.900,-10.00,10.00,3.0,200,1.00,5
   H1,S20,2,-1.850,10.00,-10.00,3.0,200,1.00,5
   H1,S20,3,-1.800,-10.00,10.00,3.0,200,1.00,5
```

## ES-4417\_revC\_strip\_station\_requirements.docx

[Open the file](inputs/ES-4417_revC_strip_station_requirements.docx) · Word document, 40 KB

#### Equipment requirement specification

Enamel strip station ST-030, hairpin line, Cell 4

| Item          | Detail                                                                                                                    |
|---------------|---------------------------------------------------------------------------------------------------------------------------|
| **Document**  | ES-4417 rev C, released 30 March 2026                                                                                     |
| **Owner**     | Alejandra Harris, Cell 4 project manager                                                                                  |
| **Agreed by** | Hector Garcia (winding product engineering), Dwight Rice (process lab), Roger Contreras (maintenance), Lisa Stevens (EHS) |
| **Product**   | 8-layer, 48-slot hairpin stator, part family 8L48S, wire WD-20871                                                         |
| **Build**     | In house, Central Manufacturing Engineering, Laser Process Equipment group                                                |

#### 1 What the station does

Wire comes off the coil, through the straightener (ST-020), past ST-030 and into the cutter (ST-040). ST-030 takes the enamel off all four sides and all four corners of the wire in short zones. ST-040 then shears each zone into two, so one zone makes the bare trailing end of one conductor and the bare leading end of the next. The bare ends are laser welded after the conductors are inserted and twisted.

A zone is therefore as long as the trailing strip of one conductor plus the leading strip of the next. The shear takes out no length. Conductor types, lengths and strip lengths are in the kit feed sequence file. Conductors run in that order and kits run back to back.

U types have two legs. L types are single-leg phase and neutral leads with a long terminal end.

#### 2 Must

All of these have to be met at the same time.

| No.     | Requirement                                                                                                                                                                                      |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **M1**  | Residue 5 % or less of as-received fluorescence at every point round the wire, corners included, at the greatest enamel build WD-20871 allows.                                                   |
| **M2**  | Copper loss 5 um or less. No remelt visible at x200.                                                                                                                                             |
| **M3**  | Edge taper 0.25 mm or less. Strip edge within +/- 0.35 mm of nominal along the wire. Edges on different sides of the wire within 0.40 mm of each other.                                          |
| **M4**  | Enamel that stays on: rise of 100 K or less, 2 mm from the edge.                                                                                                                                 |
| **M5**  | One full kit of 204 conductors in 225 s or less, sustained over three kits back to back.                                                                                                         |
| **M6**  | M1 to M5 hold when pulse energy has fallen to 90 % of the set value. That is the point at which maintenance cleans or changes glass and resets.                                                  |
| **M7**  | Wire does not stop while the line is running. The straightener leaves set marks if it does.                                                                                                      |
| **M8**  | Station fits the space on drawing LY-0430. Wire centerline, guards, column and neighboring stations stay where they are. Leave 120 mm clear behind each scan head for connectors and cable bend. |
| **M9**  | Class 1 laser product with the doors shut, in normal running.                                                                                                                                    |
| **M10** | Purchased equipment USD 540,000 or less. In-house labor, installation and spares are separate.                                                                                                   |
| **M11** | Equipment from the approved list AEL-07 only.                                                                                                                                                    |

#### 3 Should

Wanted, and worth giving something up for elsewhere. None of these overrides a Must.

| No.    | Requirement                                                                                               |
|--------|-----------------------------------------------------------------------------------------------------------|
| **S1** | Same wire speed through the whole kit, so that ST-040 and the bender after it run one set of cam timings. |
| **S2** | At least half rate with one laser out of service.                                                         |
| **S3** | Lasers, scan heads and lenses common with Line 1 (L200, SH20, F254), so one set of spares covers both.    |
| **S4** | Kit time of 176 s or less, for the 2028 volume.                                                           |

#### 4 Wire feed

The feed is a servo pinch drive at the straightener. Speed can be programmed against wire position from 100 to 500 mm/s. Acceleration and braking are limited to 3 m/s2. The buffer after ST-040 evens out changes of speed up to 60 s long.

Wire position in free air was logged in March with guides 480 mm apart. See the wire position file. Extra guides may touch the wire anywhere the beam does not work.

#### 5 Services at the station

| Service            | Available                                                              |
|--------------------|------------------------------------------------------------------------|
| **Electrical**     | 480 V, 3 phase, 60 A, plus 120 V, 20 A                                 |
| **Compressed air** | 6 bar, dry, oil free, 600 L/min                                        |
| **Cooling**        | No plant chilled water in this bay. Chiller to be part of the station. |
| **Exhaust**        | Roof duct connection, 250 mm, above the column. Filtered air only.     |
| **Network**        | Profinet to the cell PLC                                               |

#### 6 Acceptance

Three kits back to back with wire from the coil at the top of the build tolerance, glass dirtied or energy turned down to the M6 level. Forty zones sectioned, including at least twelve lead zones. Fluorescence on all zones. Space, guarding and laser class checked by EHS before the first kit.

#### 7 Changes

| Rev   | Date             | Change                                                                         |
|-------|------------------|--------------------------------------------------------------------------------|
| **A** | 12 January 2026  | First issue, 4.00 x 1.80 wire                                                  |
| **B** | 20 February 2026 | Wire changed to 5.00 x 1.80, WD-20871. Kit changed to 204 conductors.          |
| **C** | 30 March 2026    | M5 set at 225 s after the bender trial. M10 set. S4 moved from Must to Should. |

## LY-0430\_revA\_cell4\_ST-030\_space.dxf

[Open the file](inputs/LY-0430_revA_cell4_ST-030_space.dxf) · CAD drawing (DXF), 63 KB

```
Drawing with 82 objects on the layers 0, Defpoints, WIRE_CL, WIRE, EXISTING, STATION_SPACE, BUILDING, AISLE, DIM, TEXT, BORDER
Text in the drawing:
SPACE FOR ST-030
ST-020 STRAIGHTENER
OUTFEED GUIDE
ST-040 CUTTER
INFEED GUIDE
COLUMN C-14, 400 x 400
250 mm ROOF DUCT DROP ABOVE
AISLE LINE, FORK TRUCK ROUTE THIS SIDE
WIRE FEED
PLAN
DATUM x = 0
FLOOR
SPACE FOR ST-030
ST-020
ST-040
CABLE TRAY, UNDERSIDE 2350
ELEVATION FROM AISLE
COLUMN
AISLE SIDE
LOOKING FROM ST-020 TO ST-040
WIRE WIDE FACE LEVEL
NOTES
1. Dimensions in mm. Full size in model space.
2. Dashed outline is the limit for everything belonging to ST-030,
   doors shut, including guards and scan head service clearance.
3. Laser racks, chiller and fume extractor stand behind column C-14
   and are not shown. Fiber and duct run about 3 m.
4. Surveyed 12 March 2026. Guides at ST-020 and ST-040 are fixed.
5. Wire centerline 1150 above floor. Wide face level.
6. Doors may open into the aisle for service only.
KESSLING DRIVE SYSTEMS
Central Manufacturing Engineering, Columbia, SC
Cell 4 hairpin line, space for ST-030
Scale 1:20 at A1
LY-0430 rev A
Drawn A. Cruz
19 March 2026
Sheet 1 of 1
```

## PL-2603\_enamel\_ablation\_trials.xlsx

[Open the file](inputs/PL-2603_enamel_ablation_trials.xlsx) · Excel workbook, 20 KB

**Sheet: Read me**

- PL-2603  Enamel ablation trials on 5.00 x 1.80 wire
- Process Lab, Columbia.  D. Rice.  Trials run 9 to 27 February 2026, issued 6 March 2026
- Set-up for sheets 1 to 4: 500 W, 1064 nm, 120 ns evaluation unit (same model as item L500 on the approved list), x2.0 expander, 20 mm scan head, F254 lens.
- Pulse energies on every sheet were measured at the workpiece with the thermal head, after the cover glass. They are not the laser setting.
- The camera was out for calibration in February, so we have no direct spot measurement for sheets 1 to 4. Crater diameters are on sheet 1.
- Flat coupons: copper strip with a 0.30 mm cured build of the same PAI enamel, so that depth could be read before the copper showed. Depth is by profilometer, averaged over a 1 x 1 mm area, normal to the surface.
- Pulse pitch is scan speed / pulse rate. Line pitch is the distance between scan lines. Both are in the scan plane, that is square to the beam.
- Sheet 3: coupon tilted about the scan-line direction. Scan pattern unchanged, so the pitches stay as set in the scan plane.
- Residue is the fluorescence reading as a percentage of as-received enamel. ES-4417 allows 5 %. Readings under about 4 % are background.
- Sheet 5 used the camera (back on 23 Feb) and a mix of expanders and lenses to change the spot, with fluence, pulse pitch and line pitch held in proportion to the spot.
- Sheet 7: one zone stripped all round on real wire, about two seconds start to finish, thermocouple under the enamel 2 mm from the strip edge. Energy is everything delivered in the scan pattern, including what runs off the side of the wire.
- Sheet 8: 10.6 um work done on the old slab laser from Building 2. Not repeated.
- Depth grew in proportion to passes. We went to six passes on two coupons that are not listed and it still held. Nothing here was run on moving wire.
- Runs marked \* had the extraction hose off. I left them in.

**Sheet: 1 Craters**

| Crater diameter on enamel, beam square to surface |   |   |   |   |
|---|---|---|---|---|
| Isolated craters, microscope at x500. N = pulses on the same spot. |   |   |   |   |
| Crater | Pulses N | Pulse energy at work (mJ) | Diameter along x (um) | Diameter along y (um) |
| C001 | 1 | 0.08 | 24.1 | 23.7 |
| C002 | 1 | 0.08 | 24.1 | 24.2 |
| C003 | 1 | 0.08 | 24.1 | 24.5 |
| C004 | 1 | 0.1 | 41.8 | 41.6 |
| C005 | 1 | 0.1 | 42 | 41.9 |
| C006 | 1 | 0.1 | 41.9 | 42.4 |
| C007 | 1 | 0.12 | 52.5 | 53.1 |
| C008 | 1 | 0.12 | 52.4 | 51.1 |
| C009 | 1 | 0.12 | 51.9 | 52.4 |
| C010 | 1 | 0.15 | 63.1 | 63.2 |
| C011 | 1 | 0.15 | 63.5 | 64.4 |
| C012 | 1 | 0.15 | 62.6 | 62.4 |
| C013 | 1 | 0.18 | 70.6 | 71.2 |
| C014 | 1 | 0.18 | 70.5 | 70.7 |
| C015 | 1 | 0.18 | 70.1 | 69.9 |
| C016 | 1 | 0.22 | 76.7 | 77 |
| C017 | 1 | 0.22 | 78.1 | 76.5 |
| C018 | 1 | 0.22 | 78.7 | 81.1 |
| C019 | 1 | 0.26 | 83.2 | 82.1 |
| C020 | 1 | 0.26 | 82.5 | 80.4 |
| C021 | 1 | 0.26 | 84.2 | 82.1 |
| C022 | 1 | 0.3 | 87.3 | 87.2 |
| C023 | 1 | 0.3 | 86.9 | 88.1 |
| C024 | 1 | 0.3 | 87.9 | 87.6 |
| C025 | 1 | 0.35 | 90.1 | 90.6 |
| C026 | 1 | 0.35 | 89.6 | 88.9 |
| C027 | 1 | 0.35 | 90.4 | 88.9 |
| C028 | 1 | 0.4 | 96.6 | 97.2 |
| C029 | 1 | 0.4 | 95.1 | 96 |
| C030 | 1 | 0.4 | 95.9 | 95.2 |
| C031 | 1 | 0.46 | 98.9 | 99.1 |
| C032 | 1 | 0.46 | 98.6 | 101.9 |
| C033 | 1 | 0.46 | 98 | 96.6 |
| C034 | 1 | 0.52 | 102.8 | 102.9 |
| C035 | 1 | 0.52 | 104.2 | 103 |
| C036 | 1 | 0.52 | 102.7 | 100.5 |
| C037 | 1 | 0.6 | 105.9 | 107.8 |
| C038 | 1 | 0.6 | 106.2 | 106.1 |
| C039 | 1 | 0.6 | 107.5 | 110.1 |
| C040 | 10 | 0.08 | 45.8 | 46.3 |
| C041 | 10 | 0.08 | 45.7 | 45.3 |
| C042 | 10 | 0.08 | 46 | 46 |
| C043 | 10 | 0.1 | 56.4 | 55.7 |
| C044 | 10 | 0.1 | 57.6 | 59.1 |
| C045 | 10 | 0.1 | 56.3 | 55.8 |
| C046 | 10 | 0.12 | 66 | 66.2 |
| C047 | 10 | 0.12 | 64.9 | 65.8 |
| C048 | 10 | 0.12 | 65.4 | 65.9 |
| C049 | 10 | 0.15 | 73.3 | 73.1 |
| C050 | 10 | 0.15 | 74.7 | 74.9 |
| C051 | 10 | 0.15 | 72.1 | 71.8 |
| C052 | 10 | 0.18 | 80.2 | 78.9 |
| C053 | 10 | 0.18 | 78.6 | 78.6 |
| C054 | 10 | 0.18 | 78.8 | 79.4 |
| C055 | 10 | 0.22 | 84.9 | 86.6 |
| C056 | 10 | 0.22 | 87.6 | 89 |
| C057 | 10 | 0.22 | 88 | 88.9 |

… (21 more rows in the original file)

**Sheet: 2 Removal**

| Removal on flat enamel, beam square to surface |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Raster, alternate line direction. Coupon build 0.30 mm. |   |   |   |   |   |   |   |
| Run | Pulse energy at work (mJ) | Pulse rate (kHz) | Scan speed (m/s) | Pulse pitch (um) | Line pitch (um) | Passes | Depth removed (um) |
| R001 | 0.08 | 250 | 5 | 20 | 50 | 2 | 2.2 |
| R002 | 0.08 | 250 | 5 | 20 | 50 | 4 | 3.9 |
| R003 | 0.08 | 250 | 4 | 16 | 40 | 2 | 3.2 |
| R004 | 0.08 | 250 | 6.25 | 25 | 45 | 3 | 2.9 |
| R005 | 0.1 | 250 | 5 | 20 | 50 | 2 | 5.3 |
| R006 | 0.1 | 250 | 5 | 20 | 50 | 4 | 10.7 |
| R007 | 0.1 | 250 | 4 | 16 | 40 | 2 | 8.7 |
| R008 | 0.1 | 250 | 6.25 | 25 | 45 | 3 | 7.3 |
| R009 | 0.13 | 250 | 5 | 20 | 50 | 2 | 10.7 |
| R010 | 0.13 | 250 | 5 | 20 | 50 | 4 | 21.4 |
| R011 | 0.13 | 250 | 4 | 16 | 40 | 2 | 17.6 |
| R012 | 0.13 | 250 | 6.25 | 25 | 45 | 3 | 14.9 |
| R013 | 0.16 | 250 | 5 | 20 | 50 | 2 | 17.1 |
| R014 | 0.16 | 250 | 5 | 20 | 50 | 4 | 32.5 |
| R015 | 0.16 | 250 | 4 | 16 | 40 | 2 | 26 |
| R016 | 0.16 | 250 | 6.25 | 25 | 45 | 3 | 21.2 |
| R017\* | 0.2 | 250 | 5 | 20 | 50 | 2 | 19.2 |
| R018 | 0.2 | 250 | 5 | 20 | 50 | 4 | 46.9 |
| R019 | 0.2 | 250 | 4 | 16 | 40 | 2 | 36.8 |
| R020 | 0.2 | 250 | 6.25 | 25 | 45 | 3 | 32.3 |
| R021 | 0.24 | 250 | 5 | 20 | 50 | 2 | 31.8 |
| R022 | 0.24 | 250 | 5 | 20 | 50 | 4 | 63.7 |
| R023 | 0.24 | 250 | 4 | 16 | 40 | 2 | 49.8 |
| R024 | 0.24 | 250 | 6.25 | 25 | 45 | 3 | 43 |
| R025 | 0.28 | 250 | 5 | 20 | 50 | 2 | 36.8 |
| R026 | 0.28 | 250 | 5 | 20 | 50 | 4 | 72.2 |
| R027 | 0.28 | 250 | 4 | 16 | 40 | 2 | 60.5 |
| R028 | 0.28 | 250 | 6.25 | 25 | 45 | 3 | 50.8 |
| R029 | 0.32 | 250 | 5 | 20 | 50 | 2 | 43.3 |
| R030 | 0.32 | 250 | 5 | 20 | 50 | 4 | 86.1 |
| R031\* | 0.32 | 250 | 4 | 16 | 40 | 2 | 61.5 |
| R032 | 0.32 | 250 | 6.25 | 25 | 45 | 3 | 61.5 |
| R033 | 0.36 | 250 | 5 | 20 | 50 | 2 | 51.4 |
| R034 | 0.36 | 250 | 5 | 20 | 50 | 4 | 103 |
| R035 | 0.36 | 250 | 4 | 16 | 40 | 2 | 80.2 |
| R036 | 0.36 | 250 | 6.25 | 25 | 45 | 3 | 69.2 |
| R037 | 0.4 | 250 | 5 | 20 | 50 | 2 | 54.8 |
| R038 | 0.4 | 250 | 5 | 20 | 50 | 4 | 110.2 |
| R039 | 0.4 | 250 | 4 | 16 | 40 | 2 | 90.2 |
| R040 | 0.4 | 250 | 6.25 | 25 | 45 | 3 | 78.4 |
| R041 | 0.44 | 250 | 5 | 20 | 50 | 2 | 61.1 |
| R042 | 0.44 | 250 | 5 | 20 | 50 | 4 | 125.3 |
| R043 | 0.44 | 250 | 4 | 16 | 40 | 2 | 99.3 |
| R044 | 0.44 | 250 | 6.25 | 25 | 45 | 3 | 85.9 |
| R045 | 0.48 | 250 | 5 | 20 | 50 | 2 | 66.6 |
| R046 | 0.48 | 250 | 5 | 20 | 50 | 4 | 132.2 |
| R047 | 0.48 | 250 | 4 | 16 | 40 | 2 | 104.2 |
| R048 | 0.48 | 250 | 6.25 | 25 | 45 | 3 | 88.6 |

**Sheet: 3 Tilt**

| Tilted coupons |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Residue column is from a second set on real wire flats run to 12 passes at the same tilt. More passes did not bring the 60 degree and steeper ones down. |   |   |   |   |   |   |   |
| Run | Beam angle from surface normal (deg) | Pulse energy at work (mJ) | Pulse pitch (um) | Line pitch (um) | Passes | Depth removed (um) | Residue after 12 passes (%) |
| T01 | 0 | 0.4 | 20 | 50 | 4 | 111.4 | 2.4 |
| T02 | 0 | 0.4 | 20 | 50 | 4 | 120.8 | 2.2 |
| T03 | 0 | 0.4 | 20 | 50 | 4 | 117.7 | 2.4 |
| T04 | 15 | 0.4 | 20 | 50 | 4 | 110.4 | 2.7 |
| T05 | 15 | 0.4 | 20 | 50 | 4 | 106.5 | 2.6 |
| T06 | 15 | 0.4 | 20 | 50 | 4 | 106.9 | 2.7 |
| T07 | 30 | 0.4 | 20 | 50 | 4 | 96.3 | 2.6 |
| T08 | 30 | 0.4 | 20 | 50 | 4 | 99 | 2.2 |
| T09 | 30 | 0.4 | 20 | 50 | 4 | 92 | 2.9 |
| T10 | 40 | 0.4 | 20 | 50 | 4 | 86.1 | 2.6 |
| T11 | 40 | 0.4 | 20 | 50 | 4 | 87.7 | 2 |
| T12 | 40 | 0.4 | 20 | 50 | 4 | 85.4 | 2.9 |
| T13 | 45 | 0.4 | 20 | 50 | 4 | 79.8 | 2.4 |
| T14 | 45 | 0.4 | 20 | 50 | 4 | 75.9 | 2.8 |
| T15 | 45 | 0.4 | 20 | 50 | 4 | 78.6 | 2.6 |
| T16 | 50 | 0.4 | 20 | 50 | 4 | 67.9 | 2.6 |
| T17 | 50 | 0.4 | 20 | 50 | 4 | 67.3 | 2.7 |
| T18 | 50 | 0.4 | 20 | 50 | 4 | 68.5 | 2.7 |
| T19 | 55 | 0.4 | 20 | 50 | 4 | 59.3 | 3.3 |
| T20 | 55 | 0.4 | 20 | 50 | 4 | 62.2 | 3.6 |
| T21 | 55 | 0.4 | 20 | 50 | 4 | 57.2 | 3.4 |
| T22 | 60 | 0.4 | 20 | 50 | 4 | 48.3 | 9.7 |
| T23 | 60 | 0.4 | 20 | 50 | 4 | 50.4 | 11.7 |
| T24 | 60 | 0.4 | 20 | 50 | 4 | 48 | 12.1 |
| T25 | 65 | 0.4 | 20 | 50 | 4 | 37.3 | 18.6 |
| T26 | 65 | 0.4 | 20 | 50 | 4 | 35.8 | 18.9 |
| T27 | 65 | 0.4 | 20 | 50 | 4 | 37.7 | 20.2 |
| T28 | 70 | 0.4 | 20 | 50 | 4 | 24.6 | 39.3 |
| T29 | 70 | 0.4 | 20 | 50 | 4 | 24 | 32 |
| T30 | 70 | 0.4 | 20 | 50 | 4 | 25.7 | 39.3 |

**Sheet: 4 Bare copper**

| Bare copper under the same raster, beam square to surface |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| What happens to copper that is already clean while the rest of the pattern finishes. |   |   |   |   |   |   |
| Run | Pulse energy at work (mJ) | Pulse pitch (um) | Line pitch (um) | Passes over bare copper | Copper loss (um) | Remelt visible at x200 |
| B01 | 0.28 | 20 | 50 | 2 | 0.3 | no |
| B02 | 0.28 | 20 | 50 | 5 | 0.4 | no |
| B03 | 0.28 | 20 | 50 | 10 | 0.6 | no |
| B04 | 0.34 | 20 | 50 | 2 | 0.3 | no |
| B05 | 0.34 | 20 | 50 | 5 | 0.4 | no |
| B06 | 0.34 | 20 | 50 | 10 | 0.6 | no |
| B07 | 0.38 | 20 | 50 | 2 | 0.3 | no |
| B08 | 0.38 | 20 | 50 | 5 | 0.4 | no |
| B09 | 0.38 | 20 | 50 | 10 | 0.6 | no |
| B10 | 0.41 | 20 | 50 | 2 | 0.3 | no |
| B11 | 0.41 | 20 | 50 | 5 | 0.4 | no |
| B12 | 0.41 | 20 | 50 | 10 | 0.6 | no |
| B13 | 0.42 | 20 | 50 | 2 | 0.3 | no |
| B14 | 0.42 | 20 | 50 | 5 | 0.4 | no |
| B15 | 0.42 | 20 | 50 | 10 | 0.6 | no |
| B16 | 0.44 | 20 | 50 | 2 | 1.2 | yes |
| B17 | 0.44 | 20 | 50 | 5 | 1.4 | yes |
| B18 | 0.44 | 20 | 50 | 10 | 2.2 | yes |
| B19 | 0.47 | 20 | 50 | 2 | 1.6 | yes |
| B20 | 0.47 | 20 | 50 | 5 | 3.6 | yes |
| B21 | 0.47 | 20 | 50 | 10 | 4.5 | yes |
| B22 | 0.52 | 20 | 50 | 2 | 2.7 | yes |
| B23 | 0.52 | 20 | 50 | 5 | 6.3 | yes |
| B24 | 0.52 | 20 | 50 | 10 | 9.8 | yes |
| B25 | 0.6 | 20 | 50 | 2 | 4.3 | yes |
| B26 | 0.6 | 20 | 50 | 5 | 8.1 | yes |
| B27 | 0.6 | 20 | 50 | 10 | 14.7 | yes |

**Sheet: 5 Spot size**

| Same peak fluence, different spot |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Spot is 1/e2 diameter from the camera. Edge taper is full enamel to bare copper, along the wire. |   |   |   |   |   |   |
| Run | Spot diameter (um) | Peak fluence (J/cm2) | Pulse pitch (um) | Line pitch (um) | Depth per pass (um) | Edge taper (mm) |
| S01 | 103 | 9.2 | 15.4 | 46.4 | 38.8 | 0.085 |
| S02 | 134 | 9.2 | 20.1 | 60.3 | 37.5 | 0.108 |
| S03 | 168 | 9.2 | 25.2 | 75.6 | 37.4 | 0.142 |
| S04 | 192 | 9.2 | 28.8 | 86.4 | 37.9 | 0.16 |
| S05 | 224 | 9.2 | 33.6 | 100.8 | 38.1 | 0.186 |
| S06 | 268 | 9.2 | 40.2 | 120.6 | 36.4 | 0.223 |
| S07 | 300 | 9.2 | 45 | 135 | 39.1 | 0.248 |
| S08 | 350 | 9.2 | 52.5 | 157.5 | 39.3 | 0.288 |
| S09 | 400 | 9.2 | 60 | 180 | 38.3 | 0.331 |

**Sheet: 6 Pitch limits**

| How close and how far apart |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pitches as a fraction of the 1/e2 spot diameter. |   |   |   |   |   |   |
| Run | Varied | Pulse pitch / spot | Line pitch / spot | Char width at strip edge (mm) | Depth variation across lines (%) | Verdict |
| P01 | pulse pitch | 0.05 | 0.45 | 0.28 | - | reject, black edge |
| P02 | pulse pitch | 0.07 | 0.45 | 0.22 | - | reject, black edge |
| P03 | pulse pitch | 0.08 | 0.45 | 0.15 | - | reject, black edge |
| P04 | pulse pitch | 0.09 | 0.45 | 0.1 | - | reject, black edge |
| P05 | pulse pitch | 0.1 | 0.45 | 0.04 | - | ok |
| P06 | pulse pitch | 0.12 | 0.45 | 0.03 | - | ok |
| P07 | pulse pitch | 0.15 | 0.45 | 0.03 | - | ok |
| P08 | pulse pitch | 0.2 | 0.45 | 0.02 | - | ok |
| P09 | line pitch | 0.15 | 0.3 | 0.03 | 3 | ok |
| P10 | line pitch | 0.15 | 0.4 | 0.03 | 4 | ok |
| P11 | line pitch | 0.15 | 0.45 | 0.03 | 5 | ok |
| P12 | line pitch | 0.15 | 0.5 | 0.03 | 7 | ok |
| P13 | line pitch | 0.15 | 0.55 | 0.03 | 12 | reject, stripes left |
| P14 | line pitch | 0.15 | 0.6 | 0.03 | 20 | reject, stripes left |
| P15 | line pitch | 0.15 | 0.7 | 0.03 | 30 | reject, stripes left |

**Sheet: 7 Edge heat**

| Temperature rise in the enamel that stays on |   |   |   |   |   |
|---|---|---|---|---|---|
| Start temperature 23 C. |   |   |   |   |   |
| Run | Zone length (mm) | Energy delivered, all sides (J) | Energy per mm of zone (J/mm) | Peak rise 2 mm from edge (K) | Edge condition |
| H01 | 18 | 216 | 12 | 27 | ok |
| H02 | 31 | 372 | 12 | 26 | ok |
| H03 | 18 | 324 | 18 | 39 | ok |
| H04 | 31 | 558 | 18 | 39 | ok |
| H05 | 18 | 432 | 24 | 51 | ok |
| H06 | 31 | 744 | 24 | 53 | ok |
| H07 | 18 | 540 | 30 | 67 | ok |
| H08 | 31 | 930 | 30 | 67 | ok |
| H09 | 18 | 648 | 36 | 77 | ok |
| H10 | 31 | 1116 | 36 | 78 | ok |
| H11 | 18 | 756 | 42 | 88 | ok |
| H12 | 31 | 1302 | 42 | 92 | ok |
| H13 | 18 | 864 | 48 | 105 | enamel lifts at edge |
| H14 | 31 | 1488 | 48 | 107 | enamel lifts at edge |
| H15 | 18 | 972 | 54 | 113 | enamel lifts at edge |
| H16 | 31 | 1674 | 54 | 120 | enamel lifts at edge |
| H17 | 18 | 1080 | 60 | 123 | enamel lifts at edge |
| H18 | 31 | 1860 | 60 | 138 | enamel lifts at edge |

**Sheet: 8 CO2 10.6 um**

| 10.6 um pulsed, flats only, beam square to surface |   |   |   |   |   |
|---|---|---|---|---|---|
| Fast and leaves the copper alone. Film of about 2 um stays whatever we do; one clean-up pass at 1064 nm took it to background. |   |   |   |   |   |
| Run | Mean power (W) | Passes | Depth removed (um) | Residue (%) | Copper |
| G01 | 150 | 1 | 61 | 48 | no change to copper |
| G02 | 150 | 2 | 108 | 11 | no change to copper |
| G03 | 150 | 3 | to copper | 8.4 | no change to copper |
| G04 | 250 | 1 | 97 | 17 | no change to copper |
| G05 | 250 | 2 | to copper | 7.9 | no change to copper |
| G06 | 250 | 4 | to copper | 7.6 | no change to copper |
| G07 | 250 | 8 | to copper | 7.4 | no change to copper |
| G08 | 400 | 1 | to copper | 8.8 | no change to copper |
| G09 | 400 | 4 | to copper | 7.7 | no change to copper |
| G10 | 400 | 10 | to copper | 7.5 | no change to copper |

## RE\_Line\_1\_stripper\_2025\_failures.eml

[Open the file](inputs/RE_Line_1_stripper_2025_failures.eml) · email, 2 KB

```
From: Roger Contreras <roger.contreras@kesslingdrive.com>
To: Carolyn Maldonado <carolyn.maldonado@kesslingdrive.com>
Cc: Hassan Novak <hassan.novak@kesslingdrive.com>, Lisa Stevens <lisa.stevens@kesslingdrive.com>, Dwight Rice <dwight.rice@kesslingdrive.com>
Date: Wed, 08 Apr 2026 15:42:10 -0400
Subject: RE: Line 1 stripper, what went wrong in 2025

Carolyn,

Here's what I have from the work orders.

Line 1 is two L200s, one head each. Head 1 is above the wire and head 2 is
straight below it, both F254. Wire stops for the strip, the pair does the two
wide faces, then the wire turns a quarter turn in the gripper and they do the
edges. No good for Cell 4, I know, since you can't turn a moving wire.

WO 118204, 11 March 2025. Laser 2 down, no output. Isolator burned. Swapped
the laser, $39,800.
WO 121377, 2 September 2025. Same laser position, same failure, six months
later. Laser 1 has never had one, and it has more hours.

The maker's report for both says light came back up the beam path and burned
the output face of the isolator. They say it is our bare copper, and that we
should turn the power down on head 2. I turned it down 15 % after the second
one. It hasn't failed since. But the same week I changed the order so head 2's
shutter is shut while head 1 does its edge passes. Before that it sat open
waiting its turn. So I don't know which one fixed it.

Glass: head 2, the one looking up, gets a glass change every 2 shifts. Head 1
goes 9 or 10. Brown flakes mostly.

We also had the front window go dark in August from the smoke. The filter was
a plain pre-filter at that time. Operators complained about the smell.

Roger


> From: Lisa Stevens
> Sent: Tuesday, April 7, 2026 9:05 AM
> To: Carolyn Maldonado
> Subject: RE: Line 1 stripper, what went wrong in 2025
>
> For Cell 4 I need two things from your designer in writing before I'll sign.
> How the box stays Class 1 with wire running in one end and out the other,
> and what is in the smoke when this enamel burns and how it is caught.
> The datasheet only says "PAI, class 220". I don't want "fumes will be
> extracted".
>
> Lisa

> From: Carolyn Maldonado
> Sent: Monday, April 6, 2026 4:48 PM
> To: Roger Contreras; Lisa Stevens; Dwight Rice
> Subject: Line 1 stripper, what went wrong in 2025
>
> Before we start on ST-030 I'd like the list of what hurt us on Line 1.
> Failures, cost, anything you change too often.
>
> Carolyn
```

## WD-20871\_rev\_B\_magnet\_wire.pdf

[Open the file](inputs/WD-20871_rev_B_magnet_wire.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
KESSLING DRIVE SYSTEMS
Columbia, SC   Winding Product Engineering
Rectangular magnet wire 5.00 x 1.80
Copper, PAI enamel, class 220
WD-20871  rev B
Drawn H. Garcia
17 February 2026
Sheet 1 of 2      mm
5.00 ±0.03  copper
5.26 max over enamel
1.80 ±0.03  copper
2.06 max over enamel
R 0.60 ±0.05 copper, 4 corners
Enamel at corner, note 3
Enamel on flats, note 2
NOTES
1.  Copper Cu-ETP, soft. Section shown 20:1.
2.  Enamel build on flats 0.105 ±0.010 per side.
3.  Enamel build at corners, at 45°, 0.120 +0.020 / -0.025.
4.  Enamel polyamide-imide, multi-coat, thermal class 220. Clear amber.
5.  Build is checked on four flats and four corners, two sections per coil.
6.  Twist on coil 3° per meter or less before straightening.
7.  Camber after ST-020 0.4 mm per meter or less.

--- page 2 of 2 ---
KESSLING DRIVE SYSTEMS
Columbia, SC   Winding Product Engineering
Rectangular magnet wire 5.00 x 1.80
Copper, PAI enamel, class 220
WD-20871  rev B
Drawn H. Garcia
Sheet 2 updated 27 March 2026
Sheet 2 of 2      mm
Enamel build by coil, incoming inspection, January to March 2026 (mm)
Coil
Section
Top
Bottom
Left
Right
Corner TL
Corner TR
Corner BR
Corner BL
7688-A
1
0.108
0.107
0.107
0.104
0.124
0.131
0.132
0.130
2
0.106
0.107
0.105
0.107
0.124
0.134
0.127
0.123
7688-C
1
0.101
0.098
0.103
0.105
0.123
0.123
0.126
0.125
2
0.100
0.104
0.102
0.100
0.128
0.124
0.120
0.128
7702-A
1
0.108
0.107
0.109
0.110
0.134
0.140
0.137
0.135
2
0.110
0.104
0.107
0.106
0.140
0.139
0.134
0.133
7702-B
1
0.109
0.111
0.110
0.109
0.134
0.137
0.132
0.130
2
0.109
0.112
0.109
0.109
0.132
0.124
0.130
0.140
7715-A
1
0.106
0.107
0.104
0.105
0.138
0.126
0.130
0.126
2
0.103
0.108
0.108
0.106
0.128
0.133
0.140
0.134
7715-D
1
0.115
0.110
0.112
0.114
0.135
0.131
0.135
0.134
2
0.113
0.114
0.112
0.112
0.125
0.133
0.140
0.128
7731-A
1
0.104
0.105
0.110
0.107
0.118
0.115
0.121
0.122
2
0.102
0.104
0.109
0.105
0.128
0.116
0.118
0.123
7731-B
1
0.110
0.107
0.108
0.107
0.119
0.117
0.117
0.119
2
0.107
0.114
0.108
0.110
0.122
0.120
0.124
0.118
7744-A
1
0.106
0.107
0.108
0.108
0.128
0.128
0.129
0.124
2
0.107
0.111
0.106
0.106
0.129
0.122
0.136
0.127
7744-C
1
0.108
0.109
0.108
0.105
0.136
0.130
0.135
0.129
2
0.108
0.109
0.108
0.103
0.134
0.134
0.130
0.131
All coils accepted. H. Garcia, 27 March 2026
```

## kit\_8L48S\_feed\_sequence.csv

[Open the file](inputs/kit_8L48S_feed_sequence.csv) · CSV table, 8 KB

| seq | piece\_id | type | developed\_length\_mm | strip\_leading\_end\_mm | strip\_trailing\_end\_mm | legs | inserter\_nest |
|---|---|---|---|---|---|---|---|
| 1 | U-A-01 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-01 |
| 2 | U-A-02 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-02 |
| 3 | U-A-03 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-03 |
| 4 | U-A-04 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-04 |
| 5 | U-A-05 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-05 |
| 6 | U-A-06 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-06 |
| 7 | U-A-07 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-07 |
| 8 | U-A-08 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-08 |
| 9 | U-A-09 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-09 |
| 10 | U-A-10 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-10 |
| 11 | U-A-11 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-11 |
| 12 | U-A-12 | U-A | 392.0 | 9.0 | 9.0 | 2 | N01-12 |
| 13 | U-A-13 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-01 |
| 14 | U-A-14 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-02 |
| 15 | U-A-15 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-03 |
| 16 | U-A-16 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-04 |
| 17 | U-A-17 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-05 |
| 18 | U-A-18 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-06 |
| 19 | U-A-19 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-07 |
| 20 | U-A-20 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-08 |
| 21 | U-A-21 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-09 |
| 22 | U-A-22 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-10 |
| 23 | U-A-23 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-11 |
| 24 | U-A-24 | U-A | 392.0 | 9.0 | 9.0 | 2 | N02-12 |
| 25 | U-A-25 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-01 |
| 26 | U-A-26 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-02 |
| 27 | U-A-27 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-03 |
| 28 | U-A-28 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-04 |
| 29 | U-A-29 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-05 |
| 30 | U-A-30 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-06 |
| 31 | U-A-31 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-07 |
| 32 | U-A-32 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-08 |
| 33 | U-A-33 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-09 |
| 34 | U-A-34 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-10 |
| 35 | U-A-35 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-11 |
| 36 | U-A-36 | U-A | 392.0 | 9.0 | 9.0 | 2 | N03-12 |
| 37 | U-A-37 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-01 |
| 38 | U-A-38 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-02 |
| 39 | U-A-39 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-03 |
| 40 | U-A-40 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-04 |
| 41 | U-A-41 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-05 |
| 42 | U-A-42 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-06 |
| 43 | U-A-43 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-07 |
| 44 | U-A-44 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-08 |
| 45 | U-A-45 | U-A | 392.0 | 9.0 | 9.0 | 2 | N04-09 |
| 46 | U-B-01 | U-B | 408.0 | 9.0 | 9.0 | 2 | N04-10 |
| 47 | U-B-02 | U-B | 408.0 | 9.0 | 9.0 | 2 | N04-11 |
| 48 | U-B-03 | U-B | 408.0 | 9.0 | 9.0 | 2 | N04-12 |
| 49 | U-B-04 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-01 |
| 50 | U-B-05 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-02 |
| 51 | U-B-06 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-03 |
| 52 | U-B-07 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-04 |
| 53 | U-B-08 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-05 |
| 54 | U-B-09 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-06 |
| 55 | U-B-10 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-07 |
| 56 | U-B-11 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-08 |
| 57 | U-B-12 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-09 |
| 58 | U-B-13 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-10 |
| 59 | U-B-14 | U-B | 408.0 | 9.0 | 9.0 | 2 | N05-11 |

… (145 more rows in the original file)

## wire\_position\_2026-03-18.csv

[Open the file](inputs/wire_position_2026-03-18.csv) · CSV table, 53 KB

| # Cell 4 feed unit on the bench | 5.00 x 1.80 wire | coil 7731-B | guides 480 mm apart | sensor at mid-span |
|---|---|---|---|---|
| # side\_mm = across the wide face | height\_mm = across the narrow face | twist\_deg = roll about the wire axis |   |   |
| # logged by R. Contreras 18 March 2026. Nothing tried with guides further apart. |   |   |   |   |
| feed\_mm\_s | t\_s | side\_mm | height\_mm | twist\_deg |
| 100 | 0.0000 | -0.021 | -0.035 | 1.12 |
| 100 | 0.0125 | -0.001 | -0.037 | 1.23 |
| 100 | 0.0250 | -0.005 | -0.040 | 0.92 |
| 100 | 0.0375 | -0.016 | -0.039 | 1.08 |
| 100 | 0.0500 | 0.003 | -0.032 | 0.88 |
| 100 | 0.0625 | -0.007 | -0.046 | 1.05 |
| 100 | 0.0750 | -0.007 | -0.036 | 0.98 |
| 100 | 0.0875 | -0.013 | -0.029 | 1.04 |
| 100 | 0.1000 | -0.005 | -0.040 | 0.73 |
| 100 | 0.1125 | 0.001 | -0.032 | 0.79 |
| 100 | 0.1250 | -0.015 | -0.027 | 0.59 |
| 100 | 0.1375 | -0.011 | -0.024 | 0.84 |
| 100 | 0.1500 | 0.006 | -0.032 | 0.56 |
| 100 | 0.1625 | -0.001 | -0.038 | 0.74 |
| 100 | 0.1750 | -0.003 | -0.024 | 0.61 |
| 100 | 0.1875 | -0.006 | -0.023 | 0.47 |
| 100 | 0.2000 | 0.006 | -0.022 | 0.47 |
| 100 | 0.2125 | 0.008 | -0.019 | 0.31 |
| 100 | 0.2250 | 0.007 | -0.019 | 0.25 |
| 100 | 0.2375 | -0.004 | -0.035 | 0.13 |
| 100 | 0.2500 | 0.008 | -0.018 | 0.03 |
| 100 | 0.2625 | 0.005 | -0.014 | 0.04 |
| 100 | 0.2750 | 0.014 | -0.026 | -0.22 |
| 100 | 0.2875 | 0.017 | -0.019 | -0.15 |
| 100 | 0.3000 | 0.013 | -0.018 | -0.16 |
| 100 | 0.3125 | 0.018 | -0.028 | -0.29 |
| 100 | 0.3250 | 0.029 | -0.022 | -0.65 |
| 100 | 0.3375 | 0.005 | -0.013 | -0.64 |
| 100 | 0.3500 | 0.013 | -0.012 | -0.73 |
| 100 | 0.3625 | 0.022 | -0.003 | -0.69 |
| 100 | 0.3750 | 0.034 | -0.006 | -0.80 |
| 100 | 0.3875 | 0.019 | -0.004 | -0.92 |
| 100 | 0.4000 | 0.018 | -0.018 | -0.95 |
| 100 | 0.4125 | 0.015 | -0.020 | -0.97 |
| 100 | 0.4250 | 0.016 | 0.001 | -0.86 |
| 100 | 0.4375 | 0.026 | -0.011 | -1.09 |
| 100 | 0.4500 | 0.025 | 0.011 | -1.09 |
| 100 | 0.4625 | 0.029 | -0.008 | -0.99 |
| 100 | 0.4750 | 0.015 | -0.001 | -0.98 |
| 100 | 0.4875 | 0.042 | -0.009 | -0.80 |
| 100 | 0.5000 | 0.032 | -0.000 | -0.94 |
| 100 | 0.5125 | 0.035 | -0.004 | -1.25 |
| 100 | 0.5250 | 0.033 | 0.000 | -1.10 |
| 100 | 0.5375 | 0.027 | 0.018 | -0.79 |
| 100 | 0.5500 | 0.021 | 0.014 | -1.03 |
| 100 | 0.5625 | 0.034 | 0.015 | -0.95 |
| 100 | 0.5750 | 0.048 | 0.008 | -0.67 |
| 100 | 0.5875 | 0.051 | 0.010 | -0.85 |
| 100 | 0.6000 | 0.037 | 0.006 | -0.73 |
| 100 | 0.6125 | 0.045 | 0.014 | -0.53 |
| 100 | 0.6250 | 0.042 | 0.007 | -0.81 |
| 100 | 0.6375 | 0.037 | 0.006 | -0.68 |
| 100 | 0.6500 | 0.041 | 0.012 | -0.51 |
| 100 | 0.6625 | 0.053 | 0.026 | -0.55 |
| 100 | 0.6750 | 0.055 | 0.021 | -0.25 |
| 100 | 0.6875 | 0.053 | 0.027 | -0.40 |

… (1,704 more rows in the original file)
