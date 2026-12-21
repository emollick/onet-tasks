# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TT-2\_RevB\_memo.docx

[Open the file](output/TT-2_RevB_memo.docx) · Word document, 370 KB

**To:** Anthony Hollis **From:** Jacob Henderson **Copy:** Denise Johnston  
**Date:** 12 December 2026 **Model file:** TT-2_TRM_RevB.xlsx

#### Recommendation

**Move the arrival to slot S4, closest approach (CA) 2032-07-21 12:00 TDB, 12 hours after nominal.** The nominal slot S3 no longer does what Rev A said it would. Please plan on S4 from now on.

The Rev A orbital period was wrong. It put component B on the wrong side of A at arrival, by 154 degrees and 1,347 km. With the correct period, S3 still meets the three requirements, but the spacecraft passes B at 1,574 km and misses goal G-1 (1,400 km). At S4 it passes B at 1,145 km.

S4 meets R-1, R-2, R-3 and G-1. It costs 2.3 m/s of the 3.0 m/s allowed. It misses goal G-2: the projected separation of A and B drops below 350 km at CA - 5.5 h. That is 1.5 h after the last image that can enter the ground update (CA - 7 h), so the update is not affected.

#### The five slots against TDM-REQ-014

| **Line**                                      | **S1 (-24 h)**                           | **S2 (-12 h)**                 | **S3 (nominal)**  | **S4 (+12 h)**                              | **S5 (+24 h)**                           |
|-----------------------------------------------|------------------------------------------|--------------------------------|-------------------|---------------------------------------------|------------------------------------------|
| R-1 No shadow, CA - 2 h to + 1 h              | Met                                      | **Fails:** A shadows B from CA | Met               | Met, 512 km clear                           | Met                                      |
| R-2 B at 600 km or more, 3-sigma              | Met, 1,551                               | Met, 1,739                     | Met, 1,574        | Met, 1,145 (1,133 at 3-sigma)               | Met, 671 (662 at 3-sigma)                |
| R-3 Correction 3.0 m/s or less                | **Fails:** 4.9                           | Met, 2.3                       | Met, 0            | Met, 2.3                                    | **Fails:** 4.9                           |
| G-1 B within 1,400 km                         | Misses by 151                            | Misses by 339                  | **Misses by 174** | Met, 255 in hand                            | Met                                      |
| G-2 A-B at 350 km or more, CA - 12 h to - 1 h | Misses from - 12 h to - 6.1 h; least 221 | Met, least 523                 | Met, least 556    | **Misses from - 5.5 h to - 1 h; least 239** | Misses from - 12 h to - 3.6 h; least 217 |

**What we give up with S4.** G-2 is missed by up to 111 km, for 4.5 of its 11 hours, with the start known to about 10 minutes. Images taken after CA - 5.5 h will not give clean limb-fitted centres. At CA - 7 h, the last image for the ground update, the separation is still 394 km. From then on the spacecraft tracks A on its own with the wide-angle camera, and B moves in close beside it (239 km at CA - 1 h; the two discs never touch). **Roy Lane should confirm that the on-board tracker accepts this before January 8.** We also spend 2.3 m/s.

**Why not stay at S3.** It costs nothing and meets G-2. But its shortfall on G-1 falls on the one pass we get: 15.7 m per pixel on B against the 14 m needed, where S4 gives 11.4. If the tracker check fails, or the 2.3 m/s cannot be spared, S3 is the only fallback that meets every requirement.

**Position of B relative to A at closest approach.** Ecliptic and equinox J2000, km, geometric, at the TDB instant of CA. Errors are 1-sigma.

| **Slot** | **CA (TDB)**         | **X**        | **Y**        | **Z**        | **Rev A X, Y, Z** |
|----------|----------------------|--------------|--------------|--------------|-------------------|
| S1       | 2032-07-20 00:00     | +353 ± 4     | -343 ± 7     | +484 ± 1     | -212, +572, -327  |
| S2       | 2032-07-20 12:00     | +88 ± 4      | -656 ± 5     | +193 ± 3     | +104, +683, +49   |
| S3       | 2032-07-21 00:00     | -223 ± 3     | -621 ± 5     | -199 ± 3     | +364, +433, +398  |
| **S4**   | **2032-07-21 12:00** | **-416 ± 4** | **-257 ± 6** | **-486 ± 2** | +433, -45, +538   |
| S5       | 2032-07-22 00:00     | -388 ± 5     | +244 ± 4     | -515 ± 1     | +273, -499, +394  |

