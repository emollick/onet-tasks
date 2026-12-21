# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TDM-REQ-014\_arrival\_geometry.docx

[Open the file](inputs/TDM-REQ-014_arrival_geometry.docx) · Word document, 38 KB

#### Tandem arrival geometry at TT-2: requirements and goals

TDM-REQ-014, issue C, 16 November 2026. Owner: Roy Lane, Optical Navigation. Agreed with the Tandem project by Alejandra Gomez.

##### 1. Trajectory at arrival

The spacecraft flies past TT-2 once. For target work inside 90 days of closest approach (CA) the relative motion is treated as a straight line at constant speed. Values below hold for every slot.

| Quantity                                                               | Value                                                                                                                                                   |
|------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Relative velocity, spacecraft minus TT-2, unit vector (ecliptic J2000) | (-0.83000, -0.24717, -0.50000)                                                                                                                          |
| Relative speed                                                         | 7.90 km/s                                                                                                                                               |
| Aim point                                                              | 1,050 km from the centre of component A, in the plane through A normal to the relative velocity, in the direction of the Sun as projected on that plane |
| CA                                                                     | The moment the spacecraft is closest to the centre of A                                                                                                 |

Component A is the larger of the two.

##### 2. Arrival slots

| Slot | CA (TDB)            | Shift | Trajectory correction cost |
|------|---------------------|-------|----------------------------|
| S1   | 2032-07-20 00:00:00 | -24 h | 4.9 m/s                    |
| S2   | 2032-07-20 12:00:00 | -12 h | 2.3 m/s                    |
| S3   | 2032-07-21 00:00:00 | 0     | 0 (nominal)                |
| S4   | 2032-07-21 12:00:00 | +12 h | 2.3 m/s                    |
| S5   | 2032-07-22 00:00:00 | +24 h | 4.9 m/s                    |

Deep Space Network booking allows these five slots only. The slot is fixed at the freeze; later changes are not planned for.

##### 3. Requirements

| No. | The arrival shall satisfy                                                                                                         |
|-----|-----------------------------------------------------------------------------------------------------------------------------------|
| R-1 | No part of either component is in the shadow of the other at any time from CA - 2 h to CA + 1 h.                                  |
| R-2 | The spacecraft passes no closer than 600 km to the centre of component B, with the 3-sigma error of the reference model included. |
| R-3 | The trajectory correction for the slot change is no more than 3.0 m/s.                                                            |

##### 4. Goals

| No. | The arrival should satisfy                                                                                                                                                                                                      |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| G-1 | The spacecraft passes within 1,400 km of the centre of component B. This is the range at which the narrow-angle camera gives the 14 m per pixel needed for the crater and shape work on B.                                      |
| G-2 | From CA - 12 h to CA - 1 h the centres of A and B are at least 350 km apart as projected on the plane normal to the relative velocity. Below this, limb-fitted centres of the two bodies begin to interfere in approach images. |

The goals are not ranked. If one is missed, the slot recommendation states by how much, for how long and with what effect.

##### 5. Approach images

Optical navigation images start when the unresolved pair reaches V = 12.0 as seen from the spacecraft. The last image that can enter the final ground update to pointing is taken at CA - 7 h. After that the spacecraft tracks A on board with the wide-angle camera, and narrow-angle pointing at B follows the uplinked reference model.

For brightness predictions hold the Sun-target-spacecraft angle at its CA value.

##### 6. Change record

| Issue | Date       | Change                                                      |
|-------|------------|-------------------------------------------------------------|
| A     | 2021-08-30 | First issue                                                 |
| B     | 2022-02-14 | Slots S1 and S5 added                                       |
| C     | 2026-11-16 | Section 5 pointing cut-off moved from CA - 10 h to CA - 7 h |

## TDM-TN-022\_VISIR\_radiometry.pdf

[Open the file](inputs/TDM-TN-022_VISIR_radiometry.pdf) · PDF, 3 KB

```
TDM-TN-022 issue 1
Page 1
Maumelle Astrodynamics, Inc.
Radiometric size of TT-2 from VLT/VISIR imaging
TDM-TN-022, issue 1. Carmen Bryant, 14 September 2020. Tandem target characterization, task 2.3
1. Observation
TT-2 was imaged in service mode with VISIR in the B10.7 and Q2 filters. The programme was allocated
two visits. The first was executed on 2020 May 2 between 03:20 and 04:24 UTC (filters interleaved,
chop/nod perpendicular). The second, planned for the following week, was lost to cloud and not
rescheduled. The pair is unresolved at both wavelengths (diffraction limit 0.28 and 0.49 arcsec). Photometric
standards before and after agree to 4 per cent (B10.7) and 7 per cent (Q2).
Filter
Wavelength (um)
Mid-time (UTC)
Flux (mJy)
1-sigma (mJy)
B10.7
10.65
2020-05-02 03:51
282
14
Q2
18.72
2020-05-02 03:53
1606
130
Geometry at mid-time: heliocentric distance 5.092 au, observer distance 4.356 au, phase angle 8.4 degrees.
2. Thermal model
The fluxes were fitted with the near-Earth asteroid thermal model (NEATM), emissivity 0.90, with the
diameter and the beaming parameter free. Visible input was H = 8.00 with G = 0.15 from the survey
photometry then in hand. The output is the diameter of one sphere with the same emitting cross-section as
the two components together.
Quantity
Value
1-sigma
Effective diameter, both components
133 km
6 km
Beaming parameter
0.93
0.07
Geometric albedo, V
0.063
0.006
Sub-solar temperature
181 K
4 K
3. Use
The error includes flux calibration and the spread between fixed and free beaming parameter. No rotational
correction was made because no lightcurve was available. The HST magnitude difference (0.18 mag,
F606W) can be used to divide the cross-section between components on the assumption of equal albedo.
The value is adopted for TRM Rev A as the size of the pair.
```

## TDM-TN-041\_occultation\_report.pdf

[Open the file](inputs/TDM-TN-041_occultation_report.pdf) · PDF, 76 KB

