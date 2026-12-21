# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F-ATR-12B\_particle\_register\_blank.xlsx

[Open the file](inputs/F-ATR-12B_particle_register_blank.xlsx) · Excel workbook, 7 KB

**Sheet: Register**

| F-ATR-12B  Particle register |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Activity reference date |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entered by / date |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Particle ID | Mount | SEM X (mm) | SEM Y (mm) | Position uncertainty, k=2 (mm) | Net tracks run 1 | Net tracks run 2 | Gross alpha activity at reference date (mBq) | Activity uncertainty, k=2 (mBq) | Run 2 / run 1 activity ratio | Ratio uncertainty, k=2 | Behavior (F/S/U) | Attribution | Remarks |

**Sheet: SEM plan**

| SEM visit plan |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Stop | Mount | Particle ID | X (mm) | Y (mm) | Start | End | Why this one |

## SEM\_dot\_readings\_2026-05-06.xlsx

[Open the file](inputs/SEM_dot_readings_2026-05-06.xlsx) · Excel workbook, 6 KB

**Sheet: Dots 6 May**

| Alignment dot readings, Roaring Brook mounts |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 6 May 2026, L. Papadakis. Stage readings in mm, dot centered on the crosshair, two goes at each. One mount at a time, each loaded once. |   |   |   |   |   |   |
| Mount | Dot | X first | Y first | X second | Y second | Remark |
| M1 | F1 | 40.712 | 67.392 | 40.716 | 67.4 |   |
| M1 | F2 | 79.672 | 70.213 | 79.667 | 70.213 |   |
| M1 | F3 | 82.439 | 29.453 | 82.435 | 29.443 |   |
| M1 | F4 | 41.965 | 28.103 | 41.972 | 28.093 |   |
| M2 | F1 | 41.637 | 70.457 | 41.637 | 70.463 |   |
| M2 | F2 | 80.603 | 69.885 | 80.608 | 69.881 |   |
| M2 | F3 | 79.637 | 29.651 | 79.635 | 29.647 | dot a bit smeared, took the middle |
| M2 | F4 | 40.179 | 30.691 | 40.186 | 30.693 |   |
| M3 | F1 | 44.15 | 28.704 | 44.15 | 28.706 | card is in a quarter turn round, fits the clip better |
| M3 | F2 | 41.557 | 69.456 | 41.564 | 69.464 |   |
| M3 | F3 | 81.812 | 70.621 | 81.804 | 70.617 |   |
| M3 | F4 | 82.876 | 30.477 | 82.883 | 30.477 |   |
| M4 | F1 | 41.287 | 69.698 | 41.289 | 69.7 |   |
| M4 | F2 | 80.694 | 65.686 | 80.691 | 65.692 |   |
| M4 | F3 | 77.978 | 26.745 | 77.97 | 26.741 |   |
| M4 | F4 | 37.851 | 28.892 | 37.846 | 28.886 | fiber across it |

## SOP\_ATR-12\_film\_autoradiography.pdf

[Open the file](inputs/SOP_ATR-12_film_autoradiography.pdf) · PDF, 4 KB

```
ATR-12 Rev. 4  |  Effective 3 Feb 2025  |  West Mountain Laboratories, Inc., Scranton, PA
Page 1
ATR-12 Track-etch autoradiography of air filters
Rev. 4, effective 3 Feb 2025. Approved: A. Gray, Quality
1. What it is for
Finding and counting individual alpha-emitting particles on mounted filters with CR-39 film. The customer gets a
particle register: one row per particle, where it is on the mount, how active it is and what we think it is. Radon canister
work is under RN-03, not here.
2. Exposure
2.1 The filter is fixed, deposit side up, on a 50 mm square card carrier with four Am-241 microdots, one near each
corner. The dots are there to tie the film to the mount.
2.2 Film is 50 x 50 mm, notched at one corner. The film sits in the lid of the holder, contact face toward the mount,
with the notch on the peg, so a film seats in a holder the same way every time. The carrier drops into the base. A
spacer ring with a 6 µm Mylar window stays in the holder and keeps the film 0.30 mm off the filter.
2.3 The carrier is square and goes into the base whichever way the analyst sets it down. Orientation is not recorded.
2.4 Every holder gets a 4-day blank, with a clean filter card, before a job starts. Accept the holder if the blank
averages 60 tracks/cm2 or less over the scanned film.
3. Etch
6.25 N NaOH at 70 °C. Time is set per batch by the analyst. Each batch carries a calibration film exposed to the
Am-241 reference source (see run sheet, Etch & cal).
4. Scan
4.1 Film goes on the scanner contact face up, notch at lower left against the stop. Coordinates are mm from the
notch corner, x to the right, y away from the operator. A rescan repeats to about 0.01 mm.
4.2 The export has one line per object: centre, major and minor axis, area, angle of the major axis from +x, and
contrast (0 to 1).
4.3 Count an object as an alpha track if contrast is 0.30 or more and the minor axis is 3.0 µm or more. Everything
else is dust, scratches or surface pitting.
4.4 The software does not split track openings that touch. They come out as one object.
5. Register
5.1 Use form F-ATR-12B. Number rows M1-01, M1-02 and so on within each mount.
5.2 Activity is gross alpha activity in mBq: alphas leaving the particle in all directions, per second, times 1000.
Subtract background. Give it at the reference date the customer asks for.
5.3 Uncertainties are k = 2.
5.4 Behavior codes: F fading, S steady, U can't be called from the data. State the basis for the call in the report.
5.5 The four microdots are not entered in the register.
6. Records
Run sheet, notebook pages, scanner export and register are kept together under the job number for seven years.
```

## custody\_and\_mount\_record\_WM-25-1187.pdf