At S4 the total error is 7 km, or about 0.35 degrees as seen from the spacecraft at its closest to B. Narrow-angle pointing at B must allow for that.

(picture: Geometry of B at each slot and projected separation before closest approach)

Figure 1. (a) B seen in the plane normal to the relative velocity, for each slot. G-1 needs B inside the dashed circle, R-2 needs it outside the solid one. Arrows show the move from Rev A to Rev B. (b) Projected separation before closest approach.

#### What moved since Rev A, and why

| **Quantity**                       | **Rev A**                      | **Rev B (1-sigma)**                                                 | **Why**                                                     |
|------------------------------------|--------------------------------|---------------------------------------------------------------------|-------------------------------------------------------------|
| Period, sidereal                   | 4.22893 d                      | 4.213859 ± 0.000006 d                                               | Rev A was one orbit out between the two HST epochs          |
| Separation; eccentricity           | 692.2 km; 0                    | 689.7 ± 2.4 km; 0 adopted (± 0.006)                                 | Within error                                                |
| Pole, ecliptic J2000               | 354.6, -39.0 deg               | 354.18 ± 0.13, -38.56 ± 0.29 deg                                    | Within error                                                |
| Longitude of B from ascending node | 203.65 deg at JD 2457613.1 UTC | 336.43 ± 0.10 deg at JD 2461375.5 TDB                               | New epoch, at TT-2. Rev A ignored light time (32 to 47 min) |
| System mass; GM                    | 1.469e18 kg; 0.0981            | (1.456 ± 0.015)e18 kg; 0.0972 ± 0.0010 km³/s²                       | Within error                                                |
| Size of A, full axes               | 97.9 km sphere                 | 143.0 × 111.4 × 99.6 km (± 1.2, 1.6, 1.2); equal-volume 116.6 ± 0.8 | Occultation and eclipses replace the VISIR size             |
| Size of B, full axes               | 90.1 km sphere                 | 131.2 × 103.2 × 91.6 km (± 1.4, 1.2, 1.4); equal-volume 107.4 ± 0.8 | As A                                                        |
| Bulk density, A and B equal        | 1.68 ± 0.23 g/cm³              | 0.98 ± 0.02 g/cm³                                                   | Same mass, 1.7 times the volume                             |
| H (V); slope G                     | 8.00; 0.15 assumed             | 8.04 ± 0.02; 0.11 ± 0.02                                            | G now fitted. H is the rotation mean, equator-on            |
| Geometric albedo, V                | 0.063 ± 0.006                  | 0.046 ± 0.001                                                       | Larger body, same light                                     |

**The period.** HST saw the pair in 2014 and again in 2018, 1,184 days apart. A period of 4.2289 d puts 280 orbits in that gap and 4.2139 d puts 281. HST fits both equally well (chi-square 18.0 and 18.2), and Rev A took the first. The new data settle it. Rev A puts B on the opposite side of A from where Luis's occultation found it, and its eclipses fall about 19 hours from those Sara observed. No other period fits (Figure 2). The error built up to 154 degrees by 2032.

**The size.** The only VISIR visit, on 2020 May 2, fell in the middle of an eclipse. Rev B predicts an effective diameter of 132.7 km for that hour, and VISIR measured 133 ± 6. The measurement is good, but it is not the mean size, which is 153 km. The Rev A diameters, density and albedo all followed from it.

(picture: Period search and December 2026 eclipse light curve)

Figure 2. (a) Fit quality against period. "All timing data" is HST, Keck, the occultation and five eclipse times. (b) Light curve of the last campaign with the Rev B model (line) and the mid-eclipse times each revision predicts.

#### Brightness on approach, slot S4

| **Days before CA** | **Date (TDB)**   | **V, rotation mean** | **V at that instant** | **1-sigma** |
|--------------------|------------------|----------------------|-----------------------|-------------|
| 90                 | 2032-04-22 12:00 | 12.6                 | 12.4                  | 0.3         |
| 60                 | 2032-05-22 12:00 | 11.8                 | 11.7                  | 0.3         |
| 30                 | 2032-06-21 12:00 | 10.3                 | 10.5                  | 0.3         |
| 10                 | 2032-07-11 12:00 | 7.9                  | 7.6                   | 0.3         |

**V = 12.0 is reached 67 ± 9 days before CA, on 2032 May 15,** for the rotation mean. Lightcurve maxima first reach it at 75 days. From 49 days on the pair is always brighter.