```
--- page 1 of 2 ---
TDM-TN-041 issue 2
Page 1
Maumelle Astrodynamics, Inc.
Stellar occultation by TT-2, 2025 November 7: field report
TDM-TN-041, issue 2. Luis Dunn, 22 January 2026. Tandem target characterization, task 4.1
1. Event
TT-2 passed in front of a G = 11.9 star at about 06:41 UTC on 2025 November 7. The shadow crossed the
south-central United States from east to west. Fourteen stations were set out in two fences, one across
Arkansas, southern Missouri and eastern Oklahoma and one across Louisiana and east Texas. All fourteen
recorded usable data. Twelve saw a disappearance and reappearance and two had none.
Sky-plane speed of the star relative to TT-2 was 17.56 km/s. The star's projected diameter at TT-2 is 0.2 km
and the Fresnel scale is 0.5 km; neither affects the timings at the quoted errors. No secondary events were
seen. Each positive station recorded a single event.
2. Timing
Station equipment and time sources are listed station by station in the chord workbook
(TT-2_occultation_2025-11-07_chords.xlsx). D and R times were extracted from the recordings by one
analyst with one procedure: square-well fit with the integration time included. Errors are those of the fit to
each recording.
3. Reduction to the sky plane
Geodetic station positions (WGS 84) and the D and R times were projected on the plane through TT-2
normal to the star direction. The origin is the barycentre predicted by orbit solution TDM-ORB-09. The
prediction was expected to be good to about 40 km, so a common offset of all chords is of no significance.
The axes are east (xi) and north (eta) on the sky, J2000. A point (xi, eta) at D or R is a point on the limb of
the body as seen on the sky at that moment.

--- page 2 of 2 ---
TDM-TN-041 issue 2
Page 2
Figure 1. Reduced chords from the workbook. Crosses are the two stations with no event.
4. Status
The chords are released for analysis. No limb fit has been made and no size or relative position is quoted
here. Station teams are thanked for their work on a cold night.
```

## TT-2\_TRM\_RevA.xlsx

[Open the file](inputs/TT-2_TRM_RevA.xlsx) · Excel workbook, 8 KB

**Sheet: Parameters**

| Tandem target reference model (TRM), target TT-2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Revision A, 2022-03-11. Prepared: C. Bryant. Checked: R. Lane |   |   |   |   |   |   |
| Group | Parameter | Symbol | Value | 1-sigma | Unit | Frame / time scale / note |
| Mutual orbit | Period | P | 4.2289 | 0 | d | Sidereal |
| Mutual orbit | Semi-major axis (B relative to A) | a | 692.2 | 5 | km |   |
| Mutual orbit | Eccentricity | e | 0 |   |   | Circular adopted |
| Mutual orbit | Pole longitude | lambda\_p | 354.6 | 0.8 | deg | Ecliptic J2000 |
| Mutual orbit | Pole latitude | beta\_p | -39 | 0.7 | deg | Ecliptic J2000 |
| Mutual orbit | Orbital longitude of B at epoch | L0 | 203.65 | 0.58 | deg | Measured from the ascending node of the mutual orbit on the ecliptic, in the direction of motion |
| Mutual orbit | Epoch of L0 | t0 | 2,457,613.10 |   | JD | UTC, image header times |
| Mass | System gravitational parameter | GM | 0.0981 | 0.0021 | km^3/s^2 |   |
| Mass | System mass | M | 1.469e+18 | 3.1e+16 | kg | G = 6.6743e-11 |
| Size | Effective diameter, both components | D\_eff | 133 | 6 | km | TDM-TN-022 |
| Size | Diameter of A (larger component) | D\_A | 97.9 | 4.5 | km | Sphere; equal albedo |
| Size | Diameter of B (smaller component) | D\_B | 90.1 | 4.2 | km | Sphere; equal albedo |
| Size | Axis ratios | a:b:c | 1:1:1 |   |   | No data |
| Bulk | Bulk density | rho | 1.68 | 0.23 | g/cm^3 | A and B equal |
| Brightness | Absolute magnitude | H | 8 | 0.02 | mag | V, G fixed |
| Brightness | Slope parameter | G | 0.15 |   |   | Default value |
| Brightness | Geometric albedo | p\_V | 0.063 | 0.006 |   | TDM-TN-022 |

**Sheet: Arrival states**

| Position of B relative to A, ecliptic and equinox J2000, km. Revision A |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Slot | Closest approach (TDB) | L (deg) | X | Y | Z | 1-sigma per axis | Meets TDM-REQ-014? |
| S1 | 2032-07-20 00:00:00 | 322.6 | -212 | 572 | -327 | 12 | No: R-2, R-3 |
| S2 | 2032-07-20 12:00:00 | 5.2 | 104 | 683 | 49 | 12 | No: R-2 |
| S3 | 2032-07-21 00:00:00 | 47.8 | 364 | 433 | 398 | 12 | Yes, all requirements and goals |
| S4 | 2032-07-21 12:00:00 | 90.3 | 433 | -45 | 538 | 12 | No: G-2 |
| S5 | 2032-07-22 00:00:00 | 132.9 | 273 | -499 | 394 | 12 | No: R-3, G-1, G-2 |

**Sheet: Basis and log**

| Item | Basis |
|---|---|
| Orbit | Weighted least squares on relative astrometry, HST visits o101-o105 and p201-p205, circular orbit, five parameters (a, P, pole, epoch phase). Chi-square 18.0 for 15 degrees of freedom. |
| Period | Best value from a scan of 4.165 to 4.265 d. |
| Times | Mid-exposure UTC from the image headers. |
| Keck visits q301-q304 | Received, not used in this revision. |
| Size | TDM-TN-022, divided between components with dmag = 0.18. |
| Density | Mass over the volume of two spheres. |
| H, G, albedo | Survey photometry to February 2022, G fixed at 0.15. Albedo from TDM-TN-022. |
| Date | Change |
| 2022-03-04 | Draft to R. Lane for check |
| 2022-03-11 | Rev A released. Slot S3 (nominal) confirmed to the Tandem project |

## TT-2\_ephemeris\_arrival\_2032.csv

[Open the file](inputs/TT-2_ephemeris_arrival_2032.csv) · CSV table, 10 KB