[Open the file](inputs/custody_and_mount_record_WM-25-1187.pdf) · PDF, 4 KB

```
Form F-CUS-02  |  Job WM-25-1187  |  West Mountain Laboratories, Inc., Scranton, PA
Page 1
Chain of custody and mount record
Job
WM-25-1187
Customer
Roaring Brook Environmental Health, Moscow, PA. Contact: Ama Evans
Site
Electric City Converting, Penn Avenue plant, Scranton (flexible packaging, printing and laminating)
Samples
Four 47 mm mixed cellulose ester membrane filters, 0.8 µm, in closed cassettes
Asked for
Alpha autoradiography, two exposures some months apart. Particle register.
Samples as collected
Mount
Field no.
Where
Start
Stop
Flow
(L/min)
Volume
(m3)
M1
RBE-PA-031
Press 4, delivery end, 1.5 m up
4 Nov 2025 08:10
4 Nov 2025 15:10
20.1
8.44
M2
RBE-PA-032
Press 4, unwind stand
4 Nov 2025 08:25
4 Nov 2025 15:25
19.8
8.32
M3
RBE-PA-034
Basement stock room, old
finishing area
5 Nov 2025 07:50
5 Nov 2025 14:50
20.3
8.53
M4
RBE-PA-035
Mezzanine, under return duct
5 Nov 2025 08:05
5 Nov 2025 15:05
20.0
8.40
RBE-PA-033 was a field blank. Held by the customer, not submitted.
Site history given by the customer
Ground floor and mezzanine: current tenant since 1998. Polonium static eliminator bars on Press 4, leased, swapped
every year, last swap September 2025. Basement and part of the mezzanine: Keystone Dial & Instrument, 1921 to
about 1950, hand-painted radium dials. Survey and cleanup records for the dial shop have not been found.
Mounting
Mounted 12 Nov 2025 by D. West. Carrier 50 x 50 mm card, filter centered, deposit up. Alignment marks: Am-241
microdots, lot AM-D-0331, 1.0 mBq each (supplier tolerance ±10% on any one dot), about 0.1 mm across and visible
under the SEM. F1 at the corner with the mount number, then F2, F3, F4 clockwise seen from above.
Custody
Date
From
To
Condition
10 Nov 2025 10:40
A. Evans, Roaring Brook
D. West, West Mountain
4 cassettes, seals intact
28 Apr 2026 09:30
D. West, West Mountain
Courier for Roaring Brook
4 carriers in flat boxes,
deposit up
28 Apr 2026 14:15
Courier
L. Papadakis, imaging core
4 carriers received, filters
seated
```

## imaging\_core\_session\_sheet\_2026-06-09.pdf

[Open the file](inputs/imaging_core_session_sheet_2026-06-09.pdf) · PDF, 3 KB

```
Wyoming Valley Imaging Core  |  Booking 26-0609-A
Page 1
Wyoming Valley Imaging Core
Session sheet for visiting users. Booking 26-0609-A. Prepared by Lawrence Papadakis, 12 May 2026.
Instrument
Variable-pressure SEM with backscatter detector and EDS
Booked for
Roaring Brook Environmental Health (Ama Evans, Gregory Weber)
Date and time
Tuesday 9 June 2026, 9:00 to 16:00. Next user is at 16:00, so we have to be vented and out by then.
Operator
Lawrence Papadakis
How the time goes
Step
Minutes
Load a mount and pump down (one mount at a time; 50 mm cards do not fit the multi-holder)
40, each time a mount goes in
Find and center the four alignment dots
10, each time a mount goes in
Each particle stop: drive, search one field, focus, backscatter image, EDS spectrum
15
Final vent and unload at the end of the day
15, once
We work straight through and take turns for lunch.
Stage and field of view
Stage readings are in mm, X to the right and Y up as the mount is seen from above. Travel is 0 to 100 on both axes,
readout to 0.001. The search field is 0.40 mm wide and 0.40 mm high, centered on the stage reading. Searching
around outside the field is possible but each extra field costs about 4 minutes.
The card clips into the stub by hand. From one loading to the next it goes back within about half a millimeter and a
degree or two. Once it is in, the stage itself repeats to a few microns.
Bring
A target list on paper and as a file: mount, stop number, X, Y. No USB sticks from outside, email it to the core the day
before.
EDS on this machine: beryllium to plutonium, 30 mm2 detector. Typical spectrum 60 to 100 live seconds at 20 kV.
```

## notebook\_NB-0088\_p41-49.pdf