**These magnitudes are an extrapolation.** The spacecraft comes in at a phase angle of 82.6 degrees. Our photometry stops at 12. The ± 0.3 mag is my judgement from the spread of standard phase laws, not a measured error. I took "the angle at its CA value" in TDM-REQ-014 as the angle on the incoming line; at the CA instant itself it is 7 degrees for a few minutes, which does not describe the approach. Plan the first image with a margin of at least two weeks.

#### Data used, down-weighted and set aside

- **Used in full:** all ten HST visits; 11 of 12 occultation chords; 1,861 light-curve points with five eclipses; 230 survey points. One joint fit gives chi-square 2,183 for 2,270 residuals.

- **Occultation station TT03:** chord length kept, times set aside. Its laptop clock put the event 1.44 s later than the other six stations on A.

- **Keck, four visits:** used at their larger errors, with A and B exchanged in q301 and q303. The file labels the brighter body "1" in each frame, and the Keck magnitudes are too rough to tell which is which. Keck does not drive any result.

- **VISIR size and albedo:** set aside, for the reason above.

#### What the data cannot support

- **Separate densities or masses for A and B.** We have only the total mass. The density quoted assumes they are equal.

- **An eccentricity.** The free fit gives 0.006 ± 0.002, but the value depends on how the surface scatters light. I keep a circular orbit and include the difference in every error.

- **The phase curve beyond 12 degrees,** and so any approach magnitude better than about 0.3.

- **Surface relief or craters on either body.** The shapes are smooth ellipsoids.

Rev B has not yet had an independent check. I suggest one before it goes to Alejandra's team.

## TT-2\_TRM\_RevB.xlsx

[Open the file](output/TT-2_TRM_RevB.xlsx) · Excel workbook, 28 KB

**Sheet: Parameters**