| # TT-2 system barycentre | heliocentric | solution TDM-ORB-11 (2026-10-02) | daily at 0h TDB |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # Geometric (no light time). Ecliptic and equinox J2000 | km and km/s |   |   |   |   |   |   |   |
| jd\_tdb | date | hel\_x | hel\_y | hel\_z | hel\_vx | hel\_vy | hel\_vz | r\_au |
| 2463337.5 | 2032-04-15 | -74438871 | -750749588 | 132426237 | 12.94733 | -2.48432 | -1.29078 | 5.120162 |
| 2463338.5 | 2032-04-16 | -73320141 | -750963406 | 132314568 | 12.94921 | -2.46517 | -1.29415 | 5.120712 |
| 2463339.5 | 2032-04-17 | -72201248 | -751175569 | 132202607 | 12.95107 | -2.44601 | -1.29753 | 5.121263 |
| 2463340.5 | 2032-04-18 | -71082197 | -751386077 | 132090355 | 12.95289 | -2.42686 | -1.30090 | 5.121814 |
| 2463341.5 | 2032-04-19 | -69962989 | -751594930 | 131977812 | 12.95469 | -2.40771 | -1.30426 | 5.122365 |
| 2463342.5 | 2032-04-20 | -68843628 | -751802129 | 131864979 | 12.95646 | -2.38856 | -1.30762 | 5.122916 |
| 2463343.5 | 2032-04-21 | -67724114 | -752007673 | 131751855 | 12.95820 | -2.36940 | -1.31098 | 5.123467 |
| 2463344.5 | 2032-04-22 | -66604452 | -752211562 | 131638442 | 12.95991 | -2.35025 | -1.31433 | 5.124019 |
| 2463345.5 | 2032-04-23 | -65484643 | -752413797 | 131524739 | 12.96159 | -2.33111 | -1.31768 | 5.124570 |
| 2463346.5 | 2032-04-24 | -64364690 | -752614377 | 131410746 | 12.96324 | -2.31196 | -1.32103 | 5.125121 |
| 2463347.5 | 2032-04-25 | -63244596 | -752813303 | 131296465 | 12.96486 | -2.29281 | -1.32437 | 5.125673 |
| 2463348.5 | 2032-04-26 | -62124362 | -753010575 | 131181896 | 12.96646 | -2.27367 | -1.32771 | 5.126224 |
| 2463349.5 | 2032-04-27 | -61003993 | -753206192 | 131067038 | 12.96802 | -2.25452 | -1.33104 | 5.126776 |
| 2463350.5 | 2032-04-28 | -59883489 | -753400156 | 130951892 | 12.96956 | -2.23538 | -1.33437 | 5.127328 |
| 2463351.5 | 2032-04-29 | -58762854 | -753592466 | 130836459 | 12.97107 | -2.21624 | -1.33769 | 5.127879 |
| 2463352.5 | 2032-04-30 | -57642090 | -753783122 | 130720739 | 12.97254 | -2.19709 | -1.34101 | 5.128431 |
| 2463353.5 | 2032-05-01 | -56521199 | -753972124 | 130604732 | 12.97399 | -2.17796 | -1.34433 | 5.128983 |
| 2463354.5 | 2032-05-02 | -55400184 | -754159472 | 130488438 | 12.97541 | -2.15882 | -1.34765 | 5.129535 |
| 2463355.5 | 2032-05-03 | -54279048 | -754345167 | 130371859 | 12.97680 | -2.13968 | -1.35095 | 5.130087 |
| 2463356.5 | 2032-05-04 | -53157793 | -754529209 | 130254994 | 12.97817 | -2.12055 | -1.35426 | 5.130639 |
| 2463357.5 | 2032-05-05 | -52036422 | -754711598 | 130137843 | 12.97950 | -2.10141 | -1.35756 | 5.131191 |
| 2463358.5 | 2032-05-06 | -50914937 | -754892333 | 130020407 | 12.98081 | -2.08228 | -1.36086 | 5.131744 |
| 2463359.5 | 2032-05-07 | -49793340 | -755071416 | 129902687 | 12.98208 | -2.06315 | -1.36415 | 5.132296 |
| 2463360.5 | 2032-05-08 | -48671634 | -755248846 | 129784682 | 12.98333 | -2.04402 | -1.36744 | 5.132848 |
| 2463361.5 | 2032-05-09 | -47549821 | -755424623 | 129666393 | 12.98455 | -2.02490 | -1.37072 | 5.133400 |
| 2463362.5 | 2032-05-10 | -46427905 | -755598748 | 129547821 | 12.98574 | -2.00577 | -1.37401 | 5.133953 |
| 2463363.5 | 2032-05-11 | -45305887 | -755771220 | 129428965 | 12.98690 | -1.98665 | -1.37728 | 5.134505 |
| 2463364.5 | 2032-05-12 | -44183770 | -755942041 | 129309827 | 12.98803 | -1.96753 | -1.38056 | 5.135058 |
| 2463365.5 | 2032-05-13 | -43061556 | -756111209 | 129190405 | 12.98913 | -1.94841 | -1.38382 | 5.135610 |
| 2463366.5 | 2032-05-14 | -41939249 | -756278725 | 129070702 | 12.99021 | -1.92929 | -1.38709 | 5.136163 |
| 2463367.5 | 2032-05-15 | -40816849 | -756444590 | 128950716 | 12.99125 | -1.91017 | -1.39035 | 5.136716 |
| 2463368.5 | 2032-05-16 | -39694361 | -756608803 | 128830450 | 12.99227 | -1.89106 | -1.39361 | 5.137269 |
| 2463369.5 | 2032-05-17 | -38571786 | -756771365 | 128709902 | 12.99326 | -1.87195 | -1.39686 | 5.137821 |
| 2463370.5 | 2032-05-18 | -37449127 | -756932275 | 128589073 | 12.99422 | -1.85284 | -1.40011 | 5.138374 |
| 2463371.5 | 2032-05-19 | -36326386 | -757091535 | 128467963 | 12.99515 | -1.83373 | -1.40335 | 5.138927 |
| 2463372.5 | 2032-05-20 | -35203566 | -757249144 | 128346574 | 12.99605 | -1.81462 | -1.40659 | 5.139480 |
| 2463373.5 | 2032-05-21 | -34080669 | -757405102 | 128224905 | 12.99692 | -1.79552 | -1.40983 | 5.140033 |
| 2463374.5 | 2032-05-22 | -32957698 | -757559410 | 128102956 | 12.99777 | -1.77642 | -1.41306 | 5.140586 |
| 2463375.5 | 2032-05-23 | -31834655 | -757712067 | 127980728 | 12.99859 | -1.75732 | -1.41629 | 5.141139 |
| 2463376.5 | 2032-05-24 | -30711543 | -757863075 | 127858222 | 12.99937 | -1.73822 | -1.41951 | 5.141692 |
| 2463377.5 | 2032-05-25 | -29588364 | -758012433 | 127735437 | 13.00013 | -1.71913 | -1.42273 | 5.142245 |
| 2463378.5 | 2032-05-26 | -28465121 | -758160141 | 127612374 | 13.00087 | -1.70004 | -1.42594 | 5.142798 |
| 2463379.5 | 2032-05-27 | -27341816 | -758306200 | 127489034 | 13.00157 | -1.68095 | -1.42916 | 5.143351 |
| 2463380.5 | 2032-05-28 | -26218451 | -758450609 | 127365416 | 13.00224 | -1.66186 | -1.43236 | 5.143905 |
| 2463381.5 | 2032-05-29 | -25095029 | -758593370 | 127241522 | 13.00289 | -1.64278 | -1.43557 | 5.144458 |
| 2463382.5 | 2032-05-30 | -23971553 | -758734482 | 127117351 | 13.00350 | -1.62370 | -1.43876 | 5.145011 |
| 2463383.5 | 2032-05-31 | -22848024 | -758873945 | 126992904 | 13.00409 | -1.60462 | -1.44196 | 5.145564 |
| 2463384.5 | 2032-06-01 | -21724446 | -759011760 | 126868180 | 13.00465 | -1.58554 | -1.44515 | 5.146118 |
| 2463385.5 | 2032-06-02 | -20600821 | -759147927 | 126743182 | 13.00518 | -1.56647 | -1.44834 | 5.146671 |
| 2463386.5 | 2032-06-03 | -19477151 | -759282446 | 126617908 | 13.00569 | -1.54740 | -1.45152 | 5.147224 |
| 2463387.5 | 2032-06-04 | -18353439 | -759415318 | 126492360 | 13.00616 | -1.52833 | -1.45470 | 5.147778 |
| 2463388.5 | 2032-06-05 | -17229687 | -759546542 | 126366537 | 13.00661 | -1.50927 | -1.45787 | 5.148331 |
| 2463389.5 | 2032-06-06 | -16105897 | -759676119 | 126240440 | 13.00703 | -1.49020 | -1.46104 | 5.148885 |
| 2463390.5 | 2032-06-07 | -14982073 | -759804050 | 126114070 | 13.00742 | -1.47115 | -1.46420 | 5.149438 |
| 2463391.5 | 2032-06-08 | -13858216 | -759930333 | 125987426 | 13.00778 | -1.45209 | -1.46737 | 5.149992 |
| 2463392.5 | 2032-06-09 | -12734330 | -760054971 | 125860509 | 13.00811 | -1.43304 | -1.47052 | 5.150545 |
| 2463393.5 | 2032-06-10 | -11610415 | -760177962 | 125733320 | 13.00842 | -1.41399 | -1.47367 | 5.151099 |