[Open the file](inputs/notebook_NB-0088_p41-49.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
NB-0088 export  |  West Mountain Laboratories, Inc.  |  Job WM-25-1187
Page 1
Electronic notebook export: NB-0088, pages 41 to 49
Analyst: Douglas West (DW), film bench. Other initials as shown. Exported 18 May 2026, filter: 10 Nov 2025 to 28
Apr 2026, jobs WM-25-1187 and shared bench entries. Film numbers are C39- plus the four digits.
10 Nov 2025   DW, WM-25-1187
Holders H1 to H5 washed, new Mylar in all five. Blanks on with clean cards: 5101 in H1 08:35; 5102 in H2 08:38;
5103 in H3 08:41; 5104 in H4 08:44; 5105 in H5 08:47.
Four filters in from Roaring Brook with custody form. Put in desiccator. Will card them up this week.
12 Nov 2025   DW, WM-25-1187
Filters glued down on carriers M1 to M4, deposit up. Microdots on, lot AM-D-0331, one near each corner, as near
20 mm out as I could get by eye. F1 is the corner with the printed mount number, then clockwise looking down on
it.
Dots dried overnight under cover.
14 Nov 2025   DW, WM-25-1187
Blanks off: 5101 08:40; 5102 08:44; 5103 08:47; 5104 08:52; 5105 08:55. Held for etch with run 1.
17 Nov 2025   DW, WM-25-1187
Run 1 on: 5111 M1 in H2 10:05; 5112 M2 in H1 10:12; 5113 M3 in H4 10:20; 5114 M4 in H3 10:27. H5 spare.
Plan is 4 days, then a long one in the spring.
18 Nov 2025   DW, bench
Bath heater tripped 07:50, reset, 70.1 by 09:00. Nothing in it at the time.
RN-03 canisters batch 2291 in at 10:15 (48 films). Out 17:15.
21 Nov 2025   DW, WM-25-1187
Run 1 off: 5111 10:10; 5112 10:16; 5113 10:25; 5114 10:31.
Calibration film C39-5110 exposed to the ref source 900 s, 11:02 to 11:17.
24 Nov 2025   DW, WM-25-1187
Etch batch E-25-118: blanks, run 1 and cal film. 5 h 00 at 70.0. Rinsed, dried.
Openings about 5 µm. Nice clean film.
25 Nov 2025   DW, WM-25-1187
Scanned blanks and run 1. Scratch on 5112, my tweezers, it is all below the width cut. Some pitting on 5114, low
contrast.
Holder blanks all 21 to 27 tracks/cm2. Accept.
3 Dec 2025   DW, WM-25-1187
Moved the carriers to cabinet C, shelf 2, to make room. The M3 carrier slid off the tray on the way and landed
face up on the bench. Filter looks fine, dots still on. No visible loss. Back in its box.
9 Feb 2026   DW, bench
Scanner lamp replaced, stage checked against the glass scale: 0.1% or better both axes. Contrast check film
0.69, was 0.68.
31 Mar 2026   DW, WM-25-1187
Holders out of the drawer for run 2. Not used since November. Windows looked OK so left them in. No new
blanks, the November ones are on file.

--- page 2 of 2 ---
NB-0088 export  |  West Mountain Laboratories, Inc.  |  Job WM-25-1187
Page 2
1 Apr 2026   DW, WM-25-1187
Run 2 on: 5240 M1 in H2 13:30; 5241 M2 in H5 13:38; 5242 M3 in H1 13:46; 5243 M4 in H4 13:55. Aiming for 16
days. H3 has a bent clip, left out.
8 Apr 2026   DW, bench
RN-03 batch 2410 in 08:40, out 15:40. Two canisters arrived open, A. Gray told, reported as void.
14 Apr 2026   DW, bench
Rush job WM-26-0388 needs a clean holder today and H2, H4, H5 are tied up. Took H1. Film 5242 out 10:20,
labelled and in the drawer with the cal film. Carrier back in its box.
WM-26-0388 on in H1 at 11:05.
17 Apr 2026   DW, WM-25-1187
Run 2 off: 5240 13:15; 5241 13:21; 5243 13:30.
Calibration film C39-5239 to the ref source 900 s, 14:05 to 14:20.
20 Apr 2026   DW, WM-25-1187
Etch batch E-26-037: run 2 and cal film. 8 h 00 at 70.0. Went longer this time, easier for the scanner on weak
ones. Openings about 8 µm.
21 Apr 2026   DW, WM-25-1187
Scanned run 2, exports saved. Fine scratch on 5243 near the edge. Run sheet printed for the folder.
28 Apr 2026   DW, WM-25-1187
Carriers M1 to M4 packed flat, deposit up, hand-carried to the imaging core by R. Brook courier. Register still to
do. I am out from 4 May, S. Bell has the job.
```

## run\_sheet\_WM-25-1187.xlsx

[Open the file](inputs/run_sheet_WM-25-1187.xlsx) · Excel workbook, 8 KB

**Sheet: Films**

| Run sheet, job WM-25-1187 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Printed from the film planner 21 Apr 2026. Times are as entered when the run was set up. |   |   |   |   |   |   |   |   |   |   |
| Film | Run | Mount | Holder | Batch | On | Off (sched.) | Hours (sched.) | Scanned | Objects exported | Export file |
| C39-5101 | Blank | clean card | H1 | E-25-118 | 2025-11-10 08:35 | 2025-11-14 08:35 | 96 | 2025-11-25 | 904 | tracks\_holder\_blanks\_2025-11.csv |
| C39-5102 | Blank | clean card | H2 | E-25-118 | 2025-11-10 08:38 | 2025-11-14 08:38 | 96 | 2025-11-25 | 1037 | tracks\_holder\_blanks\_2025-11.csv |
| C39-5103 | Blank | clean card | H3 | E-25-118 | 2025-11-10 08:41 | 2025-11-14 08:41 | 96 | 2025-11-25 | 978 | tracks\_holder\_blanks\_2025-11.csv |
| C39-5104 | Blank | clean card | H4 | E-25-118 | 2025-11-10 08:44 | 2025-11-14 08:44 | 96 | 2025-11-25 | 951 | tracks\_holder\_blanks\_2025-11.csv |
| C39-5105 | Blank | clean card | H5 | E-25-118 | 2025-11-10 08:47 | 2025-11-14 08:47 | 96 | 2025-11-25 | 987 | tracks\_holder\_blanks\_2025-11.csv |
| C39-5111 | 1 | M1 | H2 | E-25-118 | 2025-11-17 10:05 | 2025-11-21 10:05 | 96 | 2025-11-25 | 3549 | tracks\_run1\_2025-11.csv |
| C39-5112 | 1 | M2 | H1 | E-25-118 | 2025-11-17 10:12 | 2025-11-21 10:12 | 96 | 2025-11-25 | 4427 | tracks\_run1\_2025-11.csv |
| C39-5113 | 1 | M3 | H4 | E-25-118 | 2025-11-17 10:20 | 2025-11-21 10:20 | 96 | 2025-11-25 | 2667 | tracks\_run1\_2025-11.csv |
| C39-5114 | 1 | M4 | H3 | E-25-118 | 2025-11-17 10:27 | 2025-11-21 10:27 | 96 | 2025-11-25 | 3939 | tracks\_run1\_2025-11.csv |
| C39-5240 | 2 | M1 | H2 | E-26-037 | 2026-04-01 13:30 | 2026-04-17 13:30 | 384 | 2026-04-21 | 9093 | tracks\_run2\_2026-04.csv |
| C39-5241 | 2 | M2 | H5 | E-26-037 | 2026-04-01 13:38 | 2026-04-17 13:38 | 384 | 2026-04-21 | 11658 | tracks\_run2\_2026-04.csv |
| C39-5242 | 2 | M3 | H1 | E-26-037 | 2026-04-01 13:46 | 2026-04-17 13:46 | 384 | 2026-04-21 | 7615 | tracks\_run2\_2026-04.csv |
| C39-5243 | 2 | M4 | H4 | E-26-037 | 2026-04-01 13:55 | 2026-04-17 13:55 | 384 | 2026-04-21 | 10273 | tracks\_run2\_2026-04.csv |

**Sheet: Etch &amp; cal**

| Etch batches and calibration films |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Batch | Etched | Hours at 70 C | Cal film | Source | Source emission on cal day, film side only (alphas/s) | Exposure (s) | Net tracks | Tracks per alpha emitted toward the film | Uncertainty (k=2) |
| E-25-118 | 2025-11-24 | 5 | C39-5110 | Am-241 disc RS-207 | 12.4 | 900 | 5583 | 0.5 | 0.02 |
| E-26-037 | 2026-04-20 | 8 | C39-5239 | Am-241 disc RS-207 | 12.39 | 900 | 6805 | 0.61 | 0.02 |
| Source at 0.30 mm through the same 6 um window as the job films. Disc is 25 mm active diameter, so track density on the cal films is low. |   |   |   |   |   |   |   |   |   |

**Sheet: Blank check**

| Holder blanks, 4 days, scanned area 24.0 cm2 (limit 60 tracks/cm2) |   |   |   |   |   |
|---|---|---|---|---|---|
| Film | Holder | Tracks passing 4.3 | Tracks/cm2 | Result | By |
| C39-5101 | H1 | 520 | 21.7 | Accept | DW 25 Nov 2025 |
| C39-5102 | H2 | 625 | 26 | Accept | DW 25 Nov 2025 |
| C39-5103 | H3 | 549 | 22.9 | Accept | DW 25 Nov 2025 |
| C39-5104 | H4 | 506 | 21.1 | Accept | DW 25 Nov 2025 |
| C39-5105 | H5 | 548 | 22.8 | Accept | DW 25 Nov 2025 |

## tracks\_holder\_blanks\_2025-11.csv

[Open the file](inputs/tracks_holder_blanks_2025-11.csv) · CSV table, 234 KB

| film | obj | x\_mm | y\_mm | major\_um | minor\_um | area\_um2 | angle\_deg | contrast |
|---|---|---|---|---|---|---|---|---|
| C39-5101 | 1 | 43.634 | 0.5106 | 5.9 | 3.5 | 16.0 | 109 | 0.16 |
| C39-5101 | 2 | 49.3244 | 0.5943 | 6.1 | 1.8 | 8.8 | 21 | 0.11 |
| C39-5101 | 3 | 35.0906 | 1.1056 | 6.3 | 5.0 | 24.8 | 175 | 0.78 |
| C39-5101 | 4 | 32.6872 | 0.688 | 7.1 | 5.1 | 28.4 | 117 | 0.64 |
| C39-5101 | 5 | 26.3091 | 0.6472 | 5.3 | 4.8 | 20.3 | 81 | 0.69 |
| C39-5101 | 6 | 25.344 | 1.1352 | 5.6 | 5.1 | 22.2 | 145 | 0.6 |
| C39-5101 | 7 | 11.4594 | 0.657 | 7.2 | 5.0 | 27.9 | 65 | 0.61 |
| C39-5101 | 8 | 9.8436 | 0.7479 | 7.3 | 5.0 | 28.7 | 51 | 0.66 |
| C39-5101 | 9 | 4.4276 | 1.0765 | 4.2 | 0.7 | 2.2 | 168 | 0.07 |
| C39-5101 | 10 | 2.8356 | 1.0328 | 5.4 | 4.9 | 20.7 | 149 | 0.71 |
| C39-5101 | 11 | 4.6069 | 1.6204 | 3.6 | 1.9 | 5.3 | 89 | 0.15 |
| C39-5101 | 12 | 7.2311 | 1.744 | 3.2 | 3.1 | 7.7 | 140 | 0.25 |
| C39-5101 | 13 | 9.6293 | 1.6149 | 5.4 | 4.6 | 19.8 | 58 | 0.64 |
| C39-5101 | 14 | 11.2998 | 1.6957 | 5.3 | 4.4 | 18.3 | 117 | 0.72 |
| C39-5101 | 15 | 16.1762 | 1.4293 | 4.9 | 4.6 | 17.8 | 21 | 0.72 |
| C39-5101 | 16 | 22.2639 | 1.6882 | 6.8 | 5.0 | 27.0 | 12 | 0.75 |
| C39-5101 | 17 | 23.4995 | 1.2954 | 8.2 | 5.5 | 35.6 | 80 | 0.69 |
| C39-5101 | 18 | 29.9725 | 1.5747 | 2.4 | 2.2 | 4.2 | 24 | 0.35 |
| C39-5101 | 19 | 32.7376 | 1.6036 | 2.3 | 0.8 | 1.4 | 67 | 0.14 |
| C39-5101 | 20 | 33.3882 | 1.4763 | 3.0 | 2.9 | 6.9 | 133 | 0.11 |
| C39-5101 | 21 | 34.951 | 1.6506 | 5.2 | 4.7 | 19.3 | 179 | 0.65 |
| C39-5101 | 22 | 35.5658 | 1.4073 | 5.5 | 4.3 | 18.5 | 90 | 0.67 |
| C39-5101 | 23 | 36.6823 | 1.4603 | 4.0 | 1.9 | 5.9 | 105 | 0.07 |
| C39-5101 | 24 | 36.7191 | 1.722 | 5.9 | 4.9 | 22.8 | 150 | 0.15 |
| C39-5101 | 25 | 40.2861 | 1.7549 | 5.6 | 4.4 | 19.5 | 105 | 0.77 |
| C39-5101 | 26 | 45.3219 | 1.7814 | 5.1 | 4.7 | 18.8 | 108 | 0.71 |
| C39-5101 | 27 | 45.7648 | 1.7642 | 6.6 | 5.0 | 26.0 | 21 | 0.67 |
| C39-5101 | 28 | 49.3043 | 1.8491 | 3.6 | 2.3 | 6.5 | 163 | 0.17 |
| C39-5101 | 29 | 48.8845 | 1.9558 | 5.5 | 5.4 | 23.2 | 99 | 0.69 |
| C39-5101 | 30 | 47.2486 | 2.3216 | 5.7 | 4.6 | 20.5 | 89 | 0.67 |
| C39-5101 | 31 | 26.4314 | 2.006 | 6.1 | 4.8 | 22.6 | 104 | 0.1 |
| C39-5101 | 32 | 25.624 | 2.3901 | 3.9 | 3.3 | 10.0 | 10 | 0.23 |
| C39-5101 | 33 | 22.4568 | 2.318 | 2.6 | 2.3 | 4.7 | 147 | 0.22 |
| C39-5101 | 34 | 20.9826 | 2.0031 | 7.4 | 3.2 | 18.7 | 152 | 0.19 |
| C39-5101 | 35 | 19.4599 | 1.8622 | 5.3 | 4.6 | 18.8 | 65 | 0.15 |
| C39-5101 | 36 | 2.0746 | 2.1387 | 6.9 | 4.8 | 25.8 | 177 | 0.7 |
| C39-5101 | 37 | 1.858 | 1.8575 | 2.1 | 1.9 | 3.2 | 158 | 0.26 |
| C39-5101 | 38 | 1.0736 | 2.2094 | 5.7 | 5.1 | 22.8 | 35 | 0.66 |
| C39-5101 | 39 | 0.5612 | 2.6929 | 4.8 | 4.5 | 16.9 | 8 | 0.71 |
| C39-5101 | 40 | 1.0765 | 2.5473 | 4.4 | 3.8 | 13.2 | 171 | 0.19 |
| C39-5101 | 41 | 8.3827 | 2.9662 | 5.5 | 4.9 | 21.1 | 7 | 0.74 |
| C39-5101 | 42 | 8.5041 | 2.935 | 4.7 | 1.6 | 5.9 | 144 | 0.08 |
| C39-5101 | 43 | 8.8215 | 2.5118 | 5.7 | 4.7 | 20.7 | 39 | 0.64 |
| C39-5101 | 44 | 12.0889 | 2.9331 | 2.7 | 1.7 | 3.7 | 145 | 0.1 |
| C39-5101 | 45 | 16.2203 | 2.5686 | 5.8 | 3.5 | 15.8 | 48 | 0.14 |
| C39-5101 | 46 | 18.7225 | 2.9333 | 6.2 | 5.3 | 25.7 | 141 | 0.69 |
| C39-5101 | 47 | 28.8351 | 2.4799 | 6.4 | 4.6 | 23.2 | 164 | 0.66 |
| C39-5101 | 48 | 30.6168 | 2.5521 | 5.4 | 4.9 | 20.9 | 177 | 0.68 |
| C39-5101 | 49 | 31.7691 | 2.5535 | 7.0 | 5.4 | 29.8 | 29 | 0.66 |
| C39-5101 | 50 | 33.0977 | 2.7672 | 3.5 | 2.2 | 6.1 | 44 | 0.21 |
| C39-5101 | 51 | 34.7233 | 2.9959 | 6.6 | 5.2 | 26.9 | 78 | 0.61 |
| C39-5101 | 52 | 35.9047 | 2.7193 | 8.2 | 4.2 | 27.2 | 63 | 0.15 |
| C39-5101 | 53 | 39.2554 | 2.759 | 3.0 | 2.7 | 6.5 | 17 | 0.21 |
| C39-5101 | 54 | 46.6305 | 2.8898 | 3.4 | 1.8 | 4.8 | 114 | 0.15 |
| C39-5101 | 55 | 47.3063 | 2.4344 | 6.0 | 4.6 | 21.5 | 76 | 0.64 |
| C39-5101 | 56 | 48.9563 | 3.4204 | 6.6 | 4.7 | 24.1 | 41 | 0.64 |
| C39-5101 | 57 | 47.5697 | 3.1915 | 3.0 | 2.3 | 5.4 | 52 | 0.14 |
| C39-5101 | 58 | 39.1402 | 3.2217 | 4.7 | 4.3 | 16.0 | 81 | 0.64 |
| C39-5101 | 59 | 37.6456 | 3.5128 | 4.9 | 4.4 | 16.9 | 117 | 0.69 |

… (4,798 more rows in the original file)

## tracks\_run1\_2025-11.csv

[Open the file](inputs/tracks_run1_2025-11.csv) · CSV table, 719 KB

| film | obj | x\_mm | y\_mm | major\_um | minor\_um | area\_um2 | angle\_deg | contrast |
|---|---|---|---|---|---|---|---|---|
| C39-5111 | 1 | 15.9239 | 0.5364 | 2.8 | 1.8 | 3.9 | 1 | 0.41 |
| C39-5111 | 2 | 49.3952 | 0.6443 | 4.4 | 1.1 | 3.7 | 23 | 0.12 |
| C39-5111 | 3 | 46.0906 | 1.1683 | 5.7 | 4.9 | 22.1 | 153 | 0.65 |
| C39-5111 | 4 | 44.1082 | 1.1061 | 5.9 | 4.8 | 22.4 | 29 | 0.76 |
| C39-5111 | 5 | 38.5192 | 0.757 | 9.2 | 3.7 | 26.9 | 127 | 0.14 |
| C39-5111 | 6 | 29.7349 | 1.1715 | 4.2 | 3.1 | 10.3 | 52 | 0.23 |
| C39-5111 | 7 | 18.076 | 0.9485 | 5.1 | 4.9 | 19.5 | 14 | 0.72 |
| C39-5111 | 8 | 17.6897 | 0.8519 | 6.0 | 4.9 | 23.1 | 24 | 0.61 |
| C39-5111 | 9 | 13.5249 | 0.9707 | 5.0 | 4.7 | 18.4 | 5 | 0.65 |
| C39-5111 | 10 | 8.9386 | 0.9225 | 7.1 | 5.0 | 27.9 | 9 | 0.72 |
| C39-5111 | 11 | 8.2584 | 1.0418 | 5.6 | 4.8 | 20.9 | 150 | 0.65 |
| C39-5111 | 12 | 5.0615 | 1.0689 | 2.5 | 1.5 | 3.0 | 143 | 0.1 |
| C39-5111 | 13 | 3.5696 | 1.0797 | 6.1 | 4.8 | 22.9 | 41 | 0.67 |
| C39-5111 | 14 | 1.9289 | 1.2733 | 6.8 | 4.7 | 25.2 | 101 | 0.65 |
| C39-5111 | 15 | 4.6112 | 1.783 | 5.5 | 4.8 | 20.7 | 66 | 0.62 |
| C39-5111 | 16 | 12.0824 | 1.6627 | 7.4 | 5.2 | 30.5 | 15 | 0.64 |
| C39-5111 | 17 | 12.5021 | 1.3144 | 4.4 | 2.8 | 9.6 | 135 | 0.3 |
| C39-5111 | 18 | 18.7379 | 1.5131 | 6.1 | 4.6 | 22.0 | 142 | 0.63 |
| C39-5111 | 19 | 21.0587 | 1.3758 | 5.4 | 4.1 | 17.4 | 20 | 0.68 |
| C39-5111 | 20 | 31.6137 | 1.5051 | 7.4 | 5.2 | 30.3 | 167 | 0.67 |
| C39-5111 | 21 | 33.9721 | 1.6737 | 5.3 | 2.8 | 11.7 | 35 | 0.4 |
| C39-5111 | 22 | 48.2724 | 1.5083 | 5.1 | 4.6 | 18.7 | 90 | 0.68 |
| C39-5111 | 23 | 48.5919 | 1.3482 | 5.3 | 4.7 | 19.2 | 44 | 0.67 |
| C39-5111 | 24 | 47.6707 | 2.0318 | 5.5 | 4.6 | 19.9 | 173 | 0.69 |
| C39-5111 | 25 | 46.7614 | 2.2098 | 3.6 | 3.0 | 8.5 | 53 | 0.07 |
| C39-5111 | 26 | 44.7693 | 2.2936 | 6.0 | 5.3 | 25.1 | 100 | 0.78 |
| C39-5111 | 27 | 43.0062 | 1.9785 | 6.0 | 5.1 | 24.1 | 72 | 0.66 |
| C39-5111 | 28 | 39.7208 | 2.3199 | 4.2 | 3.7 | 12.2 | 73 | 0.14 |
| C39-5111 | 29 | 38.5235 | 2.1948 | 5.4 | 4.7 | 19.9 | 13 | 0.74 |
| C39-5111 | 30 | 30.4113 | 1.9908 | 4.7 | 4.5 | 16.7 | 143 | 0.68 |
| C39-5111 | 31 | 30.2593 | 2.1854 | 4.9 | 4.7 | 18.2 | 95 | 0.77 |
| C39-5111 | 32 | 28.1225 | 1.888 | 8.1 | 5.5 | 35.0 | 157 | 0.75 |
| C39-5111 | 33 | 25.9208 | 1.9748 | 6.6 | 4.5 | 23.2 | 16 | 0.79 |
| C39-5111 | 34 | 22.3664 | 2.2187 | 5.7 | 5.0 | 22.7 | 147 | 0.67 |
| C39-5111 | 35 | 21.4736 | 2.0098 | 9.9 | 9.8 | 76.2 | 15 | 0.09 |
| C39-5111 | 36 | 21.2959 | 2.2114 | 5.2 | 4.7 | 19.2 | 113 | 0.65 |
| C39-5111 | 37 | 20.2781 | 2.2149 | 3.1 | 1.6 | 4.0 | 113 | 0.34 |
| C39-5111 | 38 | 17.1921 | 2.0068 | 7.8 | 3.7 | 22.6 | 35 | 0.19 |
| C39-5111 | 39 | 12.7719 | 2.3179 | 6.2 | 4.7 | 22.9 | 56 | 0.67 |
| C39-5111 | 40 | 11.9748 | 2.0377 | 5.2 | 5.1 | 20.8 | 93 | 0.71 |
| C39-5111 | 41 | 10.1298 | 2.3336 | 4.0 | 1.5 | 4.8 | 140 | 0.22 |
| C39-5111 | 42 | 8.1179 | 2.1262 | 2.8 | 1.9 | 4.2 | 175 | 0.5 |
| C39-5111 | 43 | 1.9521 | 2.1303 | 5.8 | 5.0 | 22.6 | 166 | 0.64 |
| C39-5111 | 44 | 8.9519 | 2.9387 | 5.3 | 4.9 | 20.5 | 133 | 0.71 |
| C39-5111 | 45 | 10.3535 | 2.868 | 5.8 | 5.4 | 24.5 | 136 | 0.68 |
| C39-5111 | 46 | 13.3949 | 2.7982 | 5.1 | 4.7 | 18.6 | 99 | 0.72 |
| C39-5111 | 47 | 18.1364 | 2.4982 | 6.3 | 5.0 | 24.7 | 19 | 0.7 |
| C39-5111 | 48 | 18.8886 | 2.6552 | 3.8 | 2.4 | 7.1 | 30 | 0.06 |
| C39-5111 | 49 | 20.5431 | 2.9129 | 5.1 | 4.5 | 18.1 | 101 | 0.71 |
| C39-5111 | 50 | 23.9092 | 2.4407 | 2.9 | 1.8 | 4.1 | 0 | 0.26 |
| C39-5111 | 51 | 29.3136 | 2.7589 | 5.4 | 5.1 | 21.5 | 136 | 0.67 |
| C39-5111 | 52 | 35.5414 | 2.6452 | 5.9 | 4.8 | 22.1 | 137 | 0.24 |
| C39-5111 | 53 | 42.131 | 2.4668 | 5.9 | 4.5 | 21.0 | 119 | 0.78 |
| C39-5111 | 54 | 46.8007 | 2.6481 | 6.5 | 5.0 | 25.6 | 128 | 0.67 |
| C39-5111 | 55 | 30.3104 | 3.1831 | 5.9 | 4.8 | 22.4 | 31 | 0.67 |
| C39-5111 | 56 | 27.6647 | 3.0246 | 6.9 | 5.2 | 28.3 | 49 | 0.71 |
| C39-5111 | 57 | 26.8107 | 3.1186 | 6.4 | 4.8 | 24.3 | 19 | 0.66 |
| C39-5111 | 58 | 22.5541 | 3.167 | 6.4 | 4.4 | 22.1 | 25 | 0.73 |
| C39-5111 | 59 | 18.0246 | 3.4781 | 7.1 | 2.9 | 16.3 | 92 | 0.07 |

… (14,523 more rows in the original file)

## tracks\_run2\_2026-04.csv

[Open the file](inputs/tracks_run2_2026-04.csv) · CSV table, 1.9 MB

| film | obj | x\_mm | y\_mm | major\_um | minor\_um | area\_um2 | angle\_deg | contrast |
|---|---|---|---|---|---|---|---|---|
| C39-5240 | 1 | 7.0088 | 0.5656 | 3.7 | 1.9 | 5.4 | 30 | 0.21 |
| C39-5240 | 2 | 15.3102 | 0.5956 | 6.5 | 2.5 | 12.5 | 129 | 0.25 |
| C39-5240 | 3 | 31.9082 | 0.5477 | 9.0 | 7.3 | 51.6 | 2 | 0.66 |
| C39-5240 | 4 | 40.13 | 0.5265 | 4.9 | 2.1 | 8.3 | 137 | 0.07 |
| C39-5240 | 5 | 40.8925 | 0.5915 | 8.1 | 7.4 | 47.1 | 62 | 0.65 |
| C39-5240 | 6 | 47.088 | 0.6069 | 10.1 | 8.5 | 67.0 | 39 | 0.64 |
| C39-5240 | 7 | 40.7878 | 1.0446 | 9.5 | 8.1 | 60.6 | 117 | 0.67 |
| C39-5240 | 8 | 37.7267 | 0.6962 | 12.8 | 4.1 | 41.2 | 161 | 0.18 |
| C39-5240 | 9 | 36.2282 | 0.7579 | 8.6 | 8.3 | 56.5 | 65 | 0.69 |
| C39-5240 | 10 | 35.9919 | 0.8599 | 10.9 | 7.3 | 62.3 | 82 | 0.66 |
| C39-5240 | 11 | 33.4459 | 0.8426 | 13.0 | 8.0 | 81.2 | 72 | 0.7 |
| C39-5240 | 12 | 32.9614 | 0.9881 | 3.8 | 1.4 | 4.3 | 2 | 0.37 |
| C39-5240 | 13 | 32.1527 | 1.1019 | 10.2 | 8.3 | 66.4 | 139 | 0.7 |
| C39-5240 | 14 | 30.5312 | 0.9418 | 11.5 | 7.5 | 68.2 | 30 | 0.69 |
| C39-5240 | 15 | 20.1365 | 0.8914 | 3.4 | 2.2 | 5.9 | 9 | 0.3 |
| C39-5240 | 16 | 16.4822 | 0.7296 | 3.6 | 1.9 | 5.3 | 32 | 0.07 |
| C39-5240 | 17 | 16.4737 | 0.7674 | 3.5 | 1.7 | 4.8 | 41 | 0.18 |
| C39-5240 | 18 | 11.641 | 0.7204 | 8.6 | 7.8 | 52.2 | 152 | 0.71 |
| C39-5240 | 19 | 2.7825 | 1.056 | 4.3 | 3.1 | 10.5 | 177 | 0.08 |
| C39-5240 | 20 | 4.0991 | 1.2151 | 7.2 | 7.0 | 39.4 | 161 | 0.81 |
| C39-5240 | 21 | 5.5966 | 1.6497 | 2.6 | 2.4 | 5.0 | 0 | 0.3 |
| C39-5240 | 22 | 9.9475 | 1.3378 | 3.5 | 2.4 | 6.5 | 12 | 0.17 |
| C39-5240 | 23 | 12.7252 | 1.3135 | 8.0 | 6.7 | 42.4 | 124 | 0.71 |
| C39-5240 | 24 | 18.8167 | 1.3214 | 4.9 | 3.3 | 12.7 | 34 | 0.27 |
| C39-5240 | 25 | 19.9991 | 1.3268 | 8.3 | 7.6 | 49.7 | 22 | 0.78 |
| C39-5240 | 26 | 23.3001 | 1.3473 | 13.3 | 8.4 | 86.9 | 67 | 0.68 |
| C39-5240 | 27 | 26.7604 | 1.7741 | 11.5 | 8.3 | 74.9 | 108 | 0.7 |
| C39-5240 | 28 | 26.9704 | 1.2315 | 8.1 | 2.8 | 17.9 | 25 | 0.21 |
| C39-5240 | 29 | 27.4757 | 1.5278 | 6.8 | 1.1 | 6.1 | 123 | 0.08 |
| C39-5240 | 30 | 32.1563 | 1.4629 | 11.4 | 8.4 | 74.8 | 36 | 0.73 |
| C39-5240 | 31 | 35.835 | 1.6294 | 7.8 | 7.3 | 44.5 | 50 | 0.62 |
| C39-5240 | 32 | 37.506 | 1.7208 | 5.5 | 1.9 | 8.3 | 22 | 0.19 |
| C39-5240 | 33 | 42.2278 | 1.268 | 12.3 | 7.4 | 71.1 | 88 | 0.68 |
| C39-5240 | 34 | 47.7367 | 2.2308 | 2.4 | 1.1 | 2.1 | 102 | 0.08 |
| C39-5240 | 35 | 46.5982 | 1.8208 | 8.3 | 7.7 | 50.1 | 131 | 0.68 |
| C39-5240 | 36 | 37.5349 | 2.2488 | 3.6 | 1.6 | 4.7 | 158 | 0.14 |
| C39-5240 | 37 | 36.7548 | 2.2249 | 8.8 | 8.8 | 61.1 | 15 | 0.71 |
| C39-5240 | 38 | 30.9096 | 1.8488 | 7.6 | 7.2 | 43.2 | 1 | 0.65 |
| C39-5240 | 39 | 28.8121 | 2.1965 | 5.6 | 1.3 | 5.6 | 58 | 0.25 |
| C39-5240 | 40 | 25.2288 | 1.8308 | 5.0 | 2.7 | 10.7 | 143 | 0.11 |
| C39-5240 | 41 | 17.1392 | 2.2616 | 9.7 | 8.1 | 61.7 | 20 | 0.64 |
| C39-5240 | 42 | 14.6122 | 2.1779 | 8.5 | 8.1 | 54.1 | 96 | 0.7 |
| C39-5240 | 43 | 11.4073 | 2.0685 | 5.8 | 4.4 | 20.0 | 115 | 0.18 |
| C39-5240 | 44 | 10.1386 | 2.2464 | 7.7 | 7.4 | 44.3 | 23 | 0.62 |
| C39-5240 | 45 | 9.2123 | 2.1147 | 7.5 | 7.0 | 41.1 | 120 | 0.64 |
| C39-5240 | 46 | 7.3872 | 2.1532 | 5.0 | 4.0 | 15.9 | 150 | 0.08 |
| C39-5240 | 47 | 6.3273 | 1.8946 | 9.0 | 8.3 | 58.6 | 44 | 0.69 |
| C39-5240 | 48 | 6.1218 | 2.3406 | 9.8 | 7.4 | 57.3 | 82 | 0.72 |
| C39-5240 | 49 | 2.0414 | 2.0613 | 2.7 | 1.7 | 3.6 | 48 | 0.12 |
| C39-5240 | 50 | 2.3424 | 2.4636 | 2.3 | 1.0 | 1.9 | 166 | 0.32 |
| C39-5240 | 51 | 12.0193 | 2.7981 | 12.9 | 7.6 | 76.9 | 64 | 0.66 |
| C39-5240 | 52 | 14.2813 | 2.7282 | 9.9 | 7.6 | 59.5 | 168 | 0.69 |
| C39-5240 | 53 | 20.9173 | 2.6487 | 11.5 | 7.4 | 67.2 | 36 | 0.69 |
| C39-5240 | 54 | 22.1695 | 2.9136 | 11.0 | 7.5 | 64.6 | 90 | 0.67 |
| C39-5240 | 55 | 24.754 | 2.6012 | 12.2 | 7.5 | 71.8 | 146 | 0.64 |
| C39-5240 | 56 | 25.4584 | 2.9696 | 8.8 | 7.8 | 54.1 | 151 | 0.7 |
| C39-5240 | 57 | 30.6246 | 2.4954 | 10.5 | 8.2 | 67.7 | 88 | 0.65 |
| C39-5240 | 58 | 31.3431 | 2.4628 | 10.8 | 7.3 | 62.0 | 34 | 0.64 |
| C39-5240 | 59 | 34.0312 | 2.7486 | 5.3 | 0.9 | 3.9 | 54 | 0.08 |

… (38,580 more rows in the original file)