| Tandem target reference model (TRM), target TT-2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Revision B, 2026-12-12. Prepared: J. Henderson. Checked: |   |   |   |   |   |   |
| Group | Parameter | Symbol | Value | 1-sigma | Unit | Frame / time scale / note |
| Mutual orbit | Period | P | 4.2139 | 0 | d | Sidereal; inertial (ecliptic J2000) frame; TDB days. All timing data together. Rev A value is a one-cycle alias, see Basis and log |
| Mutual orbit | Semi-major axis (B relative to A) | a | 689.7 | 2.4 | km | Centre to centre. Frame-independent length; scale from HST, occultation chords and eclipse depths |
| Mutual orbit | Eccentricity | e | 0 | 0.006 | - | Circular adopted. A free fit gives 0.006 +/- 0.002, but it rests on eclipse depths and shifts with the light-scattering law. Not a detection; e &lt; 0.012 |
| Mutual orbit | Pole longitude | lambda\_p | 354.18 | 0.13 | deg | Ecliptic and equinox J2000. Direction of orbital angular momentum |
| Mutual orbit | Pole latitude | beta\_p | -38.56 | 0.29 | deg | Ecliptic and equinox J2000. Direction of orbital angular momentum |
| Mutual orbit | Orbital longitude of B at epoch | L0 | 336.43 | 0.1 | deg | Ecliptic and equinox J2000. Measured from the ascending node of the mutual orbit on the ecliptic, in the direction of motion, as Rev A. Position at TT-2 itself, light time removed |
| Mutual orbit | Epoch of L0 | t0 | 2,461,375.50 | exact | JD | TDB at TT-2 (2026-12-01 00:00:00 TDB). Rev A used UTC image header times with no light-time correction |
| Mass | System gravitational parameter | GM | 0.0972 | 0.001 | km^3/s^2 | From P and a. Includes a 0.5 % correction for the elongated shapes; a point-mass Kepler value would be 0.0977 |
| Mass | System mass | M | 1.45622983528025e+18 | 15000000000000000 | kg | G = 6.6743e-11. System total only |
| Size | Effective diameter, both components | D\_eff | 153.3 | 0.8 | km | Sphere of equal projected area, A and B together, seen equator-on, mean over one rotation, outside eclipses. Runs from 143 to 162 km within a rotation. Not from TDM-TN-022 |
| Size | Diameter of A (larger component) | D\_A | 116.635 | 0.8 | km | Sphere of equal volume. From the semi-axes below. No albedo assumed |
| Size | Diameter of B (smaller component) | D\_B | 107.441 | 0.8 | km | Sphere of equal volume. From the semi-axes below. No albedo assumed |
| Size | Axis ratios | a:b:c | A 1:0.78:0.70; B 1:0.79:0.70 | 0.01 | - | Body frame: a toward the other component, b along the motion, c along the orbit pole. Error applies to each ratio |
| Bulk | Bulk density | rho | 0.9838 | 0.02 | g/cm^3 | A and B taken as equal. Mass over the volume of two ellipsoids. The data give no separate value, see row 34 |
| Brightness | Absolute magnitude | H | 8.04 | 0.02 | mag | Johnson V, zero phase, r = observer distance = 1 au. Mean over one rotation, equator-on, outside eclipses. 7.92 at lightcurve maximum, 8.18 at minimum |
| Brightness | Slope parameter | G | 0.11 | 0.02 | - | H-G system, V. Measured over phase angles 1.4 to 12.1 deg only. Light curves alone give 0.13, survey alone 0.09; error covers both |
| Brightness | Geometric albedo | p\_V | 0.046 | 0.001 | - | V, H-G zero phase. From H and the fitted cross-section (row 14). A and B agree to 2 %, see row 30 |
| Added at Rev B |   |   |   |   |   |   |
| Shape | Semi-axis of A toward B | a\_A | 71.5 | 0.6 | km | Body frame of A. Triaxial ellipsoid fit to occultation chords, light curves and eclipses |
| Shape | Semi-axis of A along the motion | b\_A | 55.7 | 0.8 | km | Body frame of A |
| Shape | Semi-axis of A along the orbit pole | c\_A | 49.8 | 0.6 | km | Body frame of A |
| Shape | Semi-axis of B toward A | a\_B | 65.6 | 0.7 | km | Body frame of B |
| Shape | Semi-axis of B along the motion | b\_B | 51.6 | 0.6 | km | Body frame of B |
| Shape | Semi-axis of B along the orbit pole | c\_B | 45.8 | 0.7 | km | Body frame of B |
| Rotation | Angle of long axes ahead of the A-B line | lag | 0 | 0.5 | deg | Mutual orbit plane. Both bodies spin once per orbit, long axes on the A-B line. Tested on the light curves |
| Brightness | Albedo of B divided by albedo of A | p\_B/p\_A | 1.01 | 0.02 | - | V. From the light curves, eclipses and the HST magnitude differences |
| Brightness | Lightcurve range, equator-on | dV | 0.27 | 0.01 | mag | V, zero phase, peak to peak, outside eclipses |
| Brightness | Phase darkening, 0 to 82.6 deg |   | 2.98 | 0.3 | mag | V. Extrapolated with H-G from 12 deg. This is an assumption, not a measurement |
| Not determined |   |   |   |   |   |   |
| Bulk | Density of A and of B separately | rho\_A, rho\_B | not determined |   | g/cm^3 | Orbit data give the total mass only. Needs the motion of both components about the barycentre |
| Mass | Mass ratio B/A | q | not determined |   | - | 0.78 if densities are equal. That is an assumption |
| Brightness | Slope of the phase curve beyond 12.1 deg |   | not determined |   | mag/deg | No observation exists above 12.1 deg phase |
| Shape | Departure from ellipsoids (relief, craters) |   | not determined |   | km | Twelve chords fit ellipsoids to about 1 km on the limb at one epoch. Nothing on smaller features |

**Sheet: Arrival states**

| Position of B relative to A, ecliptic and equinox J2000, km. Revision B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Geometric, at the TDB instant of closest approach. Columns C to F are computed from the Parameters sheet. 1-sigma errors include the modelling term. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Closest approach (TDB) | L (deg) | X | Y | Z | 1-sigma per axis | Meets TDM-REQ-014? | JD (TDB) | 1-sigma X | 1-sigma Y | 1-sigma Z | 1-sigma L (deg) | Corr. XY | Corr. XZ | Corr. YZ |
| S1 | 2032-07-20 00:00:00 | 116.266 | 352.585 | -342.744 | 483.629 | 7 | No: R-3, G-1, G-2 | 2,463,433.50 | 3.8 | 6.5 | 1.2 | 0.34 | -0.17 | 0.45 | 0.68 |
| S2 | 2032-07-20 12:00:00 | 158.983 | 88.1092 | -656.132 | 193.426 | 5 | No: R-1, G-1 | 2463434 | 3.5 | 4.8 | 2.6 | 0.3 | 0.09 | 0.95 | 0.06 |
| S3 | 2032-07-21 00:00:00 | 201.699 | -223.113 | -621.407 | -199.399 | 5 | Requirements yes; misses G-1 | 2,463,434.50 | 2.9 | 4.9 | 3.1 | 0.3 | 0.21 | 0.38 | -0.82 |
| S4 | 2032-07-21 12:00:00 | 244.415 | -415.962 | -256.992 | -486.433 | 6 | Requirements yes; misses G-2 after CA - 5.5 h. Recommended | 2463435 | 3.6 | 5.7 | 2 | 0.4 | 0.74 | -0.69 | -0.98 |
| S5 | 2032-07-22 00:00:00 | 287.131 | -388.121 | 243.772 | -515.387 | 5 | No: R-3, G-2 | 2,463,435.50 | 4.5 | 4.2 | 0.8 | 0.36 | 0.87 | 0.15 | 0.49 |
| Column G is the largest of the three axis errors; use J to L for work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev A quoted 12 km per axis. Its own period error (0.00003 d over 1,377 orbits) alone gives about 42 km along the orbit by 2032. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Basis and log**