… (55 more rows in the original file)

## TT-2\_ephemeris\_geocentric.csv

[Open the file](inputs/TT-2_ephemeris_geocentric.csv) · CSV table, 290 KB

| # TT-2 system barycentre | heliocentric orbit solution TDM-ORB-11 (2026-10-02) | 2-day steps at 0h UTC |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Vectors ecliptic and equinox J2000 | km. At observer time t: geo\_ = target(t - LT) - Earth(t); hel\_ = target(t - LT) - Sun |   |   |   |   |   |   |   |   |   |   |   |   |
| # r | delta in au; lt\_min one-way light time | minutes; phase Sun-target-observer | deg; ra | dec J2000 astrometric | deg |   |   |   |   |   |   |   |   |
| jd\_utc | date | hel\_x | hel\_y | hel\_z | geo\_x | geo\_y | geo\_z | r\_au | delta\_au | lt\_min | phase\_deg | ra\_deg | dec\_deg |
| 2456962.5 | 2014-11-01 | 189980378 | 748337541 | -147173512 | 73412300 | 656342080 | -147170404 | 5.253939 | 4.523018 | 37.6168 | 7.900 | 83.65993 | 10.73649 |
| 2456964.5 | 2014-11-03 | 187800663 | 748761543 | -146957147 | 74575237 | 652801151 | -146953904 | 5.252866 | 4.500600 | 37.4304 | 7.628 | 83.52794 | 10.68581 |
| 2456966.5 | 2014-11-05 | 185619419 | 749179428 | -146739583 | 75873868 | 649370407 | -146736209 | 5.251793 | 4.479024 | 37.2509 | 7.346 | 83.38395 | 10.63652 |
| 2456968.5 | 2014-11-07 | 183436664 | 749591190 | -146520820 | 77304197 | 646054690 | -146517318 | 5.250718 | 4.458324 | 37.0787 | 7.055 | 83.22827 | 10.58876 |
| 2456970.5 | 2014-11-09 | 181252414 | 749996821 | -146300859 | 78862048 | 642858705 | -146297235 | 5.249643 | 4.438533 | 36.9142 | 6.755 | 83.06124 | 10.54265 |
| 2456972.5 | 2014-11-11 | 179066687 | 750396314 | -146079702 | 80543073 | 639787016 | -146075959 | 5.248566 | 4.419684 | 36.7574 | 6.447 | 82.88323 | 10.49832 |
| 2456974.5 | 2014-11-13 | 176879500 | 750789662 | -145857350 | 82342755 | 636844035 | -145853492 | 5.247490 | 4.401809 | 36.6087 | 6.132 | 82.69465 | 10.45591 |
| 2456976.5 | 2014-11-15 | 174690871 | 751176858 | -145633803 | 84256411 | 634034017 | -145629836 | 5.246412 | 4.384938 | 36.4684 | 5.811 | 82.49597 | 10.41554 |
| 2456978.5 | 2014-11-17 | 172500816 | 751557895 | -145409063 | 86279202 | 631361055 | -145404991 | 5.245334 | 4.369100 | 36.3367 | 5.486 | 82.28766 | 10.37734 |
| 2456980.5 | 2014-11-19 | 170309352 | 751932767 | -145183131 | 88406133 | 628829071 | -145178959 | 5.244255 | 4.354323 | 36.2138 | 5.158 | 82.07026 | 10.34143 |
| 2456982.5 | 2014-11-21 | 168116498 | 752301466 | -144956009 | 90632067 | 626441809 | -144951741 | 5.243175 | 4.340632 | 36.0999 | 4.828 | 81.84432 | 10.30794 |
| 2456984.5 | 2014-11-23 | 165922271 | 752663985 | -144727696 | 92951721 | 624202835 | -144723339 | 5.242095 | 4.328052 | 35.9953 | 4.499 | 81.61044 | 10.27697 |
| 2456986.5 | 2014-11-25 | 163726687 | 753020319 | -144498195 | 95359681 | 622115524 | -144493753 | 5.241014 | 4.316606 | 35.9001 | 4.174 | 81.36925 | 10.24864 |
| 2456988.5 | 2014-11-27 | 161529764 | 753370459 | -144267507 | 97850406 | 620183059 | -144262986 | 5.239932 | 4.306314 | 35.8145 | 3.857 | 81.12142 | 10.22306 |
| 2456990.5 | 2014-11-29 | 159331519 | 753714400 | -144035632 | 100418232 | 618408422 | -144031038 | 5.238850 | 4.297195 | 35.7387 | 3.551 | 80.86762 | 10.20034 |
| 2456992.5 | 2014-12-01 | 157131970 | 754052135 | -143802573 | 103057386 | 616794394 | -143797910 | 5.237766 | 4.289266 | 35.6727 | 3.263 | 80.60857 | 10.18055 |
| 2456994.5 | 2014-12-03 | 154931135 | 754383657 | -143568329 | 105761987 | 615343546 | -143563605 | 5.236683 | 4.282540 | 35.6168 | 3.000 | 80.34501 | 10.16381 |
| 2456996.5 | 2014-12-05 | 152729030 | 754708959 | -143332903 | 108526056 | 614058238 | -143328122 | 5.235598 | 4.277030 | 35.5710 | 2.772 | 80.07769 | 10.15018 |
| 2456998.5 | 2014-12-07 | 150525674 | 755028036 | -143096296 | 111343528 | 612940610 | -143091464 | 5.234513 | 4.272747 | 35.5354 | 2.591 | 79.80741 | 10.13975 |
| 2457000.5 | 2014-12-09 | 148321083 | 755340881 | -142858509 | 114208251 | 611992583 | -142853632 | 5.233428 | 4.269697 | 35.5100 | 2.467 | 79.53493 | 10.13259 |
| 2457002.5 | 2014-12-11 | 146115275 | 755647487 | -142619543 | 117114006 | 611215855 | -142614628 | 5.232342 | 4.267885 | 35.4949 | 2.411 | 79.26107 | 10.12877 |
| 2457004.5 | 2014-12-13 | 143908267 | 755947848 | -142379399 | 120054505 | 610611894 | -142374451 | 5.231255 | 4.267314 | 35.4902 | 2.428 | 78.98664 | 10.12832 |
| 2457006.5 | 2014-12-15 | 141700078 | 756241958 | -142138079 | 123023408 | 610181941 | -142133105 | 5.230167 | 4.267985 | 35.4957 | 2.516 | 78.71244 | 10.13131 |
| 2457008.5 | 2014-12-17 | 139490724 | 756529810 | -141895583 | 126014324 | 609927001 | -141890589 | 5.229079 | 4.269895 | 35.5116 | 2.669 | 78.43928 | 10.13776 |
| 2457010.5 | 2014-12-19 | 137280224 | 756811398 | -141651914 | 129020828 | 609847849 | -141646906 | 5.227991 | 4.273039 | 35.5378 | 2.874 | 78.16798 | 10.14771 |
| 2457012.5 | 2014-12-21 | 135068594 | 757086716 | -141407073 | 132036463 | 609945019 | -141402056 | 5.226902 | 4.277410 | 35.5741 | 3.121 | 77.89933 | 10.16118 |
| 2457014.5 | 2014-12-23 | 132855852 | 757355759 | -141161060 | 135054755 | 610218811 | -141156042 | 5.225812 | 4.282999 | 35.6206 | 3.398 | 77.63413 | 10.17818 |
| 2457016.5 | 2014-12-25 | 130642017 | 757618519 | -140913878 | 138069219 | 610669287 | -140908864 | 5.224722 | 4.289794 | 35.6771 | 3.697 | 77.37313 | 10.19872 |
| 2457018.5 | 2014-12-27 | 128427104 | 757874990 | -140665526 | 141073366 | 611296267 | -140660524 | 5.223631 | 4.297780 | 35.7435 | 4.011 | 77.11711 | 10.22278 |
| 2457020.5 | 2014-12-29 | 126211133 | 758125168 | -140416008 | 144060719 | 612099337 | -140411023 | 5.222540 | 4.306941 | 35.8197 | 4.336 | 76.86679 | 10.25035 |
| 2457022.5 | 2014-12-31 | 123994121 | 758369046 | -140165324 | 147024817 | 613077840 | -140160362 | 5.221448 | 4.317258 | 35.9055 | 4.666 | 76.62288 | 10.28141 |
| 2457024.5 | 2015-01-02 | 121776084 | 758606617 | -139913475 | 149959223 | 614230885 | -139908542 | 5.220355 | 4.328711 | 36.0008 | 4.998 | 76.38607 | 10.31594 |
| 2457026.5 | 2015-01-04 | 119557042 | 758837877 | -139660463 | 152857540 | 615557343 | -139655566 | 5.219262 | 4.341278 | 36.1053 | 5.331 | 76.15701 | 10.35388 |
| 2457028.5 | 2015-01-06 | 117337012 | 759062819 | -139406289 | 155713414 | 617055848 | -139401434 | 5.218169 | 4.354932 | 36.2189 | 5.662 | 75.93632 | 10.39519 |
| 2457030.5 | 2015-01-08 | 115116011 | 759281437 | -139150955 | 158520545 | 618724805 | -139146147 | 5.217075 | 4.369649 | 36.3413 | 5.989 | 75.72459 | 10.43983 |
| 2457032.5 | 2015-01-10 | 112894057 | 759493726 | -138894462 | 161272698 | 620562384 | -138889708 | 5.215981 | 4.385399 | 36.4723 | 6.311 | 75.52239 | 10.48772 |
| 2457034.5 | 2015-01-12 | 110671168 | 759699680 | -138636811 | 163963707 | 622566530 | -138632117 | 5.214886 | 4.402155 | 36.6116 | 6.626 | 75.33022 | 10.53880 |
| 2457036.5 | 2015-01-14 | 108447362 | 759899294 | -138378003 | 166587491 | 624734962 | -138373375 | 5.213790 | 4.419884 | 36.7591 | 6.934 | 75.14858 | 10.59300 |
| 2457038.5 | 2015-01-16 | 106222656 | 760092562 | -138118041 | 169138057 | 627065177 | -138113485 | 5.212695 | 4.438555 | 36.9143 | 7.234 | 74.97790 | 10.65023 |
| 2457040.5 | 2015-01-18 | 103997068 | 760279477 | -137856926 | 171609508 | 629554455 | -137852447 | 5.211598 | 4.458133 | 37.0772 | 7.525 | 74.81860 | 10.71041 |
| 2457042.5 | 2015-01-20 | 101770617 | 760460036 | -137594659 | 173996056 | 632199861 | -137590262 | 5.210502 | 4.478585 | 37.2473 | 7.806 | 74.67105 | 10.77345 |
| 2457044.5 | 2015-01-22 | 99543319 | 760634232 | -137331241 | 176292028 | 634998252 | -137326933 | 5.209405 | 4.499876 | 37.4243 | 8.077 | 74.53558 | 10.83925 |
| 2457046.5 | 2015-01-24 | 97315193 | 760802060 | -137066674 | 178491870 | 637946281 | -137062459 | 5.208307 | 4.521968 | 37.6081 | 8.337 | 74.41249 | 10.90771 |
| 2457048.5 | 2015-01-26 | 95086257 | 760963515 | -136800959 | 180590163 | 641040401 | -136796844 | 5.207209 | 4.544826 | 37.7982 | 8.587 | 74.30204 | 10.97873 |
| 2457050.5 | 2015-01-28 | 92856529 | 761118591 | -136534098 | 182581621 | 644276873 | -136530088 | 5.206111 | 4.568411 | 37.9943 | 8.825 | 74.20445 | 11.05220 |
| 2457052.5 | 2015-01-30 | 90626027 | 761267283 | -136266093 | 184461106 | 647651767 | -136262192 | 5.205012 | 4.592686 | 38.1962 | 9.051 | 74.11991 | 11.12801 |
| 2457054.5 | 2015-02-01 | 88394767 | 761409585 | -135996945 | 186223629 | 651160975 | -135993158 | 5.203913 | 4.617613 | 38.4035 | 9.265 | 74.04858 | 11.20604 |
| 2457056.5 | 2015-02-03 | 86162770 | 761545493 | -135726655 | 187864361 | 654800211 | -135722987 | 5.202813 | 4.643152 | 38.6159 | 9.468 | 73.99059 | 11.28619 |
| 2457058.5 | 2015-02-05 | 83930052 | 761675002 | -135455225 | 189378635 | 658565021 | -135451680 | 5.201714 | 4.669266 | 38.8331 | 9.658 | 73.94602 | 11.36834 |
| 2457060.5 | 2015-02-07 | 81696632 | 761798105 | -135182656 | 190761959 | 662450789 | -135179240 | 5.200613 | 4.695915 | 39.0547 | 9.835 | 73.91495 | 11.45236 |
| 2457062.5 | 2015-02-09 | 79462528 | 761914799 | -134908950 | 192010012 | 666452742 | -134905666 | 5.199513 | 4.723060 | 39.2805 | 10.000 | 73.89740 | 11.53813 |
| 2457064.5 | 2015-02-11 | 77227758 | 762025078 | -134634109 | 193118657 | 670565962 | -134630962 | 5.198412 | 4.750663 | 39.5101 | 10.153 | 73.89338 | 11.62555 |
| 2457066.5 | 2015-02-13 | 74992340 | 762128938 | -134358134 | 194083944 | 674785388 | -134355127 | 5.197310 | 4.778686 | 39.7431 | 10.293 | 73.90289 | 11.71448 |
| 2457068.5 | 2015-02-15 | 72756292 | 762226373 | -134081027 | 194902112 | 679105828 | -134078164 | 5.196209 | 4.807090 | 39.9793 | 10.421 | 73.92588 | 11.80481 |
| 2457070.5 | 2015-02-17 | 70519632 | 762317378 | -133802789 | 195569599 | 683521963 | -133800074 | 5.195107 | 4.835837 | 40.2184 | 10.536 | 73.96229 | 11.89642 |
| 2457072.5 | 2015-02-19 | 68282380 | 762401948 | -133523422 | 196083039 | 688028358 | -133520859 | 5.194005 | 4.864889 | 40.4600 | 10.639 | 74.01203 | 11.98918 |

… (2,160 more rows in the original file)

## TT-2\_lightcurves\_2025-2026.csv

[Open the file](inputs/TT-2_lightcurves_2025-2026.csv) · CSV table, 68 KB

| # TT-2 unresolved time-series photometry | 1.0 m network. S. Alvarez | file closed 2026-12-10 |   |   |
|---|---|---|---|---|
| # jd\_utc  mid-exposure at the telescope. No light-time | distance or phase correction applied |   |   |   |
| # vmag  Johnson V | both components together; night zero points tied to reference stars | good to about 0.006 mag |   |   |
| # err   1-sigma random error only. Frames with clouds or trailed stars already removed |   |   |   |   |
| campaign | jd\_utc | site | vmag | err |
| 2025B | 2461019.33650 | CPT | 15.351 | 0.011 |
| 2025B | 2461019.35352 | CPT | 15.357 | 0.011 |
| 2025B | 2461019.36185 | TFN | 15.380 | 0.014 |
| 2025B | 2461019.37007 | CPT | 15.373 | 0.011 |
| 2025B | 2461019.37862 | TFN | 15.374 | 0.014 |
| 2025B | 2461019.38656 | CPT | 15.351 | 0.011 |
| 2025B | 2461019.39450 | TFN | 15.337 | 0.014 |
| 2025B | 2461019.40346 | CPT | 15.386 | 0.011 |
| 2025B | 2461019.41988 | CPT | 15.394 | 0.011 |
| 2025B | 2461019.42887 | TFN | 15.398 | 0.014 |
| 2025B | 2461019.43729 | CPT | 15.388 | 0.011 |
| 2025B | 2461019.44479 | TFN | 15.363 | 0.014 |
| 2025B | 2461019.45322 | CPT | 15.418 | 0.011 |
| 2025B | 2461019.46173 | TFN | 15.368 | 0.014 |
| 2025B | 2461019.47039 | CPT | 15.407 | 0.011 |
| 2025B | 2461019.47837 | TFN | 15.369 | 0.014 |
| 2025B | 2461019.48709 | CPT | 15.385 | 0.011 |
| 2025B | 2461019.49459 | TFN | 15.383 | 0.014 |
| 2025B | 2461019.50352 | CPT | 15.407 | 0.011 |
| 2025B | 2461019.51138 | TFN | 15.382 | 0.014 |
| 2025B | 2461019.51738 | LSC | 15.375 | 0.011 |
| 2025B | 2461019.51964 | CPT | 15.395 | 0.011 |
| 2025B | 2461019.52892 | TFN | 15.418 | 0.014 |
| 2025B | 2461019.53392 | LSC | 15.404 | 0.011 |
| 2025B | 2461019.53756 | CPT | 15.416 | 0.011 |
| 2025B | 2461019.54531 | TFN | 15.386 | 0.014 |
| 2025B | 2461019.55099 | LSC | 15.381 | 0.011 |
| 2025B | 2461019.56190 | TFN | 15.423 | 0.014 |
| 2025B | 2461019.56731 | LSC | 15.382 | 0.011 |
| 2025B | 2461019.58447 | LSC | 15.383 | 0.011 |
| 2025B | 2461019.59523 | TFN | 15.433 | 0.014 |
| 2025B | 2461019.60088 | LSC | 15.406 | 0.011 |
| 2025B | 2461019.61113 | TFN | 15.454 | 0.014 |
| 2025B | 2461019.61726 | LSC | 15.399 | 0.011 |
| 2025B | 2461019.62936 | TFN | 15.420 | 0.014 |
| 2025B | 2461019.63393 | LSC | 15.414 | 0.011 |
| 2025B | 2461019.64480 | TFN | 15.403 | 0.014 |
| 2025B | 2461019.65087 | LSC | 15.411 | 0.011 |
| 2025B | 2461019.66640 | LSC | 15.395 | 0.011 |
| 2025B | 2461019.70015 | LSC | 15.412 | 0.011 |
| 2025B | 2461019.71717 | LSC | 15.414 | 0.011 |
| 2025B | 2461019.73393 | LSC | 15.422 | 0.011 |
| 2025B | 2461019.75054 | LSC | 15.420 | 0.011 |
| 2025B | 2461019.76655 | LSC | 15.439 | 0.011 |
| 2025B | 2461019.78369 | LSC | 15.431 | 0.011 |
| 2025B | 2461019.80075 | LSC | 15.427 | 0.011 |
| 2025B | 2461020.35947 | TFN | 15.362 | 0.011 |
| 2025B | 2461020.37635 | TFN | 15.362 | 0.011 |
| 2025B | 2461020.39248 | TFN | 15.356 | 0.011 |
| 2025B | 2461020.40999 | TFN | 15.360 | 0.011 |
| 2025B | 2461020.42646 | TFN | 15.344 | 0.011 |
| 2025B | 2461020.46029 | TFN | 15.341 | 0.011 |
| 2025B | 2461020.49297 | TFN | 15.332 | 0.011 |
| 2025B | 2461020.50970 | TFN | 15.335 | 0.011 |
| 2025B | 2461020.52654 | TFN | 15.333 | 0.011 |