| Item | Basis |
|---|---|
| Orbit | One least-squares fit to all data at once: relative astrometry, occultation chords, light curves with eclipses, HST magnitude differences and survey photometry. Circular orbit, two triaxial ellipsoids locked face to face, Lommel-Seeliger surface, shadows and mutual occultation computed. Chi-square … |
| Period | Scan of 4.16 to 4.28 d. HST alone fits 4.21389 d (chi-square 18.2) as well as 4.22893 d (18.0): the two differ by one orbit in the 1,184-day gap between the 2014 and 2018 visits. With the occultation and five eclipses added, only 4.21386 d survives (chi-square 28.7 for 35 residuals); the best … |
| Times | UTC converted to TDB (67.2, 68.2 or 69.2 s) and corrected for one-way light time (32 to 47 min) to give time at TT-2. Rev A used header UTC as it stood. |
| Errors | Every 1-sigma is the fit error combined with a modelling term: the largest change across seven alternative fits (free eccentricity, other surface laws, no survey, no astrometry, no Keck, looser zero points), divided by root 3. 0.5 km added to each semi-axis for limb relief. |
| HST visits o101-o105, p201-p205 | Used, full weight. Chi-square 21.3 for 20 residuals. |
| Keck visits q301-q304 | Used at quoted weight after exchanging component labels in q301 and q303. The file names the brighter body component 1 in each frame, and the Kp differences there (0.04 and 0.07, error 0.12) cannot tell A from B. With labels corrected, chi-square is 8.0 for 8; as filed it is above 5,000, all of it … |
| Occultation, 2025-11-07 | Used, 11 of 12 chords in full. B lay +322.7 km east and -523.8 km north of A (error about 1 km). Negative stations TT04 and TT09 miss the fitted limb of B by 3 and 10 km, as they should. |
| Station TT03 | Chord length used, times set aside. Laptop clock set from the network 90 min before the event; the chord sits 1.44 s late against the other six on A. |
| Light curves 2025B, 2026B | All 1,861 points used. Each site-night carries a free zero point held to 0.006 mag. Fixes rotation, shape and five eclipse times (2026 Nov 10, Nov 29, Dec 1, Dec 3, Dec 7), each to 1 to 2 min. |
| Survey photometry | All 230 points used at quoted error. Compared with the model at the rotation and aspect of each exposure, so that geometry does not leak into H and G. Agrees with the light-curve zero point to 0.01 mag. |
| TDM-TN-022 (VISIR) | Set aside as a size. The visit (2020-05-02 03:20 to 04:24 UTC) fell on the middle of an eclipse that ran from about 01:45 to 05:40 UTC. Rev B predicts an effective diameter of 132.7 km for that hour, against a rotation mean of 152.8 km at that aspect. The 133 +/- 6 km measurement is sound; its use … |
| Albedo 0.063 (TDM-TN-022) | Set aside, for the same reason. |
| Density | Total mass over the volume of the two fitted ellipsoids. |
| H, G | Fitted with the shape model. G free. Rev A held G at 0.15; the survey data reject that at about 5 sigma (chi-square rises by 29). |
| Brightness from the spacecraft | H-G law extended from 12 to 82.6 deg. Standard H-G and H-G1-G2 laws for dark (C, P, D) and stony (S) asteroids, with typical literature coefficients, spread over 2.8 to 3.1 mag at that angle, hence 0.3 mag. |
| Checks | Rev A orbit reproduced from HST alone with header UTC and no light time (same chi-square 18.0, pole and separation; L at S3 47.8 deg). Occultation, light curves and astrometry give the same orbit when each is left out in turn. |
| Date | Change |
| 2022-03-11 | Rev A released. Slot S3 (nominal) confirmed to the Tandem project |
| 2026-12-12 | Rev B, for check. Period corrected from alias, light time applied, size taken from occultation and eclipses, shapes added. S3 no longer meets goal G-1. Slot S4 recommended |

**Sheet: Slot check**

| Slots against TDM-REQ-014 issue C, line by line. Revision B |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Distances in km, hours relative to closest approach (CA, TDB), 1-sigma in brackets. Geometry in ecliptic J2000. |   |   |   |   |   |   |
| Line | Test | S1 | S2 | S3 (nominal) | S4 (recommended) | S5 |
| R-1 | No shadow of one body on the other, CA - 2 h to CA + 1 h. Smallest gap between shadow and body, penumbra included | Met. Gap 387 (5) | Not met. B is in the shadow of A from CA - 0.05 h to CA + 1 h and beyond | Met. Gap 197 (5) | Met. Gap 512 (3) | Met. Gap 449 (4) |
| R-2 | Range to centre of B at least 600 after 3 sigma | Met. 1,551 (6) | Met. 1,739 (5) | Met. 1,574 (4) | Met. 1,145 (4); 1,133 at 3 sigma | Met. 671 (3); 662 at 3 sigma |
| R-3 | Trajectory correction at most 3.0 m/s | Not met. 4.9 | Met. 2.3 | Met. 0 | Met. 2.3; 0.7 in hand | Not met. 4.9 |
| G-1 | Range to centre of B within 1,400 | Missed by 151. 15.5 m per pixel | Missed by 339. 17.4 m per pixel | Missed by 174. 15.7 m per pixel | Met, 255 in hand. 11.4 m per pixel | Met. 6.7 m per pixel |
| G-2 | Projected separation of A and B at least 350, CA - 12 h to CA - 1 h | Missed. Below 350 from CA - 12 h to CA - 6.1 h; least 221 | Met. Least 523 | Met. Least 556 | Missed by up to 111. Below 350 from CA - 5.5 h (0.15 h) to CA - 1 h, 4.5 h of 11; least 239 at CA - 1 h | Missed. Below 350 from CA - 12 h to CA - 3.6 h; least 217 |
| Section 5 | Projected separation at the last image for the ground update, CA - 7 h | 325: interferes | 629 | 662 | 394: clear of the limit | 260: interferes |
| Result |   | Fails a requirement | Fails a requirement | Meets R-1 to R-3 and G-2 | Meets R-1 to R-3 and G-1 | Fails a requirement |
| Image scale is 14 m per pixel at 1,400 km, in proportion to range. |   |   |   |   |   |   |
| After CA - 1 h in slot S4 the projected separation keeps falling, to 217 km at CA + 1.5 h. The two outlines never touch. |   |   |   |   |   |   |

**Sheet: Brightness**