… (1,806 more rows in the original file)

## TT-2\_occultation\_2025-11-07\_chords.xlsx

[Open the file](inputs/TT-2_occultation_2025-11-07_chords.xlsx) · Excel workbook, 7 KB

**Sheet: Chords**

| TT-2 stellar occultation, 2025-11-07 UT. Station results, issue 2 (2026-01-22) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xi (km, + east) and eta (km, + north): sky-plane position of the star relative to the predicted TT-2 barycentre, computed from the D and R times as reported. Negative stations: point of closest approach to the nearer predicted body. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | State | Lat (deg) | Lon (deg E) | Alt (m) | Equipment | D (UTC) | R (UTC) | Err (s) | xi D | eta D | xi R | eta R | Result |
| TT01 | TX | 29.9719 | -95.8013 | 248 | CMOS, GPS-disciplined shutter log | 06:41:54.63 | 06:41:59.62 | 0.04 | 157.8 | -297.6 | 241.9 | -272.7 | Positive |
| TT02 | TX | 29.3627 | -95.3047 | 145 | Video + GPS time inserter | 06:41:54.21 | 06:41:58.20 | 0.02 | 196.6 | -361.3 | 263.9 | -341.4 | Positive |
| TT03 | OK | 36.4262 | -95.1288 | 108 | CMOS, laptop clock (NTP sync at set-up, 23:10 CST) | 06:41:31.64 | 06:41:37.58 | 0.02 | -141.5 | 216.8 | -41.6 | 246.4 | Positive |
| TT04 | TX | 30.659 | -94.6724 | 198 | CMOS, GPS-disciplined shutter log |   |   |   | 194.8 | -251.3 |   |   | Negative, good data |
| TT05 | TX | 29.9001 | -94.212 | 241 | CMOS, GPS-disciplined shutter log | 06:41:46.71 | 06:41:52.01 | 0.05 | 177.3 | -345 | 266.7 | -318.6 | Positive |
| TT06 | AR | 36.096 | -93.9172 | 191 | CMOS, GPS-disciplined shutter log | 06:41:26.11 | 06:41:30.45 | 0.06 | -126.8 | 157.6 | -53.8 | 179.2 | Positive |
| TT07 | MO | 37.1188 | -93.574 | 284 | CMOS, GPS-disciplined shutter log, light cloud | 06:41:21.91 | 06:41:26.72 | 0.1 | -164.3 | 233.1 | -83.5 | 257.1 | Positive |
| TT08 | LA | 30.8153 | -93.5129 | 115 | CMOS, GPS-disciplined shutter log, light cloud | 06:41:41.77 | 06:41:45.29 | 0.08 | 163.2 | -278.4 | 222.5 | -260.8 | Positive |
| TT09 | LA | 29.7967 | -92.7978 | 233 | CMOS, GPS-disciplined shutter log |   |   |   | 232.8 | -379.7 |   |   | Negative, good data |
| TT10 | MO | 36.8749 | -92.6652 | 316 | CMOS, GPS-disciplined shutter log | 06:41:17.55 | 06:41:23.59 | 0.04 | -157.3 | 188.3 | -55.7 | 218.4 | Positive |
| TT11 | AR | 36.3574 | -92.3386 | 311 | Video + GPS time inserter | 06:41:19.41 | 06:41:21.07 | 0.03 | -97.3 | 148.7 | -69.4 | 157 | Positive |
| TT12 | LA | 30.7318 | -92.2665 | 55 | Video + GPS time inserter | 06:41:34.76 | 06:41:40.34 | 0.02 | 164.3 | -321.9 | 258.3 | -294 | Positive |
| TT13 | MO | 36.9151 | -91.5777 | 58 | Video + GPS time inserter | 06:41:12.79 | 06:41:18.04 | 0.02 | -140.4 | 168.1 | -52 | 194.3 | Positive |
| TT14 | MO | 38.1309 | -90.8179 | 321 | Video + GPS time inserter | 06:41:07.67 | 06:41:10.81 | 0.03 | -160 | 256.3 | -107.2 | 272 | Positive |