| Predicted V magnitude of the unresolved pair from the spacecraft. Revision B |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Johnson V. Times TDB. Sun-target-spacecraft angle held at 82.6 deg. Days before closest approach (CA). |   |   |   |   |   |   |   |   |   |   |
| Slot | Days before CA | Date (TDB) | Range (million km) | Range (au) | Sun distance (au) | V, rotation mean | V at that instant | 1-sigma | of which measured terms | Phase angle if not held (deg) |
| S4 | 90 | 2032-04-22 12:00 | 61.4304 | 0.4106 | 5.124 | 12.63 | 12.38 | 0.3 | 0.06 | 76.8 |
| S4 | 60 | 2032-05-22 12:00 | 40.9536 | 0.2738 | 5.141 | 11.75 | 11.72 | 0.3 | 0.06 | 78.7 |
| S4 | 30 | 2032-06-21 12:00 | 20.4768 | 0.1369 | 5.157 | 10.25 | 10.54 | 0.3 | 0.06 | 80.7 |
| S4 | 10 | 2032-07-11 12:00 | 6.8256 | 0.0456 | 5.169 | 7.87 | 7.63 | 0.3 | 0.06 | 82 |
| S1 | 90 | 2032-04-21 00:00 | 61.4304 | 0.4106 | 5.124 | 12.62 | 13.14 | 0.3 | 0.06 | 76.8 |
| S1 | 60 | 2032-05-21 00:00 | 40.9536 | 0.2738 | 5.141 | 11.75 | 12.04 | 0.3 | 0.06 | 78.7 |
| S1 | 30 | 2032-06-20 00:00 | 20.4768 | 0.1369 | 5.157 | 10.25 | 10.26 | 0.3 | 0.06 | 80.7 |
| S1 | 10 | 2032-07-10 00:00 | 6.8256 | 0.0456 | 5.169 | 7.87 | 7.87 | 0.3 | 0.06 | 82 |
| S2 | 90 | 2032-04-21 12:00 | 61.4304 | 0.4106 | 5.124 | 12.62 | 12.92 | 0.3 | 0.06 | 76.8 |
| S2 | 60 | 2032-05-21 12:00 | 40.9536 | 0.2738 | 5.141 | 11.75 | 11.76 | 0.3 | 0.06 | 78.7 |
| S2 | 30 | 2032-06-20 12:00 | 20.4768 | 0.1369 | 5.157 | 10.25 | 10 | 0.3 | 0.06 | 80.7 |
| S2 | 10 | 2032-07-10 12:00 | 6.8256 | 0.0456 | 5.169 | 7.87 | 8.16 | 0.3 | 0.06 | 82 |
| S3 | 90 | 2032-04-22 00:00 | 61.4304 | 0.4106 | 5.124 | 12.62 | 12.64 | 0.3 | 0.06 | 76.8 |
| S3 | 60 | 2032-05-22 00:00 | 40.9536 | 0.2738 | 5.141 | 11.75 | 11.5 | 0.3 | 0.06 | 78.7 |
| S3 | 30 | 2032-06-21 00:00 | 20.4768 | 0.1369 | 5.157 | 10.25 | 10.22 | 0.3 | 0.06 | 80.7 |
| S3 | 10 | 2032-07-11 00:00 | 6.8256 | 0.0456 | 5.169 | 7.87 | 7.93 | 0.3 | 0.06 | 82 |
| S5 | 90 | 2032-04-23 00:00 | 61.4304 | 0.4106 | 5.124 | 12.63 | 12.59 | 0.3 | 0.06 | 76.8 |
| S5 | 60 | 2032-05-23 00:00 | 40.9536 | 0.2738 | 5.141 | 11.75 | 12.04 | 0.3 | 0.06 | 78.7 |
| S5 | 30 | 2032-06-22 00:00 | 20.4768 | 0.1369 | 5.157 | 10.26 | 10.35 | 0.3 | 0.06 | 80.7 |
| S5 | 10 | 2032-07-12 00:00 | 6.8256 | 0.0456 | 5.169 | 7.87 | 7.79 | 0.3 | 0.06 | 82 |
| V = 12.0 | Days before CA | Date, slot S4 (TDB) | 1-sigma (days) | Meaning |   |   |   |   |   |   |
| Rotation mean | 67 | 2032-05-15 | 9 | Planning value. The range 58 to 77 days follows from 0.3 mag on the phase darkening |   |   |   |   |   |   |
| First touch | 75 | 2032-05-07 | 9 | First lightcurve maximum at V = 12.0 or brighter |   |   |   |   |   |   |
| Stays brighter | 49 | 2032-06-02 | 9 | From this day on the pair is brighter than 12.0 at every rotation, eclipses included |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |
| The measured terms are H, G, shape and rotation. The remaining error is the step from 12 deg phase, where the data stop, to 82.6 deg. No data in the folder test it. The 1-sigma of 0.3 mag is a judgement from the spread of phase laws. |   |   |   |   |   |   |   |   |   |   |
| Outside eclipses V swings from 0.25 mag brighter to 0.29 mag fainter than the mean in one rotation (4.21 d, two maxima). Eclipses take it to 0.85 mag fainter for a few hours, twice per orbit. |   |   |   |   |   |   |   |   |   |   |
| TDM-REQ-014 section 5 says to hold the angle at its CA value. We took the value on the incoming line at CA, 82.6 deg. At the CA instant itself the spacecraft is over the sunlit side and the angle is 7.4 deg for a few minutes; holding that value would make every entry 2.4 mag brighter and would not … |   |   |   |   |   |   |   |   |   |   |
| Last column: the true angle, with the Sun direction changing along the orbit. Using it makes V about 0.2 mag brighter at 90 days and no different at 10 days. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Changes from Rev A**

| Rev A and Rev B side by side |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Parameter | Unit | Rev A | Rev A 1-sigma | Rev B | Rev B 1-sigma | Change | Why |
| Period | d | 4.2289 | 0 | 4.2139 | 0 | -0.0151 | One-cycle alias removed |
| Semi-major axis (B relative to A) | km | 692.2 | 5 | 689.7 | 2.4 | -2.5 | Within error. More data |
| Pole longitude | deg | 354.6 | 0.8 | 354.18 | 0.13 | -0.42 | Within error |
| Pole latitude | deg | -39 | 0.7 | -38.56 | 0.29 | 0.44 | Within error |
| Orbital longitude of B at epoch | deg | 203.65 | 0.58 | 336.43 | 0.1 |   | Different epochs; not comparable as listed. See slot positions below |
| System gravitational parameter | km^3/s^2 | 0.0981 | 0.0021 | 0.0972 | 0.001 | -0.0009 | Within error |
| System mass | kg | 1.469e+18 | 31000000000000000 | 1.45622983528025e+18 | 15000000000000000 | -12770164719753200 | Within error |
| Effective diameter, both components | km | 133 | 6 | 153.3 | 0.8 | 20.3 | VISIR observed mid-eclipse |
| Diameter of A (larger component) | km | 97.9 | 4.5 | 116.635 | 0.8 | 18.7345 | Occultation chords; VISIR size set aside |
| Diameter of B (smaller component) | km | 90.1 | 4.2 | 107.441 | 0.8 | 17.3409 | Occultation chords; VISIR size set aside |
| Bulk density | g/cm^3 | 1.68 | 0.23 | 0.9838 | 0.02 | -0.6962 | Same mass, 1.7 times the volume |
| Absolute magnitude | mag | 8 | 0.02 | 8.04 | 0.02 | 0.04 | Rotation mean at a stated aspect; G free |
| Slope parameter |   | 0.15 |   | 0.11 | 0.02 | -0.04 | Fitted instead of default |
| Geometric albedo |   | 0.063 | 0.006 | 0.046 | 0.001 | -0.017 | Follows the larger size |
| Slot: B relative to A, km, ecliptic J2000 |   | Rev A X, Y, Z |   | Rev B X, Y, Z |   | Distance moved | L, Rev A to Rev B (deg) |
| S1 |   | -212, 572, -327 |   | 353, -343, 484 |   | 1346.34 | 322.6 to 116.3 |
| S2 |   | 104, 683, 49 |   | 88, -656, 193 |   | 1346.99 | 5.2 to 159.0 |
| S3 |   | 364, 433, 398 |   | -223, -621, -199 |   | 1346.61 | 47.8 to 201.7 |
| S4 |   | 433, -45, 538 |   | -416, -257, -486 |   | 1347.27 | 90.3 to 244.4 |
| S5 |   | 273, -499, 394 |   | -388, 244, -515 |   | 1347.51 | 132.9 to 287.1 |
| Where the change in L at S3 comes from (Rev A 47.8 deg) |   |   |   | deg |   |   |   |
| Light time and TDB in place of header UTC, same alias |   |   |   | 0.7 |   |   |   |
| Correct period alias, HST data alone |   |   |   | 149.1 |   |   |   |
| Occultation, light curves, Keck and survey added |   |   |   | 4.1 |   |   |   |
| Sum: Rev B 201.7 deg |   |   |   | 153.9 |   |   |   |
| At the 2016 epoch of Rev A, light time alone moves L by about 2 deg (24 km). Refitting the period absorbs part of it by 2032. |   |   |   |   |   |   |   |

**Sheet: Covariance**

| Correlation of the orbit elements, Revision B |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| For propagating to other times. Same frame, epoch and time scale as the Parameters sheet. Fit and modelling terms included. |   |   |   |   |   |   |
|   | 1-sigma | a (km) | P (d) | lambda\_p (deg) | beta\_p (deg) | L0 (deg) |
| a (km) | 2.4417 | 1 | -0.011 | -0.492 | -0.977 | -0.635 |
| P (d) | 0 | -0.011 | 1 | 0.575 | -0.06 | -0.513 |
| lambda\_p (deg) | 0.1259 | -0.492 | 0.575 | 1 | 0.405 | -0.245 |
| beta\_p (deg) | 0.2856 | -0.977 | -0.06 | 0.405 | 1 | 0.685 |
| L0 (deg) | 0.1036 | -0.635 | -0.513 | -0.245 | 0.685 | 1 |