## TT-2\_relative\_astrometry.csv

[Open the file](inputs/TT-2_relative_astrometry.csv) · CSV table, 2 KB

| # TT-2 resolved imaging | relative astrometry of the two components |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # Compiled 2021-07-19 | C. Bryant; Keck rows added from q3 night log |   |   |   |   |   |   |   |
| # mid\_utc  mid-exposure UTC from the image header (observer's clock) |   |   |   |   |   |   |   |   |
| # sep\_mas | pa\_deg  position of component 2 relative to component 1; PA east of north | J2000 equator |   |   |   |   |   |   |
| # component 1 = the brighter of the two in that frame; dmag = mag2 - mag1 in the filter used |   |   |   |   |   |   |   |   |
| # errors 1-sigma | per axis for separation; pa\_err is the same error at that separation |   |   |   |   |   |   |   |
| # HST: PSF-pair fit | geometric distortion solution applied | plate scale 39.62 mas/px |   |   |   |   |   |   |
| # Keck: NIRC2 narrow camera 9.971 mas/px | natural seeing 0.9-1.3 arcsec | Strehl 0.11-0.19 |   |   |   |   |   |   |
| visit | mid\_utc | instrument | sep\_mas | sep\_err\_mas | pa\_deg | pa\_err\_deg | dmag | dmag\_err |
| o101 | 2014-12-27T05:10:00 | HST WFC3/UVIS F606W | 62.4 | 4.0 | 9.30 | 3.67 | 0.17 | 0.03 |
| o102 | 2014-12-28T06:36:24 | HST WFC3/UVIS F606W | 217.8 | 4.0 | 312.37 | 1.05 | 0.21 | 0.03 |
| o103 | 2014-12-29T08:17:12 | HST WFC3/UVIS F606W | 70.8 | 4.0 | 191.41 | 3.24 | 0.16 | 0.03 |
| o104 | 2014-12-30T11:24:24 | HST WFC3/UVIS F606W | 209.6 | 4.0 | 134.07 | 1.09 | 0.18 | 0.03 |
| o105 | 2014-12-31T14:46:00 | HST WFC3/UVIS F606W | 101.3 | 4.0 | 343.55 | 2.26 | 0.20 | 0.03 |
| p201 | 2018-03-25T21:00:00 | HST WFC3/UVIS F606W | 217.2 | 4.0 | 350.59 | 1.06 | 0.16 | 0.03 |
| p202 | 2018-03-26T19:19:12 | HST WFC3/UVIS F606W | 246.6 | 4.0 | 73.21 | 0.93 | 0.20 | 0.03 |
| p203 | 2018-03-27T20:45:36 | HST WFC3/UVIS F606W | 223.5 | 4.0 | 157.50 | 1.03 | 0.18 | 0.03 |
| p204 | 2018-03-28T22:12:00 | HST WFC3/UVIS F606W | 239.8 | 4.0 | 253.48 | 0.96 | 0.19 | 0.03 |
| p205 | 2018-03-30T01:19:12 | HST WFC3/UVIS F606W | 220.5 | 4.0 | 347.05 | 1.04 | 0.16 | 0.03 |
| q301 | 2021-06-20T11:00:00 | Keck II NIRC2 Kp AO | 161.5 | 7.0 | 13.13 | 2.48 | 0.04 | 0.12 |
| q302 | 2021-06-21T11:28:48 | Keck II NIRC2 Kp AO | 159.1 | 7.0 | 57.75 | 2.52 | 0.21 | 0.12 |
| q303 | 2021-06-22T10:16:48 | Keck II NIRC2 Kp AO | 195.5 | 7.0 | 202.05 | 2.05 | 0.07 | 0.12 |
| q304 | 2021-06-23T11:00:00 | Keck II NIRC2 Kp AO | 133.2 | 7.0 | 246.23 | 3.01 | 0.16 | 0.12 |

## TT-2\_survey\_photometry\_V.csv

[Open the file](inputs/TT-2_survey_photometry_V.csv) · CSV table, 6 KB

| # TT-2 serendipitous survey photometry 2014-2026 | single exposures | unresolved pair |   |
|---|---|---|---|
| # Transformed to Johnson V with the pair's measured colours. Apparent magnitudes as observed |   |   |   |
| # src: A | B | C = survey (see TDM-PHOT-03); err 1-sigma per exposure |   |
| jd\_utc | src | vmag | err |
| 2456971.4930 | C | 15.32 | 0.06 |
| 2456975.7227 | A | 15.25 | 0.03 |
| 2456980.5122 | C | 15.32 | 0.06 |
| 2456980.7263 | C | 15.38 | 0.06 |
| 2456986.4377 | A | 15.23 | 0.03 |
| 2456987.8953 | B | 15.08 | 0.04 |
| 2456997.7740 | C | 15.20 | 0.06 |
| 2457010.4296 | C | 15.21 | 0.06 |
| 2457017.5506 | B | 15.01 | 0.04 |
| 2457023.8436 | A | 15.16 | 0.03 |
| 2457026.4989 | B | 15.23 | 0.04 |
| 2457040.7689 | A | 15.37 | 0.03 |
| 2457059.6024 | C | 15.43 | 0.06 |
| 2457066.2922 | B | 15.66 | 0.04 |
| 2457066.5050 | A | 15.70 | 0.03 |
| 2457079.4877 | B | 15.98 | 0.04 |
| 2457082.6532 | B | 15.76 | 0.04 |
| 2457097.2703 | B | 15.89 | 0.04 |
| 2457099.3769 | C | 15.81 | 0.06 |
| 2457300.8722 | B | 16.04 | 0.04 |
| 2457304.8279 | B | 15.98 | 0.04 |
| 2457309.7140 | A | 15.85 | 0.03 |
| 2457321.4287 | C | 15.64 | 0.06 |
| 2457353.7264 | A | 15.39 | 0.03 |
| 2457355.2120 | A | 15.45 | 0.03 |
| 2457358.7352 | C | 15.20 | 0.06 |
| 2457362.3086 | A | 15.28 | 0.03 |
| 2457373.4237 | A | 15.05 | 0.03 |
| 2457375.5351 | B | 14.99 | 0.04 |
| 2457381.7169 | B | 14.85 | 0.04 |
| 2457386.5551 | C | 14.91 | 0.06 |
| 2457394.6471 | B | 14.69 | 0.04 |
| 2457401.2420 | B | 14.67 | 0.04 |
| 2457402.6753 | B | 14.69 | 0.04 |
| 2457404.9594 | C | 14.56 | 0.06 |
| 2457409.0994 | A | 14.68 | 0.03 |
| 2457422.8432 | B | 15.11 | 0.04 |
| 2457431.0938 | C | 15.31 | 0.06 |
| 2457445.0271 | A | 15.16 | 0.03 |
| 2457446.8672 | A | 15.25 | 0.03 |
| 2457470.2576 | B | 15.50 | 0.04 |
| 2457486.8495 | B | 15.60 | 0.04 |
| 2457487.1135 | B | 15.54 | 0.04 |
| 2457492.9651 | C | 15.78 | 0.06 |
| 2457502.0481 | A | 15.70 | 0.03 |
| 2457701.6271 | A | 15.53 | 0.03 |
| 2457709.3753 | B | 15.64 | 0.04 |
| 2457718.8287 | A | 15.48 | 0.03 |
| 2457744.0709 | C | 15.39 | 0.06 |
| 2457745.8837 | A | 15.22 | 0.03 |
| 2457746.1199 | C | 14.98 | 0.06 |
| 2457759.6997 | C | 15.13 | 0.06 |
| 2457771.0559 | A | 14.90 | 0.03 |
| 2457775.5059 | A | 14.76 | 0.03 |
| 2457792.5310 | A | 14.54 | 0.03 |
| 2457793.8447 | A | 14.49 | 0.03 |

… (174 more rows in the original file)
