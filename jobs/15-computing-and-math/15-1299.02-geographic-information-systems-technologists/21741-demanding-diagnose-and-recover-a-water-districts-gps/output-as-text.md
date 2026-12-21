# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HCRWD\_GPS\_report.docx

[Open the file](output/HCRWD_GPS_report.docx) · Word document, 150 KB

For Jennifer Hudson, Horsepen Creek Rural Water District  
From Red Fork Instrument & Positioning, Tulsa. May 21, 2026

#### The short answer

Most of the winter's work can be saved. Most of the crews' shots were good. The settings behind them were not, and nearly all of those errors can be measured and taken back out.

You have 710 assets. **622 meet your requirements and can be loaded now.** Another 28 should join them after one check. Eight have a good location but still need an elevation. The other 52 have to be shot again, because the receiver never had a good enough position to correct.

Homer's 40 shots cover all 22 model nodes that still need an elevation and all 16 large valves that still need a location. They also include the check that clears the 28.

Please don't shoot anything more until the tablets are set to the new truck card and have passed a check on one of Linh Choi's caps. Three of the four tablets were still set wrong in the May 8 settings file.

#### What went wrong

There were six separate problems. Several overlapped, which is why the error depended on who shot the point and when. "True" here means Linh's 2019 control points.

| **Problem**                                                                                                                     | **Who and when**                                                                                               | **Effect on stored points**                                                          | **Can it be fixed?**                            |
|---------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------|
| **1. The wrong foot.** The projects were set to international feet. Your map and control use U.S. survey feet.                  | Sergio and Pedro, every day                                                                                    | 5.2 ft too far east, 1.0 ft too far north                                            | Yes, exactly                                    |
| **2. The wrong datum.** The correction stream uses a newer reference frame (ITRF2020). The tablets did not convert it to NAD83. | Danielle from her first day, Jan 21. Sergio from Mar 10 and Pedro from Mar 6, after PlainsNet switched streams | 3.4 ft too far west, 2.0 ft too far north, 3.7 ft too low                            | Yes, with the published conversion              |
| **3. Match to map.** This moved new points to agree with one hydrant on the old map.                                            | Sergio from Mar 24. Pedro from Apr 2 at the latest                                                             | Hid problems 1 and 2 near the office. Still 1.3 ft east, 0.9 ft north and 3.7 ft low | Yes, we took it back off                        |
| **4. A base that guessed its own position.** In HERE mode the base averages for 60 seconds and treats the answer as exact.      | Homer, Feb 11, Mar 18 and Apr 22                                                                               | Off by 5.2, 5.8 and 7.1 ft. Elevations 4.8 ft high, 7.6 ft low and 2.9 ft high       | Yes for two days. April 22 needs a check        |
| **5. Pole height taken off twice.** The Apr 2 update made receiver R-422 subtract the 2 m pole. The app was already doing it.   | Danielle from Apr 3. Homer on Apr 14 and 15, when he borrowed R-422                                            | 6.6 ft too low. Location not affected                                                | Yes, exactly                                    |
| **6. Weak positions were accepted.** The tablets let crews store a point without a full fix.                                    | All four crews, 145 of 789 asset shots                                                                         | Uncertain by 2 to 15 ft                                                              | No. Good enough for most meters, not for valves |

**Whose doing was it?** Some of each. Problem 2 on Danielle's tablet is ours: it left our bench set to the wrong datum, and we are sorry. PlainsNet changed the stream for Sergio and Pedro and gave notice on February 16, but nobody changed the tablets to match. Problems 1, 3 and 4 were set at the district. Problem 5 came in with the maker's update. Danielle's control shots showed the error from January. A rule to stop when a control shot misses would have caught nearly all of this.

**The old map has its own errors.** The 2012 survey points were loaded as ground distances, not map grid coordinates. They are right near cap HC-1 and drift to 4.0 ft off in the east, which is what Homer saw. The co-op's tracing from 2006 photos is typically 10 ft off, and the billing addresses about 27 ft.

#### How we know

The crews shot Linh's caps 27 times. The colored marks show where those shots were stored. They fall in tight groups, and each group matches one combination of the problems above. The black dots are the same shots after correction.

(picture)

*Figure 1. Control shots as stored and as corrected. Green is the 1.0 ft requirement.*

Three checks agree that the corrections are right:

- **Linh's caps.** After correction, the worst of the 27 shots is 0.08 ft off in location and 0.13 ft in elevation. Two of them were used to correct February 11. The rest are independent.

- **The 2012 survey.** Once scaled to grid, 158 of its points could be compared with good GPS shots. All agree within 0.2 ft. Five valves do not, and the crews had noted all five as moved for the road widening.

- **Repeat shots.** 64 assets were shot more than once with a full fix, most by different crews. They agree within 0.14 ft in location and 0.21 ft in elevation.

Pedro's old tablet keeps no satellite data, so we worked out the dates his settings changed from these same checks. Every one of his days has at least one.

#### The theories, checked

- **Homer** was right about the old map, and his network days are the best data you have. His three base days and the two days with R-422 are the exceptions.

- **Sergio** saw his points land on the map because he matched them to it. That works only near the office hydrant, where he did it. It does not make the points true, so please don't copy it.

- **Danielle** had good evidence and read it the other way round. Linh's caps are right. The tablet was wrong.

- **Pedro's** tablet picked up Sergio's shift between March 25 and April 2. It also uses an older geoid model, which costs only 0.08 ft.

- **Olivia** is right. Of the 80 node elevations that are ready now, 46 were exported more than a foot off.

#### What you can keep

|                                  | **Load now** | **After the April 22 check** | **Location only, needs elevation** | **Shoot again** | **Total** |
|----------------------------------|--------------|------------------------------|------------------------------------|-----------------|-----------|
| Model nodes                      | 80           | 6                            | 8                                  | 14              | 108       |
| Valves 6 in. and larger          | 102          | 6                            | 0                                  | 16              | 124       |
| Other valves, hydrants, blowoffs | 97           | 5                            | 0                                  | 12              | 114       |
| Meters                           | 343          | 11                           | 0                                  | 10              | 364       |
| **All assets**                   | **622**      | **28**                       | **8**                              | **52**          | **710**   |

**April 22.** Homer set up that day over the same nail he used on March 18. Five of the March 18 assets were also shot by other crews, so we know where the nail is. The 28 points from April 22 depend on that nail alone, with no cap shot and no repeat. The old map agrees only to within about 5 ft, which is too loose to prove it. Two things can settle it:

- R-401 kept its raw data. The March 18 and April 22 files can go through OPUS, the free National Geodetic Survey service, with no field work.

- No. 19 on Homer's list is hydrant H-102, one of the 28, next door to a stop he needs anyway. If it repeats within half a foot, all 28 can be loaded.

**Elevations for Olivia.** She can use the 80 marked Ready on the Model nodes sheet, and should throw out the first batch. Elevations are at the pole tip. Please ask the crews whether they set it on the ground or on top of the hydrant.

**Meters and 2012 locations.** 69 meters have weaker positions that still meet your 5 ft limit once corrected. Thirteen valves keep their 2012 survey location, because their own GPS shot was too weak. Eight assets were shot but are not on your map at all. They are listed on the Start here sheet.

#### Benjamin's four questions

##### 1. Can we work out one shift for each tablet and move the points onto the map?

No. Each tablet's error changed during the spring, so no single shift fits it. We tried the best one for each: 170 of 195 test shots were still more than a foot from the map. The map is not the right target either. Its 2012 points need to be scaled to grid, and its other points are only tracings or addresses. A map shift also does nothing for elevations. To scale a 2012 point, take its distance east and north of CP-1, divide by 1.00007969, and add CP-1 back. The workbook has already done this where we kept one.

##### 2. The U.S. survey foot was retired. Should T1, T3 and the GIS move to the international foot?

No. Please change T2 and T4 to U.S. survey feet instead. The survey foot is retired for new systems, but your map, your requirements and Linh's control are all in the older State Plane system in survey feet. The two feet differ by only 2 parts per million. Your eastings are about 2.6 million feet, so that becomes 5.2 ft.

##### 3. Should we go straight to the new national datum?

Not yet. PlainsNet says it will publish its plans after the National Geodetic Survey finishes the release. Changing now would move new points several feet away from your map, your control and Olivia's model, much like problem 2. Stay on NAD83(2011) and convert everything at once when the new control, streams and software are all ready. The workbook keeps latitude and longitude for every asset to make that easier.

##### 4. If the receiver says 2 centimeters, can we load the point without checking?

No. That number says how well the receiver fits its corrections. It cannot tell whether the base, datum, foot or pole height is right. Every full-fix shot here claimed 2 cm or better, and many were 4 ft off in location and 10 ft off in elevation. Load a point when it has FIX 4 **and** that tablet passed a check on one of Linh's caps the same day.

#### What we assumed

Homer used the same nail on both north days, as he told you. The two antenna heights in the base log are right. Accuracy at 95 percent is taken as twice the receiver's own error estimate, plus an allowance for each correction. T4's dates are worked out from the checks, not from a log.

#### What happens next

| **Who**  | **What**                                                                                                                                                                                                                                                                       | **When**                 |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Benjamin | Set all four tablets to the truck card and lock them with a PIN. Update T4 to app version 5.2, or retire it. Then check all four on cap HC-3 on the same morning.                                                                                                              | Before any more shooting |
| Homer    | Send us R401077A.TRX and R401112A.TRX from the R-401 card for OPUS. We will compare the answer with the nail position on the Batches sheet.                                                                                                                                    | This week, if he can     |
| Benjamin | Load the Yes and Location only rows from the Assets sheet. Mark Provisional rows as approximate.                                                                                                                                                                               | Any time                 |
| Homer    | Shoot the 40 on his list, in order. Cap checks are extra.                                                                                                                                                                                                                      | By June 5                |
| Jennifer | Send Olivia the rest of the node elevations.                                                                                                                                                                                                                                   | By June 12               |
| Any crew | Shoot the 21 on the standby list: 11 small valves and hydrants, 10 meters.                                                                                                                                                                                                     | After June 5             |
| Benjamin | Change the correction stream. OKNE_OOLO_83, the one on the card, ends December 31, 2026. Its replacement, OKNE_OOLO_20, needs source datum ITRF2020 with epoch 2020.00 typed in. Left blank, points land about 0.3 ft off. Recheck every tablet on a cap and reissue the card. | Early December           |

## HCRWD\_GPS\_setup\_card.pdf

[Open the file](output/HCRWD_GPS_setup_card.pdf) · PDF, 5 KB

```
GPS setup card: T1, T2, T3, T4
Horsepen Creek RWD.  May 2026.  Good until December 31, 2026, when the correction stream ends.
1. Settings. The office sets these and locks them. All four tablets match.
Setting
Set it to
Not this
Linear unit
ftUS (U.S. survey foot)
ft
Project datum and zone
NAD83(2011), Oklahoma North 3501
Source datum
NAD83(2011), no transformation
WGS84 (generic)
Correction stream
PlainsNet OKNE_OOLO_83 (REF_ID shows 2071)
Any OKNE_VRS stream, or
a name ending in _20
Geoid
GEOID18
GEOID12B
Local shift
Off, with dE, dN and dZ all 0
Match to map, ever
Pole height in the app
2.000 m
Pole height in the receiver
0 (GR-2 Utility, Receiver, Antenna). Firmware 3.2 only;
R-422 has it now
2.000 m
Accept rules
Minimum fix RTK fixed. Max HRMS 0.03 m, VRMS
0.05 m, correction age 10 s
Any fix
Control check
Choi caps loaded. Tolerance 0.2 ft H, 0.3 ft V
Receiver pairs
T1 R-417, T2 R-405, T3 R-422, T4 R-409
Swapping
App, export, profile
Version 5.2, standard export, profile lock PIN on
Version 4, short export
2. Every morning, before the first asset
1.  Check the screen: ftUS, shift off, pole 2.000 m,
REF_ID 2071.
2.  Shoot the nearest Choi cap with the Control check.
Note: CHK HC-3 (use the cap's name).
3.  Pass: go to work. Fail: shoot it once more. Still fails?
Stop and call the office. Don't shift it to fit.
4.  Shoot a cap again at the end of the day, and after any
receiver swap, update or setting change.
3. Every shot
1.  Wait for FIX 4. If it won't come in about two minutes,
don't store it. Write the asset down for another day.
2.  Level the pole and hold it still. Pole tip on the lid for
valves and meters, on the ground against the barrel
for hydrants.
3.  Pick the right asset ID. If it has moved or isn't on the
map, say so in the note.
4.  Receivers stay with their own tablet. Tap No to
receiver updates until the office says yes.
4. No cell signal? Using R-401 as a base
Use KNOWN. Never HERE. Set the base over a Choi cap and enter the latitude, longitude and ellipsoid height
below. Measure from the mark straight up to the antenna reference point and enter that as the antenna height. On
the tablet choose LOCAL; REF_ID shows 0001. Then check the rover on a different cap or on an asset that has
already passed. If it fails, stop.
5. Linh Choi's caps
Cap
Northing (ftUS)
Easting (ftUS)
Elev. (ft)
Latitude N
Longitude W
Ellip. ht (m)
HC-1
493,041.383
2,589,856.538
707.89
36 20 09.19737
95 53 24.84533
187.362
HC-2
497,617.978
2,618,978.896
668.53
36 20 48.03933
95 47 27.71553
175.386
HC-3
508,855.729
2,604,173.646
694.90
36 22 42.43449
95 50 25.59803
183.391
HC-4
510,817.658
2,634,490.029
661.34
36 22 55.00371
95 44 14.39534
173.195
HC-5
522,626.081
2,596,350.864
640.26
36 25 00.28497
95 51 57.53985
166.712
Office phone: ____________________     Tablet: ______     Receiver: ________     Set by: ______________     Date: __________
```

## HCRWD\_GPS\_workbook.xlsx

[Open the file](output/HCRWD_GPS_workbook.xlsx) · Excel workbook, 509 KB

**Sheet: Start here**

| Horsepen Creek RWD: corrected asset locations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Goes with the GPS report of May 21, 2026 |   |   |   |   |   |   |
| Where each asset stands |   |   |   |   |   |   |
| Load now? | 1 Model nodes | 2 Valves 6 in. + | 3 Other | 4 Meters | Total | What to do |
| Yes | 80 | 102 | 97 | 343 | 622 | Load |
| Hold | 6 | 6 | 5 | 11 | 28 | Wait for April 22 check |
| Location only | 8 | 0 | 0 | 0 | 8 | Load location, shoot elevation |
| Provisional only | 14 | 16 | 12 | 10 | 52 | Shoot again |
| Total | 108 | 124 | 114 | 364 | 710 |   |
| The sheets |   |   |   |   |   |   |
| Assets | One line for each of the 710 assets. This is the one to load. |   |   |   |   |   |
| Homer 40 shots | What to shoot again before June 5, in order. |   |   |   |   |   |
| Standby list | The next 21, if there is time. |   |   |   |   |   |
| Map | Where the 40 shots are. |   |   |   |   |   |
| Model nodes | Elevations for Olivia, with what can be trusted. |   |   |   |   |   |
| Batches | The 13 batches: what was wrong, what was added, how it was checked. |   |   |   |   |   |
| Days | The same evidence for every tablet and day. |   |   |   |   |   |
| Checks | Every control shot before and after, the March 18 match, and all repeats. |   |   |   |   |   |
| Shots | All 816 shots with each correction as a live formula. |   |   |   |   |   |
| How to read it |   |   |   |   |   |   |
| Load now? = Yes | Meets the October 2025 requirements. Load it as final. |   |   |   |   |   |
| Hold | From Homer's April 22 base day. The numbers are worked out but rest on one nail. Wait for OPUS or the check at H-102. |   |   |   |   |   |
| Location only | Location is final. This model node still has no usable elevation, so that cell is blank. |   |   |   |   |   |
| Provisional only | Does not meet. The location shown is the best there is, for finding the asset. Mark it approximate. |   |   |   |   |   |
| Location accuracy, 95% | Twice the receiver's own error estimate, combined with the control and correction uncertainty. The 2012 survey and old map figures come from comparing them with good GPS shots. |   |   |   |   |   |
| Which shot was used | An RTK fixed shot if there is one, from the batch that needed the least correcting. Other fixed shots are used only as a check. |   |   |   |   |   |
| 2012 survey points | Stored in the GIS as surface distances. Scaled here to grid from CP-1 by dividing by 1.00007969. Kept where no fixed shot exists and the asset has not moved. |   |   |   |   |   |
| Elevations | At the pole tip. The exports do not say whether that was the ground, a lid or a hydrant nut. On average they are 0.4 ft above the 10 m DEM, which points to the ground. Given wherever there is a fixed shot; required only for model nodes. |   |   |   |   |   |
| Assets not on the GIS map | V-015, V-018, V-150, M-0012, M-0065, M-0115, M-0124 and M-0230 were shot but are missing from the GIS export. |   |   |   |   |   |

**Sheet: Assets**

| What to load: one line for every asset |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Oklahoma State Plane North, NAD83(2011), U.S. survey feet, grid. Elevation NAVD88 (GEOID18). Filter on "Load now?". Column meanings are on the Start here sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset ID | Type | Size (in.) | Priority group | Model node | Load easting (ftUS) | Load northing (ftUS) | Load elevation NAVD88 (ftUS) | Status | Load now? | Location from | Elevation from | Source point | Batch | Date | Location accuracy, 95% (ft) |
| AR-01 | Air release |   | 1 Model node | J-0515 | 2,609,046.52 | 524828 | 669.81 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1207 | T1-A | 2026-05-05 | 0.09 |
| AR-02 | Air release |   | 1 Model node | J-0360 | 2,619,553.24 | 510372 | 714.71 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2110 | T2-B | 2026-03-10 | 0.13 |
| AR-03 | Air release |   | 1 Model node | J-0130 | 2,614,268.48 | 502608 | 692.22 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1159 | T1-E | 2026-04-14 | 0.1 |
| BO-01 | Blowoff |   | 1 Model node | J-0475 | 2,630,106.56 | 520676 | 707.65 | Meets if the April 22 check passes | Hold | GPS, RTK fixed | GPS, RTK fixed | T1-1191 | T1-D | 2026-04-22 | 0.19 |
| BO-02 | Blowoff |   | 1 Model node | J-0495 | 2,593,214.25 | 525766 | 652.28 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1146 | T1-A | 2026-03-27 | 0.13 |
| BO-03 | Blowoff |   | 3 Other valve, hydrant, blowoff, air release |   | 2,599,920.98 | 499228 | 674.21 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3105 | T3-A | 2026-03-26 | 0.1 |
| BO-04 | Blowoff |   | 3 Other valve, hydrant, blowoff, air release |   | 2,632,758.52 | 498561 | 737.36 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1116 | T1-A | 2026-03-04 | 0.13 |
| BO-05 | Blowoff |   | 1 Model node | J-0370 | 2,622,191.42 | 513280 | 677.6 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3156 | T3-B | 2026-04-17 | 0.11 |
| BO-06 | Blowoff |   | 1 Model node | J-0455 | 2,625,615.19 | 517770 |   | Does not meet | Provisional only | GPS, Satellite (SBAS) | None yet | T2-2216 | T2-C | 2026-05-06 | 3.17 |
| BO-07 | Blowoff |   | 1 Model node | J-0375 | 2,622,913.08 | 512484 | 678.91 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3154 | T3-B | 2026-04-17 | 0.09 |
| BO-08 | Blowoff |   | 1 Model node | J-0160 | 2,625,077.28 | 499237 | 705.73 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3177 | T3-B | 2026-04-30 | 0.1 |
| BO-09 | Blowoff |   | 3 Other valve, hydrant, blowoff, air release |   | 2,635,498.18 | 494014 | 728.4 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1114 | T1-A | 2026-03-04 | 0.1 |
| BO-10 | Blowoff |   | 3 Other valve, hydrant, blowoff, air release |   | 2,622,184.97 | 522990 | 706.97 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2203 | T2-C | 2026-05-06 | 0.1 |
| BO-11 | Blowoff |   | 3 Other valve, hydrant, blowoff, air release |   | 2,616,904.78 | 501008 | 682.66 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1155 | T1-E | 2026-04-14 | 0.1 |
| BO-12 | Blowoff |   | 1 Model node | J-0330 | 2,611,695.92 | 515652 | 694.84 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4157 | T4-C | 2026-04-24 | 0.12 |
| H-001 | Hydrant | 6 | 1 Model node | J-0115 | 2,609,039.79 | 498224 | 655.73 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4036 | T4-A | 2026-02-26 | 0.13 |
| H-002 | Hydrant | 6 | 1 Model node | J-0300 | 2,597,223.92 | 512487 | 658.01 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3083 | T3-A | 2026-03-12 | 0.1 |
| H-003 | Hydrant | 6 | 1 Model node | J-0035 | 2,604,778.58 | 496600 | 678.3 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4039 | T4-A | 2026-02-26 | 0.13 |
| H-004 | Hydrant | 6 | 1 Model node | J-0500 | 2,595,535.18 | 525641 |   | Does not meet | Provisional only | GPS, Satellite (SBAS) | None yet | T3-3162 | T3-B | 2026-04-23 | 2.96 |
| H-005 | Hydrant | 6 | 1 Model node | J-0305 | 2,598,427.18 | 513254 | 662.41 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3086 | T3-A | 2026-03-12 | 0.11 |
| H-006 | Hydrant | 6 | 1 Model node | J-0420 | 2,603,949.23 | 520355 | 647.97 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3052 | T3-A | 2026-02-24 | 0.1 |
| H-007 | Hydrant | 6 | 1 Model node | J-0400 | 2,590,503.51 | 520158 |   | Does not meet | Provisional only | GPS, Satellite (SBAS) | None yet | T1-1093 | T1-A | 2026-02-19 | 2.67 |
| H-008 | Hydrant | 6 | 1 Model node | J-0280 | 2,626,029.70 | 507159 | 701.59 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1074 | T1-B | 2026-02-11 | 0.13 |
| H-009 | Hydrant | 6 | 1 Model node | J-0185 | 2,589,786.79 | 507149 | 625.07 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1040 | T1-A | 2026-01-28 | 0.11 |
| H-010 | Hydrant | 6 | 1 Model node | J-0240 | 2,607,503.82 | 509790 | 718.72 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4080 | T4-B | 2026-03-06 | 0.1 |
| H-011 | Hydrant | 6 | 3 Other valve, hydrant, blowoff, air release |   | 2,592,781.05 | 525626 |   | Does not meet | Provisional only | GPS, Satellite (SBAS) |   | T4-4142 | T4-C | 2026-04-10 | 3.25 |
| H-012 | Hydrant | 6 | 1 Model node | J-0205 | 2,597,700.45 | 504575 | 639.29 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4065 | T4-A | 2026-03-03 | 0.13 |
| H-013 | Hydrant | 6 | 1 Model node | J-0085 | 2,593,308.12 | 499229 | 683.95 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4031 | T4-A | 2026-02-18 | 0.13 |
| H-014 | Hydrant | 6 | 1 Model node | J-0275 | 2,625,408.97 | 507206 | 704.74 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4136 | T4-C | 2026-04-02 | 0.11 |
| H-015 | Hydrant | 6 | 1 Model node | J-0095 | 2,606,409.81 | 500166 | 658.83 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3113 | T3-B | 2026-04-03 | 0.1 |
| H-016 | Hydrant | 6 | 1 Model node | J-0295 | 2593208 | 515830 |   | Does not meet | Provisional only | GPS, Satellite (SBAS) | None yet | T3-3038 | T3-A | 2026-02-10 | 3.11 |
| H-017 | Hydrant | 6 | 3 Other valve, hydrant, blowoff, air release |   | 2,599,083.07 | 520359 | 637.86 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3172 | T3-B | 2026-04-23 | 0.1 |
| H-018 | Hydrant | 6 | 1 Model node | J-0395 | 2,635,446.11 | 514024 | 668.58 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2197 | T2-C | 2026-04-21 | 0.12 |
| H-019 | Hydrant | 6 | 1 Model node | J-0230 | 2,603,764.93 | 509921 | 694.85 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4092 | T4-B | 2026-03-06 | 0.14 |
| H-020 | Hydrant | 6 | 1 Model node | J-0050 | 2,628,619.23 | 494013 | 718.11 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3020 | T3-A | 2026-01-29 | 0.12 |
| H-021 | Hydrant | 6 | 1 Model node | J-0505 | 2,595,788.76 | 525928 | 659.49 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3168 | T3-B | 2026-04-23 | 0.13 |
| H-022 | Hydrant | 6 | 1 Model node | J-0320 | 2,603,490.57 | 515123 | 676.56 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2130 | T2-B | 2026-03-17 | 0.14 |
| H-023 | Hydrant | 6 | 1 Model node | J-0195 | 2,591,764.52 | 507204 | 624.07 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1054 | T1-A | 2026-02-04 | 0.08 |
| H-024 | Hydrant | 6 | 3 Other valve, hydrant, blowoff, air release |   | 2,630,119.42 | 496227 | 722.59 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1108 | T1-A | 2026-03-04 | 0.09 |
| H-025 | Hydrant | 6 | 1 Model node | J-0125 | 2,612,371.71 | 499227 | 657.52 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3125 | T3-B | 2026-04-03 | 0.12 |
| H-026 | Hydrant | 6 | 1 Model node | J-0040 | 2,611,693.50 | 492219 | 674.3 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2029 | T2-A | 2026-01-22 | 0.09 |
| H-027 | Hydrant | 6 | 3 Other valve, hydrant, blowoff, air release |   | 2,635,452.29 | 509156 | 671.17 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2199 | T2-C | 2026-04-21 | 0.12 |
| H-028 | Hydrant | 6 | 1 Model node | J-0285 | 2,638,032.24 | 505270 | 714.53 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2181 | T2-C | 2026-04-09 | 0.12 |
| H-029 | Hydrant | 6 | 1 Model node | J-0175 | 2,638,087.68 | 501677 |   | Location meets, elevation missing | Location only | 2012 record drawing, scaled to grid | None yet | 12-061 |   | 2012 | 0.15 |
| H-030 | Hydrant | 6 | 1 Model node | J-0060 | 2,587,931.92 | 499795 | 673.83 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1023 | T1-A | 2026-01-20 | 0.1 |
| H-031 | Hydrant | 6 | 1 Model node | J-0120 | 2,609,044.89 | 501024 | 662.41 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3111 | T3-B | 2026-04-03 | 0.12 |
| H-032 | Hydrant | 6 | 1 Model node | J-0540 | 2,630,110.96 | 524705 | 725.87 | Meets if the April 22 check passes | Hold | GPS, RTK fixed | GPS, RTK fixed | T1-1196 | T1-D | 2026-04-22 | 0.17 |
| H-033 | Hydrant | 6 | 1 Model node | J-0190 | 2,590,834.79 | 504521 | 631.83 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1045 | T1-A | 2026-01-28 | 0.12 |
| H-034 | Hydrant | 6 | 1 Model node | J-0265 | 2,619,611.01 | 505415 | 725.52 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4007 | T4-A | 2026-02-05 | 0.13 |
| H-035 | Hydrant | 6 | 1 Model node | J-0055 | 2635146 | 496595 | 735.4 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1102 | T1-A | 2026-03-04 | 0.11 |
| H-036 | Hydrant | 6 | 1 Model node | J-0145 | 2,621,219.13 | 501933 | 704.96 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T3-3179 | T3-B | 2026-04-30 | 0.12 |
| H-037 | Hydrant | 6 | 1 Model node | J-0325 | 2,603,706.94 | 514298 | 681.83 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2070 | T2-A | 2026-02-12 | 0.11 |
| H-038 | Hydrant | 6 | 1 Model node | J-0465 | 2,627,468.48 | 519288 | 689.48 | Meets if the April 22 check passes | Hold | GPS, RTK fixed | GPS, RTK fixed | T1-1186 | T1-D | 2026-04-22 | 0.19 |
| H-039 | Hydrant | 6 | 1 Model node | J-0200 | 2,595,848.96 | 508705 |   | Location meets, elevation missing | Location only | 2012 record drawing, scaled to grid | None yet | 12-061 |   | 2012 | 0.15 |
| H-040 | Hydrant | 6 | 1 Model node | J-0380 | 2,627,473.99 | 510880 | 662.3 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T1-1081 | T1-B | 2026-02-11 | 0.13 |
| H-041 | Hydrant | 6 | 1 Model node | J-0260 | 2,616,967.67 | 504150 | 717.29 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T4-4005 | T4-A | 2026-02-05 | 0.11 |
| H-042 | Hydrant | 6 | 1 Model node | J-0440 | 2,619,011.06 | 520413 | 686.38 | Meets | Yes | GPS, RTK fixed | GPS, RTK fixed | T2-2212 | T2-C | 2026-05-06 | 0.13 |

… (653 more rows and more columns in the original file)

**Sheet: Homer 40 shots**

| Homer: the 40 shots to do before June 5, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Use T1 with R-417, set to the truck card. Store only FIX 4. Start and end each day on the nearest Choi cap. Cap shots are extra, not part of the 40. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order: model nodes first, then valves 6 in. and larger, then one hydrant. Each group runs as a driving route from the office. "Also close by" shows stops from the other groups or the standby list, so one trip can cover both. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Asset ID | Type | Size (in.) | Why it is on the list | What we need | Go to easting | Go to northing | Latitude | Longitude | How close that is | Also close by (within half a mile) | Nearest Choi cap | Field note | Date shot | Point ID |
| 1 | H-077 | Hydrant | 6 | Model node J-0100 | Elevation | 2,607,207.80 | 499234 | 36.3518 | -95.8309 | within 1 ft |   | HC-3, 1.9 mi |   |   |   |
| 2 | H-074 | Hydrant | 6 | Model node J-0075 | Elevation | 2,590,614.50 | 499226 | 36.3528 | -95.8872 | within 1 ft |   | HC-1, 1.2 mi | N side of rd |   |   |
| 3 | H-039 | Hydrant | 6 | Model node J-0200 | Elevation | 2595849 | 508706 | 36.3785 | -95.8687 | within 1 ft |   | HC-3, 1.6 mi | tall grass |   |   |
| 4 | PS-01 | Pump station |   | Model node J-0290 | Elevation | 2591581 | 512427 | 36.389 | -95.8829 | within 1 ft |   | HC-5, 2.1 mi |   |   |   |
| 5 | H-016 | Hydrant | 6 | Model node J-0295 | Location and elevation | 2593208 | 515830 | 36.3983 | -95.8772 | +/- 3 ft | 36 V-180 (829 ft) | HC-5, 1.4 mi | N side of rd |   |   |
| 6 | H-007 | Hydrant | 6 | Model node J-0400 | Location and elevation | 2,590,503.50 | 520158 | 36.4103 | -95.886 | +/- 3 ft | 44 V-009 (745 ft) | HC-5, 1.2 mi | tall grass |   |   |
| 7 | H-068 | Hydrant | 6 | Model node J-0490 | Location and elevation | 2,590,046.20 | 522992 | 36.4181 | -95.8874 | +/- 15 ft | 45 V-209 (494 ft), 46 V-117 (1,290 ft), 47 V-070 (2,601 ft) | HC-5, 1.2 mi |   |   |   |
| 8 | H-004 | Hydrant | 6 | Model node J-0500 | Location and elevation | 2,595,535.20 | 525641 | 36.4251 | -95.8685 | +/- 3 ft |   | HC-5, 0.6 mi | tall grass |   |   |
| 9 | H-048 | Hydrant | 6 | Model node J-0405 | Location and elevation | 2,596,126.10 | 517707 | 36.4033 | -95.8671 | +/- 3 ft | 57 M-0057 (501 ft), 42 V-056 (593 ft), 56 M-0066 (2,097 ft) | HC-5, 0.9 mi |   |   |   |
| 10 | H-076 | Hydrant | 6 | Model node J-0410 | Location and elevation | 2,599,931.70 | 517709 | 36.403 | -95.8542 | +/- 3 ft | 41 V-021 (803 ft), 35 V-039 (1,619 ft), 11 H-078 (2,626 ft) | HC-5, 1.2 mi |   |   |   |
| 11 | H-078 | Hydrant | 6 | Model node J-0310 | Location and elevation | 2,600,429.50 | 515130 | 36.3959 | -95.8527 | +/- 21 ft | 10 H-076 (2,626 ft) | HC-3, 1.4 mi |   |   |   |
| 12 | PRV-03 | PRV |   | Model node J-0220 | Elevation | 2,600,979.40 | 509788 | 36.3812 | -95.8512 | within 1 ft |   | HC-3, 0.6 mi | fence corner |   |   |
| 13 | H-046 | Hydrant | 6 | Model node J-0425 | Location and elevation | 2607823 | 517760 | 36.4027 | -95.8274 | +/- 3 ft | 59 M-0357 (1,616 ft) | HC-3, 1.8 mi |   |   |   |
| 14 | H-047 | Hydrant | 6 | Model node J-0510 | Location and elevation | 2,608,987.30 | 524967 | 36.4224 | -95.8229 | +/- 13 ft | 30 V-008 (2,075 ft), 29 V-158 (2,344 ft) | HC-5, 2.4 mi |   |   |   |
| 15 | H-061 | Hydrant | 6 | Model node J-0520 | Location and elevation | 2,611,635.10 | 525431 | 36.4235 | -95.8138 | +/- 2 ft | 29 V-158 (487 ft), 16 H-089 (1,529 ft) | HC-5, 2.9 mi | box full of water |   |   |
| 16 | H-089 | Hydrant | 6 | Model node J-0525 | Location and elevation | 2,611,672.30 | 523903 | 36.4193 | -95.8138 | +/- 21 ft | 15 H-061 (1,529 ft), 29 V-158 (1,839 ft) | HC-5, 2.9 mi |   |   |   |
| 17 | H-083 | Hydrant | 6 | Model node J-0530 | Location and elevation | 2,617,878.10 | 523042 | 36.4166 | -95.7928 | +/- 2 ft | 28 V-061 (60 ft) | HC-3, 3.7 mi | lid paved over, probed |   |   |
| 18 | BO-06 | Blowoff |   | Model node J-0455 | Location and elevation | 2,625,615.20 | 517770 | 36.4016 | -95.7669 | +/- 3 ft | 19 H-102 (1,000 ft) | HC-4, 2.1 mi | tall grass |   |   |
| 19 | H-102 | Hydrant | 6 | Check on the April 22 base day. One shot clears 28 assets, including 6 model nodes. | Location and elevation (check shot) | 2,626,614.70 | 517762 | 36.4015 | -95.7635 | within 1 ft | 18 BO-06 (1,000 ft) | HC-4, 2.0 mi | Stored result should match E 2,626,614.73  N 517,762.45  El. 674.06 |   |   |
| 20 | H-065 | Hydrant | 6 | Model node J-0390 | Elevation | 2,630,116.20 | 512879 | 36.3879 | -95.752 | within 1 ft | 21 H-079 (343 ft) | HC-4, 0.9 mi |   |   |   |
| 21 | H-079 | Hydrant | 6 | Model node J-0385 | Location and elevation | 2,630,104.90 | 512537 | 36.3869 | -95.7521 | +/- 3 ft | 20 H-065 (343 ft) | HC-4, 0.9 mi |   |   |   |
| 22 | H-029 | Hydrant | 6 | Model node J-0175 | Elevation | 2,638,087.70 | 501678 | 36.3566 | -95.7258 | within 1 ft | 40 H-043 (226 ft) | HC-4, 1.9 mi |   |   |   |
| 23 | H-097 | Hydrant | 6 | Model node J-0170 | Elevation | 2,638,024.90 | 498718 | 36.3485 | -95.7263 | within 1 ft |   | HC-4, 2.4 mi |   |   |   |
| 24 | V-220 | Valve | 8 | Valve 6 in. or larger (8 in.) | Location | 2,635,443.80 | 509215 | 36.3775 | -95.7342 | +/- 2 ft |   | HC-4, 0.4 mi | tall grass |   |   |
| 25 | V-185 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,624,064.10 | 515129 | 36.3944 | -95.7724 | +/- 3 ft |   | HC-4, 2.1 mi | fence corner |   |   |
| 26 | V-181 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,619,557.90 | 518022 | 36.4027 | -95.7875 | +/- 2 ft |   | HC-4, 3.1 mi | behind mailbox |   |   |
| 27 | V-118 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2622244 | 524668 | 36.4208 | -95.7778 | +/- 2 ft |   | HC-4, 3.5 mi | lid paved over, probed |   |   |
| 28 | V-061 | Valve | 8 | Valve 6 in. or larger (8 in.) | Location | 2,617,845.90 | 522992 | 36.4164 | -95.7929 | +/- 3 ft | 17 H-083 (60 ft) | HC-3, 3.7 mi |   |   |   |
| 29 | V-158 | Valve | 10 | Valve 6 in. or larger (10 in.) | Location | 2611219 | 525684 | 36.4242 | -95.8152 | +/- 2 ft | 15 H-061 (487 ft), 16 H-089 (1,839 ft), 14 H-047 (2,344 ft) | HC-5, 2.9 mi | behind mailbox |   |   |
| 30 | V-008 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,607,019.50 | 525624 | 36.4243 | -95.8295 | +/- 2 ft | 14 H-047 (2,075 ft) | HC-5, 2.1 mi | fence corner |   |   |
| 31 | V-125 | Valve | 10 | Valve 6 in. or larger (10 in.) | Location | 2,603,718.70 | 525457 | 36.4241 | -95.8407 | +/- 3 ft | 32 V-004 (519 ft), 33 V-121 (656 ft), 58 M-0344 (2,566 ft) | HC-5, 1.5 mi | N side of rd |   |   |
| 32 | V-004 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,603,706.80 | 525976 | 36.4255 | -95.8407 | +/- 3 ft | 33 V-121 (138 ft), 31 V-125 (519 ft) | HC-5, 1.5 mi |   |   |   |
| 33 | V-121 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,603,716.30 | 526113 | 36.4259 | -95.8407 | +/- 2 ft | 32 V-004 (138 ft), 31 V-125 (656 ft) | HC-5, 1.5 mi |   |   |   |
| 34 | V-173 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,591,406.30 | 525629 | 36.4253 | -95.8826 | +/- 3 ft | 47 V-070 (843 ft), 48 H-011 (1,375 ft), 46 V-117 (1,681 ft) | HC-5, 1.1 mi |   |   |   |
| 35 | V-039 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,598,480.20 | 518426 | 36.4051 | -95.8591 | +/- 3 ft | 41 V-021 (968 ft), 10 H-076 (1,619 ft), 9 H-048 (2,461 ft) | HC-5, 0.9 mi |   |   |   |
| 36 | V-180 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,593,213.50 | 516659 | 36.4005 | -95.8771 | +/- 3 ft | 5 H-016 (829 ft), 57 M-0057 (2,636 ft) | HC-5, 1.3 mi | tall grass |   |   |
| 37 | V-201 | Valve | 6 | Valve 6 in. or larger (6 in.) | Location | 2,593,157.80 | 510072 | 36.3825 | -95.8778 | +/- 3 ft |   | HC-3, 2.1 mi |   |   |   |
| 38 | V-210 | Valve | 8 | Valve 6 in. or larger (8 in.). Moved in the road widening | Location | 2,596,446.40 | 496591 | 36.3452 | -95.8676 | +/- 3 ft |   | HC-1, 1.4 mi | moved, rd widening |   |   |
| 39 | V-020 | Valve | 8 | Valve 6 in. or larger (8 in.). Moved in the road widening | Location | 2,593,153.10 | 495340 | 36.342 | -95.8789 | +/- 3 ft |   | HC-1, 0.8 mi | moved, rd widening |   |   |
| 40 | H-043 | Hydrant | 6 | Other valve, hydrant, blowoff, air release | Location | 2,638,178.90 | 501884 | 36.3572 | -95.7255 | +/- 12 ft | 22 H-029 (226 ft) | HC-4, 1.8 mi |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. 19 (H-102) is a check, not a repair. If Red Fork has already cleared April 22 with OPUS when Homer gets there, skip it and shoot no. 41 instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If FIX will not reach 4 in about two minutes, do not store the point. Come back at another time of day, or set up R-401 as a base in KNOWN mode. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. 17 (H-083), 18 (BO-06) and 26 to 28 (V-181, V-118, V-061) are all within about a mile of the tank gate nail. Once OPUS confirms the nail, R-401 can be set on it in KNOWN mode if the cell signal is poor. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pole tip on the ground against the barrel for hydrants, and on the lid for valves. At H-102, set it where it was set on April 22, and write down which spot that was. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Standby list**

| If there is time left: the next 21, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| None of these fit in the 40. Any crew can shoot them once its tablet passes the control check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Asset ID | Type | Size (in.) | Why it is on the list | What we need | Go to easting | Go to northing | Latitude | Longitude | How close that is | Also close by (within half a mile) | Nearest Choi cap | Field note | Date shot | Point ID |
| 41 | V-021 | Valve | 4 | Other valve, hydrant, blowoff, air release | Location | 2,599,128.60 | 517708 | 36.4031 | -95.8569 | +/- 3 ft | 10 H-076 (803 ft), 35 V-039 (968 ft) | HC-5, 1.1 mi | box full of water |   |   |
| 42 | V-056 | Valve | 3 | Other valve, hydrant, blowoff, air release | Location | 2,595,797.20 | 517213 | 36.4019 | -95.8683 | +/- 3 ft | 57 M-0057 (539 ft), 9 H-048 (593 ft), 56 M-0066 (1,585 ft) | HC-5, 1.0 mi |   |   |   |
| 43 | V-197 | Valve | 4 | Other valve, hydrant, blowoff, air release | Location | 2595855 | 520234 | 36.4102 | -95.8678 | +/- 3 ft | 57 M-0057 (2,521 ft), 9 H-048 (2,542 ft) | HC-5, 0.5 mi | lid paved over, probed |   |   |
| 44 | V-009 | Valve | 2 | Other valve, hydrant, blowoff, air release | Location | 2,591,203.40 | 520413 | 36.411 | -95.8836 | +/- 3 ft | 6 H-007 (745 ft) | HC-5, 1.1 mi | E side of drive |   |   |
| 45 | V-209 | Valve | 4 | Other valve, hydrant, blowoff, air release | Location | 2,589,552.10 | 522988 | 36.4181 | -95.8891 | +/- 15 ft | 7 H-068 (494 ft), 46 V-117 (1,562 ft) | HC-5, 1.3 mi | E side of drive |   |   |
| 46 | V-117 | Valve | 4 | Other valve, hydrant, blowoff, air release | Location | 2,590,574.70 | 524168 | 36.4213 | -95.8855 | +/- 15 ft | 7 H-068 (1,290 ft), 47 V-070 (1,371 ft), 45 V-209 (1,562 ft) | HC-5, 1.1 mi | N side of rd |   |   |
| 47 | V-070 | Valve | 3 | Other valve, hydrant, blowoff, air release | Location | 2,590,567.90 | 525540 | 36.4251 | -95.8854 | +/- 3 ft | 34 V-173 (843 ft), 46 V-117 (1,371 ft), 48 H-011 (2,215 ft) | HC-5, 1.2 mi |   |   |   |
| 48 | H-011 | Hydrant | 6 | Other valve, hydrant, blowoff, air release | Location | 2,592,781.10 | 525626 | 36.4252 | -95.8779 | +/- 3 ft | 34 V-173 (1,375 ft), 47 V-070 (2,215 ft) | HC-5, 0.9 mi | box full of water |   |   |
| 49 | V-127 | Valve | 3 | Other valve, hydrant, blowoff, air release | Location | 2,598,489.10 | 524301 | 36.4212 | -95.8586 | +/- 3 ft |   | HC-5, 0.5 mi |   |   |   |
| 50 | V-113 | Valve | 2 | Other valve, hydrant, blowoff, air release | Location | 2,603,764.70 | 522540 | 36.4161 | -95.8408 | +/- 3 ft | 58 M-0344 (937 ft) | HC-5, 1.4 mi |   |   |   |
| 51 | V-032 | Valve | 3 | Other valve, hydrant, blowoff, air release | Location | 2,624,865.80 | 520401 | 36.4089 | -95.7693 | +/- 2 ft |   | HC-4, 2.6 mi | box full of water |   |   |
| 52 | M-0296 | Meter |   | Meter | Location | 2,605,260.90 | 496544 | 36.3446 | -95.8377 | +/- 66 ft |   | HC-3, 2.3 mi |   |   |   |
| 53 | M-0243 | Meter |   | Meter | Location | 2,595,842.40 | 505248 | 36.3691 | -95.869 | +/- 21 ft |   | HC-3, 1.7 mi |   |   |   |
| 54 | M-0353 | Meter |   | Meter | Location | 2,587,889.80 | 498548 | 36.3511 | -95.8965 | +/- 21 ft |   | HC-1, 1.1 mi |   |   |   |
| 55 | M-0248 | Meter |   | Meter | Location | 2,589,236.10 | 507190 | 36.3748 | -95.8913 | +/- 21 ft |   | HC-1, 2.7 mi |   |   |   |
| 56 | M-0066 | Meter |   | Meter | Location | 2,595,842.60 | 515629 | 36.3976 | -95.8682 | +/- 13 ft | 42 V-056 (1,585 ft), 9 H-048 (2,097 ft), 57 M-0057 (2,106 ft) | HC-5, 1.3 mi |   |   |   |
| 57 | M-0057 | Meter |   | Meter | Location | 2,595,624.90 | 517724 | 36.4033 | -95.8688 | +/- 21 ft | 9 H-048 (501 ft), 42 V-056 (539 ft), 56 M-0066 (2,106 ft) | HC-5, 0.9 mi |   |   |   |
| 58 | M-0344 | Meter |   | Meter | Location | 2,604,561.30 | 523034 | 36.4174 | -95.8381 | +/- 21 ft | 50 V-113 (937 ft), 31 V-125 (2,566 ft) | HC-5, 1.6 mi |   |   |   |
| 59 | M-0357 | Meter |   | Meter | Location | 2,606,207.30 | 517775 | 36.4028 | -95.8329 | +/- 21 ft | 13 H-046 (1,616 ft) | HC-3, 1.7 mi |   |   |   |
| 60 | M-0028 | Meter |   | Meter | Location | 2,638,100.80 | 511310 | 36.3831 | -95.725 | +/- 66 ft |   | HC-4, 0.7 mi |   |   |   |
| 61 | M-0315 | Meter |   | Meter | Location | 2,632,732.20 | 495013 | 36.3387 | -95.7445 | +/- 66 ft |   | HC-2, 2.7 mi |   |   |   |

… (more columns in the original file)

**Sheet: Map**

- Where the 40 shots are

**Sheet: Model nodes**

| For Olivia: elevation for every model node |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 80 ready now, 6 waiting on the April 22 check, 22 to be shot. Elevations are at the pole tip, NAVD88 (GEOID18), U.S. survey feet. Please replace the first batch with these. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | Asset ID | Type | Base demand (gpm) | Elevation to use (ft) | Ready? | Accuracy, 95% (ft) | Source point | Batch | Elevation as first exported (ft) | Export was off by (ft) | 10 m DEM placeholder (ft) | Differs from placeholder (ft) | Easting (ftUS) | Northing (ftUS) |
| J-0005 | PRV-04 | PRV | 0 | 691.08 | Ready | 0.2 | T4-4038 | T4-A | 691 | -0.0786 | 685 | 6.0786 | 2,607,755.20 | 491376 |
| J-0010 | H-096 | Hydrant | 8 | 716.61 | Ready | 0.19 | T4-4122 | T4-B | 712.84 | -3.7669 | 715 | 1.6069 | 2,624,835.53 | 491371 |
| J-0015 | TK-02 | Tank | 0 | 725.84 | Ready | 0.23 | T3-3004 | T3-A | 722.148 | -3.6888 | 730 | -4.1632 | 2,627,617.81 | 491315 |
| J-0020 | H-095 | Hydrant | 0.7 | 696.66 | Ready | 0.17 | T1-1002 | T1-A | 696.657 | 0 | 696 | 0.657 | 2,588,190.85 | 494004 |
| J-0025 | H-098 | Hydrant | 15.2 | 725.09 | Ready | 0.17 | T1-1009 | T1-A | 725.092 | 0 | 729 | -3.908 | 2,593,153.19 | 493787 |
| J-0030 | H-084 | Hydrant | 9.8 | 724.79 | Ready | 0.21 | T4-4018 | T4-A | 724.71 | -0.0786 | 725 | -0.2114 | 2,593,777.32 | 494011 |
| J-0035 | H-003 | Hydrant | 8.4 | 678.3 | Ready | 0.2 | T4-4039 | T4-A | 678.22 | -0.0786 | 674 | 4.2986 | 2,604,778.58 | 496600 |
| J-0040 | H-026 | Hydrant | 4.6 | 674.3 | Ready | 0.2 | T2-2029 | T2-A | 674.297 | 0.0013 | 671 | 3.2957 | 2,611,693.50 | 492219 |
| J-0045 | H-092 | Hydrant | 4.8 | 661.23 | Ready | 0.18 | T1-1168 | T1-E | 654.669 | -6.5617 | 660 | 1.2307 | 2,617,987.35 | 496598 |
| J-0050 | H-020 | Hydrant | 5.2 | 718.11 | Ready | 0.17 | T3-3020 | T3-A | 714.417 | -3.6884 | 724 | -5.8946 | 2,628,619.23 | 494013 |
| J-0055 | H-035 | Hydrant | 3.6 | 735.4 | Ready | 0.17 | T1-1102 | T1-A | 735.4 | 0 | 739 | -3.6 | 2635146 | 496595 |
| J-0060 | H-030 | Hydrant | 7.2 | 673.83 | Ready | 0.19 | T1-1023 | T1-A | 673.826 | 0 | 670 | 3.826 | 2,587,931.92 | 499795 |
| J-0065 | H-103 | Hydrant | 7.9 | 682.57 | Ready | 0.17 | T1-1005 | T1-A | 682.572 | 0 | 675 | 7.572 | 2,588,379.31 | 499233 |
| J-0070 | H-056 | Hydrant | 10.1 | 682.58 | Ready | 0.19 | T1-1031 | T1-A | 682.582 | 0 | 680 | 2.582 | 2,589,168.54 | 499292 |
| J-0075 | H-074 | Hydrant | 1 |   | Reshoot no. 2 |   |   |   |   |   | 683 |   | 2,590,614.53 | 499226 |
| J-0080 | H-058 | Hydrant | 3.7 | 645.5 | Ready | 0.22 | T4-4019 | T4-A | 645.42 | -0.0787 | 641 | 4.4987 | 2,593,204.94 | 502586 |
| J-0085 | H-013 | Hydrant | 8.3 | 683.95 | Ready | 0.21 | T4-4031 | T4-A | 683.87 | -0.0786 | 685 | -1.0514 | 2,593,308.12 | 499229 |
| J-0090 | H-057 | Hydrant | 7.9 | 650.71 | Ready | 0.19 | T3-3096 | T3-A | 647.026 | -3.6804 | 658 | -7.2936 | 2,596,700.29 | 501923 |
| J-0095 | H-015 | Hydrant | 4.7 | 658.83 | Ready | 0.22 | T3-3113 | T3-B | 648.585 | -10.2443 | 655 | 3.8293 | 2,606,409.81 | 500166 |
| J-0100 | H-077 | Hydrant | 6 |   | Reshoot no. 1 |   |   |   |   |   | 654 |   | 2,607,207.76 | 499234 |
| J-0105 | H-049 | Hydrant | 4.9 | 666.4 | Ready | 0.22 | T3-3119 | T3-B | 656.152 | -10.2442 | 681 | -14.6038 | 2,607,789.43 | 501919 |
| J-0110 | H-088 | Hydrant | 3.3 | 656.51 | Ready | 0.17 | T3-3124 | T3-B | 646.265 | -10.245 | 658 | -1.49 | 2,608,731.95 | 499290 |
| J-0115 | H-001 | Hydrant | 4.7 | 655.73 | Ready | 0.25 | T4-4036 | T4-A | 655.65 | -0.0787 | 657 | -1.2713 | 2,609,039.79 | 498224 |
| J-0120 | H-031 | Hydrant | 4.9 | 662.41 | Ready | 0.24 | T3-3111 | T3-B | 652.162 | -10.2446 | 661 | 1.4066 | 2,609,044.89 | 501024 |
| J-0125 | H-025 | Hydrant | 3.7 | 657.52 | Ready | 0.24 | T3-3125 | T3-B | 647.274 | -10.2457 | 657 | 0.5197 | 2,612,371.71 | 499227 |
| J-0130 | AR-03 | Air release | 0 | 692.22 | Ready | 0.18 | T1-1159 | T1-E | 685.66 | -6.5617 | 696 | -3.7783 | 2,614,268.48 | 502608 |
| J-0135 | H-087 | Hydrant | 12.5 | 695.08 | Ready | 0.16 | T1-1162 | T1-E | 688.519 | -6.5617 | 694 | 1.0807 | 2,616,912.18 | 502136 |
| J-0140 | H-080 | Hydrant | 12.1 | 684.82 | Ready | 0.21 | T1-1157 | T1-E | 678.258 | -6.5617 | 686 | -1.1803 | 2,619,604.09 | 500169 |
| J-0145 | H-036 | Hydrant | 3.7 | 704.96 | Ready | 0.19 | T3-3179 | T3-B | 694.716 | -10.2468 | 710 | -5.0372 | 2,621,219.13 | 501933 |
| J-0150 | H-075 | Hydrant | 9.3 | 708.47 | Ready | 0.21 | T3-3180 | T3-B | 698.225 | -10.2469 | 705 | 3.4719 | 2,621,886.53 | 501930 |
| J-0155 | H-101 | Hydrant | 3.6 | 694.18 | Ready | 0.2 | T3-3184 | T3-B | 683.932 | -10.2477 | 697 | -2.8203 | 2,622,806.26 | 499235 |
| J-0160 | BO-08 | Blowoff | 1.7 | 705.73 | Ready | 0.23 | T3-3177 | T3-B | 695.485 | -10.2482 | 701 | 4.7332 | 2,625,077.28 | 499237 |
| J-0165 | H-085 | Hydrant | 4.2 | 736.6 | Ready | 0.2 | T2-2165 | T2-C | 732.918 | -3.6864 | 737 | -0.3956 | 2,635,439.96 | 501854 |
| J-0170 | H-097 | Hydrant | 3.2 |   | Reshoot no. 23 |   |   |   |   |   | 740 |   | 2,638,024.94 | 498718 |
| J-0175 | H-029 | Hydrant | 1.1 |   | Reshoot no. 22 |   |   |   |   |   | 735 |   | 2,638,087.68 | 501677 |
| J-0180 | H-099 | Hydrant | 0.2 | 627.25 | Ready | 0.17 | T1-1042 | T1-A | 627.246 | 0 | 634 | -6.754 | 2,588,751.62 | 507202 |
| J-0185 | H-009 | Hydrant | 6.1 | 625.07 | Ready | 0.16 | T1-1040 | T1-A | 625.071 | 0 | 621 | 4.071 | 2,589,786.80 | 507149 |
| J-0190 | H-033 | Hydrant | 8.8 | 631.83 | Ready | 0.21 | T1-1045 | T1-A | 631.831 | 0 | 630 | 1.831 | 2,590,834.78 | 504521 |
| J-0195 | H-023 | Hydrant | 10.7 | 624.07 | Ready | 0.21 | T1-1054 | T1-A | 624.07 | 0 | 622 | 2.07 | 2,591,764.52 | 507204 |
| J-0200 | H-039 | Hydrant | 5 |   | Reshoot no. 3 |   |   |   |   |   | 645 |   | 2,595,848.96 | 508705 |
| J-0205 | H-012 | Hydrant | 1.9 | 639.29 | Ready | 0.18 | T4-4065 | T4-A | 639.21 | -0.0787 | 638 | 1.2887 | 2,597,700.45 | 504575 |
| J-0210 | H-052 | Hydrant | 0.6 | 643.57 | Ready | 0.2 | T4-4071 | T4-A | 643.49 | -0.0787 | 637 | 6.5687 | 2,598,776.67 | 504508 |
| J-0215 | H-044 | Hydrant | 5.4 | 652.8 | Ready | 0.2 | T2-2038 | T2-A | 652.802 | 0.0013 | 654 | -1.1993 | 2,600,892.96 | 504505 |
| J-0220 | PRV-03 | PRV | 0 |   | Reshoot no. 12 |   |   |   |   |   | 675 |   | 2,600,979.39 | 509788 |
| J-0225 | H-090 | Hydrant | 1 | 676.7 | Ready | 0.25 | T2-2043 | T2-A | 676.699 | 0.0014 | 678 | -1.3024 | 2,602,866.57 | 507146 |
| J-0230 | H-019 | Hydrant | 9.5 | 694.85 | Ready | 0.18 | T4-4092 | T4-B | 691.09 | -3.7585 | 692 | 2.8485 | 2,603,764.93 | 509921 |
| J-0235 | H-082 | Hydrant | 5.9 | 678.54 | Ready | 0.19 | T2-2060 | T2-A | 678.538 | 0.0014 | 679 | -0.4634 | 2,606,404.19 | 504250 |
| J-0240 | H-010 | Hydrant | 0.9 | 718.72 | Ready | 0.23 | T4-4080 | T4-B | 714.96 | -3.7592 | 719 | -0.2808 | 2,607,503.82 | 509790 |
| J-0245 | H-051 | Hydrant | 5 | 705 | Ready | 0.23 | T2-2056 | T2-A | 704.997 | 0.0014 | 705 | -0.0044 | 2,609,042.23 | 505709 |
| J-0250 | H-072 | Hydrant | 5.3 | 736.29 | Ready | 0.21 | T2-2135 | T2-B | 732.608 | -3.68 | 739 | -2.712 | 2,611,627.79 | 509839 |
| J-0255 | H-053 | Hydrant | 3.9 | 735.41 | Ready | 0.2 | T2-2093 | T2-A | 735.412 | 0.0015 | 734 | 1.4105 | 2,614,279.66 | 507158 |
| J-0260 | H-041 | Hydrant | 12.7 | 717.29 | Ready | 0.2 | T4-4005 | T4-A | 717.21 | -0.0786 | 723 | -5.7114 | 2,616,967.67 | 504150 |
| J-0265 | H-034 | Hydrant | 3.8 | 725.52 | Ready | 0.21 | T4-4007 | T4-A | 725.44 | -0.0785 | 724 | 1.5185 | 2,619,611.01 | 505415 |
| J-0270 | H-054 | Hydrant | 10.6 | 721.14 | Ready | 0.22 | T4-4127 | T4-C | 717.38 | -3.7634 | 718 | 3.1434 | 2,622,767.28 | 504513 |
| J-0275 | H-014 | Hydrant | 11.6 | 704.74 | Ready | 0.19 | T4-4136 | T4-C | 700.98 | -3.7633 | 704 | 0.7433 | 2,625,408.97 | 507206 |
| J-0280 | H-008 | Hydrant | 5.4 | 701.59 | Ready | 0.18 | T1-1074 | T1-B | 706.352 | 4.762 | 694 | 7.59 | 2,626,029.70 | 507159 |
| J-0285 | H-028 | Hydrant | 1.2 | 714.53 | Ready | 0.25 | T2-2181 | T2-C | 710.848 | -3.6862 | 710 | 4.5342 | 2,638,032.24 | 505270 |

… (51 more rows in the original file)

**Sheet: Batches**

| What we did to each batch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch figures are for RTK fixed shots. New E = (stored E + step 1) x step 2 + step 3 + step 4; N the same. New elev. = stored elev. x step 2 + steps 3 to 6. All in ftUS after step 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Crew | Dates | Receiver | Asset shots | RTK fixed | RTK float | SBAS or autonomous | What was wrong | What we did | As exported, E off by (ft) | As exported, N off by (ft) | As exported, elev. off by (ft) | Step 1: take off shift, E | Step 1: take off shift, N | Step 2: feet factor |
| T1-A | Homer | Jan 13 to Mar 27 and May 5, network days | R-417 | 125 | 92 | 9 | 24 | Nothing wrong. Correct settings. | None. | 0 | 0 | 0 | 0 | 0 | 1 |
| T1-B | Homer | Feb 11, own base at the bridge flat | R-417 | 14 | 14 | 0 | 0 | Base started in HERE mode, so it broadcast a 60-second average of its own position. | Moved the day by the miss at HC-4 (two shots, average). | -1.58 | -4.99 | 4.76 | 0 | 0 | 1 |
| T1-C | Homer | Mar 18, own base at the tank gate | R-417 | 16 | 16 | 0 | 0 | HERE mode again. | Moved the day to match five assets shot by other crews from the network (see Checks). | -5.71 | 1.23 | -7.6 | 0 | 0 | 1 |
| T1-D | Homer | Apr 22, own base at the tank gate | R-417 | 28 | 28 | 0 | 0 | HERE mode again, with a different error. | Carried the Mar 18 position of the nail to Apr 22 with the two logged antenna positions and heights. HOLD until checked. | 2.01 | 6.84 | 2.88 | 0 | 0 | 1 |
| T1-E | Homer | Apr 14 and 15, with Danielle's receiver | R-422 | 28 | 24 | 0 | 4 | Receiver took off the 2.000 m pole after its Apr 2 update, and the app took it off again. | Added 2.000 m (6.562 ft) to elevations. | 0 | 0 | -6.56 | 0 | 0 | 1 |
| T2-A | Sergio | Jan 14 to Mar 3 | R-405 | 98 | 83 | 4 | 11 | Project in international feet. | Converted to U.S. survey feet. | 5.21 | 1.01 | 0 | 0 | 0 | 1 |
| T2-B | Sergio | Mar 10 to Mar 24, 10:26 am | R-405 | 41 | 34 | 3 | 4 | International feet, and PlainsNet now sending ITRF2020. | Converted feet. Transformed ITRF2020 epoch 2020.00 to NAD83(2011). | 1.78 | 3.07 | -3.68 | 0 | 0 | 1 |
| T2-C | Sergio | Mar 24, 10:48 am to May 6 | R-405 | 74 | 56 | 5 | 13 | As T2-B, plus the Match to map shift. | Removed the shift, converted feet, transformed the datum. | 1.34 | 0.87 | -3.68 | 0.48 | 2.2 | 1 |
| T3-A | Danielle | Jan 21 to Mar 26 | R-422 | 104 | 81 | 4 | 19 | Stream is ITRF2020. Tablet was told WGS84 (generic), which applies a zero shift. | Transformed ITRF2020 epoch 2020.00 to NAD83(2011). | -3.45 | 2.05 | -3.68 | 0 | 0 | 1 |
| T3-B | Danielle | Apr 3 to Apr 30 | R-422 | 79 | 70 | 4 | 5 | As T3-A, plus the double pole height after the Apr 2 update. | Transformed the datum. Added 2.000 m to elevations. | -3.44 | 2.05 | -10.24 | 0 | 0 | 1 |
| T4-A | Pedro | Feb 5 to Mar 3 | R-409 | 69 | 56 | 4 | 9 | International feet. Older geoid model. | Converted feet. Raised elevations 0.08 ft for the geoid. | 5.21 | 1 | -0.08 | 0 | 0 | 1 |
| T4-B | Pedro | Mar 6 to Mar 25 | R-409 | 49 | 44 | 0 | 5 | As T4-A, and PlainsNet now sending ITRF2020. | As T4-A, plus the datum transformation. | 1.78 | 3.06 | -3.76 | 0 | 0 | 1 |
| T4-C | Pedro | Apr 2 to May 7 | R-409 | 64 | 46 | 5 | 13 | As T4-B, plus the copied map shift. | Removed the shift, then as T4-B. | 1.32 | 0.89 | -3.76 | 0.48 | 2.2 | 1 |
| SBAS and autonomous positions come from the satellites in an ITRF-type frame, so they get the datum step in every batch, whatever the stream was. For T1-A, T1-E, T2-A, T3 and T4-A this shows on the Shots sheet, not here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Datum step: 14-parameter ITRF2020 to NAD83(2011) at epoch 2020.00 (PROJ, EPSG:9989 to EPSG:6319). It varies by only 0.02 ft across the district. Coordinates computed point by point. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feet factor: 0.3048 / (1200/3937) = 0.999998. On an easting of 2.6 million feet that is 5.2 ft, on a northing of 0.5 million feet it is 1.0 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T4 exports no latitude, longitude, station or geoid value. Its history was worked out from six control shots, 44 fixed shots of 2012 survey points and repeats with other crews. Every T4 day has at least one such check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T4 geoid: the tablet uses GEOID12B. Elevations came out 0.08 ft low at six control shots and 0.07 ft low at 29 repeats. We added 0.08 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tank gate nail (from T1-C): N 519,588.03  E 2,622,484.00 ftUS; lat 36.406792221, lon -95.777425554, ellipsoid height 180.942 m. Compare this with OPUS. To revise T1-D, change columns V to X of its rows on the Shots sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Days**

| Every tablet, every day: the evidence |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shows that each change of setting or stream falls where we say it does. 2012 points are compared after scaling them to grid; moved assets are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tablet | Date | Batch | Receiver | Station ID of corrections | RTK fixed | RTK float | SBAS | Autonomous | Control point shot | Control miss as exported, location (ft) | Control miss as exported, elev. (ft) | Control miss after, location (ft) | Control miss after, elev. (ft) | 2012 points compared | Typical miss as exported (ft) |
| T1 | 2026-01-13 | T1-A | R-417 | 2071 | 16 | 0 | 0 | 0 | HC-1 | 0.03 | 0.07 | 0.03 | 0.07 | 8 | 0.07 |
| T1 | 2026-01-20 | T1-A | R-417 | 2071 | 13 | 0 | 5 | 0 |   |   |   |   |   | 7 | 0.08 |
| T1 | 2026-01-28 | T1-A | R-417 | 2071 | 16 | 0 | 0 | 0 | HC-3 | 0.03 | -0.02 | 0.03 | -0.02 | 8 | 0.07 |
| T1 | 2026-02-04 | T1-A | R-417 | 2071 | 13 | 4 | 0 | 0 |   |   |   |   |   | 5 | 0.09 |
| T1 | 2026-02-11 | T1-B | R-417 | 1 | 14 | 0 | 0 | 0 | HC-4, HC-4 | 5.23 | 4.76 | 0.02 | 0 | 5 | 5.18 |
| T1 | 2026-02-19 | T1-A | R-417 | 2071 | 7 | 0 | 7 | 0 |   |   |   |   |   | 0 |   |
| T1 | 2026-03-04 | T1-A | R-417 | 2071 | 12 | 0 | 4 | 0 | HC-2 | 0.06 | -0.13 | 0.06 | -0.13 | 6 | 0.08 |
| T1 | 2026-03-18 | T1-C | R-417 | 1 | 16 | 0 | 0 | 0 |   |   |   |   |   | 0 |   |
| T1 | 2026-03-27 | T1-A | R-417 | 2071 | 6 | 0 | 6 | 2 |   |   |   |   |   | 0 |   |
| T1 | 2026-04-14 | T1-E | R-422 | 2071 | 14 | 0 | 0 | 0 | HC-2 | 0.04 | -6.49 | 0.04 | 0.07 | 10 | 0.07 |
| T1 | 2026-04-15 | T1-E | R-422 | 2071 | 10 | 0 | 4 | 0 |   |   |   |   |   | 4 | 0.05 |
| T1 | 2026-04-22 | T1-D | R-417 | 1 | 28 | 0 | 0 | 0 |   |   |   |   |   | 0 |   |
| T1 | 2026-05-05 | T1-A | R-417 | 2071 | 9 | 5 | 0 | 0 | HC-5 | 0.08 | 0.08 | 0.08 | 0.08 | 0 |   |
| T2 | 2026-01-14 | T2-A | R-405 | 2010 | 16 | 0 | 0 | 0 | HC-2 | 5.36 | 0.01 | 0.03 | 0.01 | 4 | 5.36 |
| T2 | 2026-01-22 | T2-A | R-405 | 2010 | 13 | 0 | 5 | 0 |   |   |   |   |   | 6 | 5.3 |
| T2 | 2026-02-03 | T2-A | R-405 | 2010 | 17 | 0 | 0 | 0 |   |   |   |   |   | 4 | 5.35 |
| T2 | 2026-02-12 | T2-A | R-405 | 2010 | 15 | 4 | 0 | 0 | HC-3 | 5.28 | 0 | 0.03 | 0 | 7 | 5.28 |
| T2 | 2026-02-25 | T2-A | R-405 | 2010 | 13 | 0 | 0 | 0 |   |   |   |   |   | 2 | 5.3 |
| T2 | 2026-03-03 | T2-A | R-405 | 2010 | 9 | 0 | 6 | 0 | HC-3 | 5.25 | -0.05 | 0.06 | -0.06 | 3 | 5.32 |
| T2 | 2026-03-10 | T2-B | R-405 | 2120 | 17 | 0 | 0 | 0 | HC-3 | 3.56 | -3.64 | 0.05 | 0.04 | 9 | 3.58 |
| T2 | 2026-03-17 | T2-B | R-405 | 2120 | 7 | 3 | 4 | 0 | HC-5 | 3.56 | -3.67 | 0.01 | 0.01 | 0 |   |
| T2 | 2026-03-24 | T2-B | R-405 | 2120 | 10 | 0 | 0 | 0 |   |   |   |   |   | 2 | 3.58 |
| T2 | 2026-03-24 | T2-C | R-405 | 2120 | 9 | 0 | 0 | 0 |   |   |   |   |   | 2 | 1.57 |
| T2 | 2026-03-31 | T2-C | R-405 | 2120 | 9 | 0 | 5 | 2 | HC-2 | 1.53 | -3.72 | 0.04 | -0.04 | 4 | 1.62 |
| T2 | 2026-04-09 | T2-C | R-405 | 2120 | 16 | 0 | 0 | 0 |   |   |   |   |   | 5 | 1.64 |
| T2 | 2026-04-21 | T2-C | R-405 | 2120 | 10 | 5 | 0 | 0 | HC-4 | 1.61 | -3.68 | 0.01 | 0 | 4 | 1.59 |
| T2 | 2026-05-06 | T2-C | R-405 | 2120 | 12 | 0 | 6 | 0 |   |   |   |   |   | 0 |   |
| T3 | 2026-01-21 | T3-A | R-422 | 2120 | 15 | 0 | 0 | 0 | HC-2 | 3.98 | -3.73 | 0.05 | -0.04 | 4 | 3.99 |
| T3 | 2026-01-29 | T3-A | R-422 | 2120 | 11 | 0 | 5 | 0 |   |   |   |   |   | 4 | 4.03 |
| T3 | 2026-02-10 | T3-A | R-422 | 2120 | 5 | 0 | 6 | 2 | HC-5 | 4.07 | -3.67 | 0.06 | 0.01 | 0 |   |
| T3 | 2026-02-24 | T3-A | R-422 | 2120 | 8 | 4 | 0 | 0 |   |   |   |   |   | 0 |   |
| T3 | 2026-03-05 | T3-A | R-422 | 2120 | 8 | 0 | 6 | 0 |   |   |   |   |   | 0 |   |
| T3 | 2026-03-12 | T3-A | R-422 | 2120 | 17 | 0 | 0 | 0 | HC-1 | 4.04 | -3.56 | 0.03 | 0.12 | 8 | 4.01 |
| T3 | 2026-03-26 | T3-A | R-422 | 2120 | 17 | 0 | 0 | 0 | HC-1 | 4.02 | -3.61 | 0.05 | 0.08 | 7 | 3.98 |
| T3 | 2026-04-03 | T3-B | R-422 | 2120 | 17 | 0 | 0 | 0 | HC-2 | 4.04 | -10.29 | 0.04 | -0.04 | 8 | 4.02 |
| T3 | 2026-04-08 | T3-B | R-422 | 2120 | 14 | 4 | 0 | 0 |   |   |   |   |   | 0 |   |
| T3 | 2026-04-17 | T3-B | R-422 | 2120 | 14 | 0 | 0 | 0 | HC-3 | 4.01 | -10.25 | 0.02 | -0.01 | 6 | 4.02 |
| T3 | 2026-04-23 | T3-B | R-422 | 2120 | 10 | 0 | 5 | 0 |   |   |   |   |   | 0 |   |
| T3 | 2026-04-30 | T3-B | R-422 | 2120 | 15 | 0 | 0 | 0 | HC-2 | 4.04 | -10.17 | 0.05 | 0.08 | 9 | 3.95 |
| T4 | 2026-02-05 | T4-A | R-409 | not exported | 13 | 0 | 0 | 0 | HC-3 | 5.36 | -0.08 | 0.06 | 0 | 4 | 5.31 |
| T4 | 2026-02-18 | T4-A | R-409 | not exported | 14 | 0 | 4 | 0 |   |   |   |   |   | 5 | 5.27 |
| T4 | 2026-02-26 | T4-A | R-409 | not exported | 17 | 4 | 0 | 0 |   |   |   |   |   | 8 | 5.3 |
| T4 | 2026-03-03 | T4-A | R-409 | not exported | 12 | 0 | 5 | 0 | HC-1 | 5.28 | -0.12 | 0.01 | -0.04 | 5 | 5.27 |
| T4 | 2026-03-06 | T4-B | R-409 | not exported | 20 | 0 | 0 | 0 | HC-3 | 3.53 | -3.69 | 0.04 | 0.07 | 8 | 3.51 |
| T4 | 2026-03-19 | T4-B | R-409 | not exported | 9 | 0 | 5 | 0 |   |   |   |   |   | 4 | 3.57 |
| T4 | 2026-03-25 | T4-B | R-409 | not exported | 15 | 0 | 0 | 0 | HC-2 | 3.58 | -3.74 | 0.07 | 0.02 | 6 | 3.52 |
| T4 | 2026-04-02 | T4-C | R-409 | not exported | 15 | 0 | 0 | 0 | HC-3 | 1.55 | -3.8 | 0.03 | -0.04 | 4 | 1.58 |
| T4 | 2026-04-10 | T4-C | R-409 | not exported | 9 | 0 | 6 | 0 |   |   |   |   |   | 0 |   |
| T4 | 2026-04-24 | T4-C | R-409 | not exported | 8 | 0 | 6 | 1 | HC-5 | 1.57 | -3.78 | 0.06 | -0.03 | 0 |   |
| T4 | 2026-05-07 | T4-C | R-409 | not exported | 14 | 5 | 0 | 0 |   |   |   |   |   | 0 |   |

… (more columns in the original file)

**Sheet: Checks**

| Control shots, before and after |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 27 shots on Linh Choi's caps, oldest first. After correction the worst is 0.08 ft in location and 0.13 ft in elevation. The T1-B pair was used to correct its own day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Tablet | Date | Batch | Choi cap | Choi easting | Choi northing | Choi elevation | Exported easting | Exported northing | Exported elev. | Export miss, E | Export miss, N | Export miss, elev. | Corrected easting | Corrected northing |
| T1-1001 | T1 | 2026-01-13 | T1-A | HC-1 | 2,589,856.54 | 493041 | 707.89 | 2,589,856.55 | 493041 | 707.958 | 0.009 | -0.026 | 0.068 | 2,589,856.55 | 493041 |
| T2-2001 | T2 | 2026-01-14 | T2-A | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,984.16 | 497619 | 668.543 | 5.266 | 1.01 | 0.013 | 2,618,978.92 | 497618 |
| T3-3001 | T3 | 2026-01-21 | T3-A | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,975.46 | 497620 | 664.802 | -3.437 | 1.999 | -3.728 | 2,618,978.90 | 497618 |
| T1-1036 | T1 | 2026-01-28 | T1-A | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,173.67 | 508856 | 694.883 | 0.029 | 0.018 | -0.017 | 2,604,173.67 | 508856 |
| T4-4001 | T4 | 2026-02-05 | T4-A | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,178.90 | 508857 | 694.82 | 5.254 | 1.051 | -0.08 | 2,604,173.69 | 508856 |
| T3-3033 | T3 | 2026-02-10 | T3-A | HC-5 | 2,596,350.86 | 522626 | 640.26 | 2,596,347.37 | 522628 | 636.591 | -3.492 | 2.085 | -3.669 | 2,596,350.82 | 522626 |
| T1-1070 | T1 | 2026-02-11 | T1-B | HC-4 | 2,634,490.03 | 510818 | 661.34 | 2,634,488.47 | 510813 | 666.116 | -1.558 | -4.976 | 4.776 | 2,634,490.05 | 510818 |
| T1-1085 | T1 | 2026-02-11 | T1-B | HC-4 | 2,634,490.03 | 510818 | 661.34 | 2,634,488.44 | 510813 | 666.089 | -1.592 | -4.998 | 4.749 | 2,634,490.01 | 510818 |
| T2-2053 | T2 | 2026-02-12 | T2-A | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,178.83 | 508857 | 694.897 | 5.181 | 0.996 | -0.003 | 2,604,173.62 | 508856 |
| T4-4054 | T4 | 2026-03-03 | T4-A | HC-1 | 2,589,856.54 | 493041 | 707.89 | 2,589,861.73 | 493042 | 707.77 | 5.192 | 0.987 | -0.12 | 2,589,856.55 | 493041 |
| T2-2086 | T2 | 2026-03-03 | T2-A | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,178.80 | 508857 | 694.845 | 5.15 | 1.031 | -0.055 | 2,604,173.59 | 508856 |
| T1-1100 | T1 | 2026-03-04 | T1-A | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,978.95 | 497618 | 668.404 | 0.058 | -0.002 | -0.126 | 2,618,978.95 | 497618 |
| T4-4072 | T4 | 2026-03-06 | T4-B | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,175.44 | 508859 | 691.21 | 1.794 | 3.041 | -3.69 | 2,604,173.68 | 508856 |
| T2-2102 | T2 | 2026-03-10 | T2-B | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,175.46 | 508859 | 691.259 | 1.813 | 3.063 | -3.641 | 2,604,173.70 | 508856 |
| T3-3073 | T3 | 2026-03-12 | T3-A | HC-1 | 2,589,856.54 | 493041 | 707.89 | 2,589,853.06 | 493043 | 704.326 | -3.473 | 2.059 | -3.564 | 2,589,856.51 | 493041 |
| T2-2120 | T2 | 2026-03-17 | T2-B | HC-5 | 2,596,350.86 | 522626 | 640.26 | 2,596,352.62 | 522629 | 636.592 | 1.753 | 3.101 | -3.668 | 2,596,350.87 | 522626 |
| T4-4107 | T4 | 2026-03-25 | T4-B | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,980.76 | 497621 | 664.79 | 1.864 | 3.052 | -3.74 | 2,618,978.96 | 497618 |
| T3-3091 | T3 | 2026-03-26 | T3-A | HC-1 | 2,589,856.54 | 493041 | 707.89 | 2,589,853.10 | 493043 | 704.284 | -3.436 | 2.091 | -3.606 | 2,589,856.55 | 493041 |
| T2-2154 | T2 | 2026-03-31 | T2-C | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,980.19 | 497619 | 664.806 | 1.292 | 0.813 | -3.724 | 2,618,978.87 | 497618 |
| T4-4123 | T4 | 2026-04-02 | T4-C | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,174.95 | 508857 | 691.1 | 1.304 | 0.841 | -3.8 | 2,604,173.67 | 508856 |
| T3-3109 | T3 | 2026-04-03 | T3-B | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,975.41 | 497620 | 658.244 | -3.485 | 2.041 | -10.286 | 2,618,978.85 | 497618 |
| T1-1147 | T1 | 2026-04-14 | T1-E | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,978.87 | 497618 | 662.036 | -0.029 | -0.034 | -6.494 | 2,618,978.87 | 497618 |
| T3-3145 | T3 | 2026-04-17 | T3-B | HC-3 | 2,604,173.65 | 508856 | 694.9 | 2,604,170.21 | 508858 | 684.653 | -3.438 | 2.061 | -10.247 | 2,604,173.65 | 508856 |
| T2-2187 | T2 | 2026-04-21 | T2-C | HC-4 | 2,634,490.03 | 510818 | 661.34 | 2,634,491.39 | 510819 | 657.659 | 1.358 | 0.866 | -3.681 | 2,634,490.04 | 510818 |
| T4-4154 | T4 | 2026-04-24 | T4-C | HC-5 | 2,596,350.86 | 522626 | 640.26 | 2,596,352.12 | 522627 | 636.48 | 1.256 | 0.949 | -3.78 | 2,596,350.85 | 522626 |
| T3-3175 | T3 | 2026-04-30 | T3-B | HC-2 | 2,618,978.90 | 497618 | 668.53 | 2,618,975.41 | 497620 | 658.358 | -3.487 | 2.049 | -10.172 | 2,618,978.85 | 497618 |
| T1-1204 | T1 | 2026-05-05 | T1-A | HC-5 | 2,596,350.86 | 522626 | 640.26 | 2,596,350.83 | 522626 | 640.344 | -0.038 | -0.065 | 0.084 | 2,596,350.83 | 522626 |
| March 18 base day: how far five assets had to move to match the other crews |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mar 18 point | Asset | Matching shot | Its batch | Move E (ft) | Move N (ft) | Move elev. (ft) |   |   |   |   |   |   |   |   |   |
| T1-1117 | H-059 | T3-3144 | T3-B | 5.732 | -1.224 | 7.574 |   |   |   |   |   |   |   |   |   |
| T1-1120 | V-195 | T2-2215 | T2-C | 5.67 | -1.169 | 7.595 |   |   |   |   |   |   |   |   |   |
| T1-1122 | H-086 | T3-3134 | T3-B | 5.729 | -1.213 | 7.637 |   |   |   |   |   |   |   |   |   |
| T1-1126 | V-166 | T4-4170 | T4-C | 5.693 | -1.266 | 7.613 |   |   |   |   |   |   |   |   |   |
| T1-1127 | V-106 | T3-3138 | T3-B | 5.732 | -1.269 | 7.594 |   |   |   |   |   |   |   |   |   |
| Average, used for T1-C |   |   |   | 5.7112 | -1.2282 | 7.6026 |   |   |   |   |   |   |   |   |   |
| Assets shot more than once with an RTK fix, after correction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset | Points |   |   | Batches |   | Shots | Location spread (ft) | Elevation spread (ft) |   |   |   |   |   |   |   |
| AR-03 | T1-1159, T4-4111 |   |   | T1-E, T4-B |   | 2 | 0.02 | 0.03 |   |   |   |   |   |   |   |
| BO-04 | T1-1116, T3-3019 |   |   | T1-A, T3-A |   | 2 | 0.1 | 0.02 |   |   |   |   |   |   |   |
| H-006 | T3-3052, T4-4167 |   |   | T3-A, T4-C |   | 2 | 0.04 | 0.15 |   |   |   |   |   |   |   |
| H-009 | T1-1040, T3-3080 |   |   | T1-A, T3-A |   | 2 | 0.04 | 0.04 |   |   |   |   |   |   |   |
| H-015 | T3-3113, T4-4043 |   |   | T3-B, T4-A |   | 2 | 0.1 | 0.1 |   |   |   |   |   |   |   |
| H-020 | T3-3006, T3-3020 |   |   | T3-A |   | 2 | 0.05 | 0.14 |   |   |   |   |   |   |   |
| H-022 | T2-2130, T3-3050 |   |   | T2-B, T3-A |   | 2 | 0.03 | 0.08 |   |   |   |   |   |   |   |
| H-024 | T1-1108, T3-3017 |   |   | T1-A, T3-A |   | 2 | 0.01 | 0.04 |   |   |   |   |   |   |   |
| H-030 | T1-1023, T4-4030 |   |   | T1-A, T4-A |   | 2 | 0.02 | 0.17 |   |   |   |   |   |   |   |
| H-033 | T1-1045, T3-3087 |   |   | T1-A, T3-A |   | 2 | 0.04 | 0.04 |   |   |   |   |   |   |   |
| H-042 | T2-2212, T3-3136, T4-4183 |   |   | T2-C, T3-B, T4-C |   | 3 | 0.12 | 0.16 |   |   |   |   |   |   |   |
| H-050 | T1-1212, T3-3049, T3-3063 |   |   | T1-A, T3-A |   | 3 | 0.05 | 0.08 |   |   |   |   |   |   |   |
| H-053 | T2-2093, T4-4010 |   |   | T2-A, T4-A |   | 2 | 0.02 | 0.12 |   |   |   |   |   |   |   |
| H-056 | T1-1031, T4-4027 |   |   | T1-A, T4-A |   | 2 | 0.06 | 0.09 |   |   |   |   |   |   |   |
| H-059 | T1-1117, T3-3144 |   |   | T1-C, T3-B |   | 2 | 0.02 | 0.03 |   |   |   |   |   |   |   |
| H-062 | T2-2078, T4-4108 |   |   | T2-A, T4-B |   | 2 | 0.03 | 0.04 |   |   |   |   |   |   |   |
| H-071 | T2-2092, T3-3150, T4-4133 |   |   | T2-A, T3-B, T4-C |   | 3 | 0.14 | 0.13 |   |   |   |   |   |   |   |
| H-080 | T1-1157, T3-3182 |   |   | T1-E, T3-B |   | 2 | 0.08 | 0.12 |   |   |   |   |   |   |   |
| H-082 | T2-2060, T2-2144 |   |   | T2-A, T2-B |   | 2 | 0.06 | 0.19 |   |   |   |   |   |   |   |
| H-086 | T1-1122, T3-3134 |   |   | T1-C, T3-B |   | 2 | 0.02 | 0.03 |   |   |   |   |   |   |   |

… (44 more rows and more columns in the original file)

**Sheet: Shots**

| Every shot, with each correction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 816 shots. The Final columns are live formulas, so each step can be checked or changed. The Assets sheet holds plain values and does not update from here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Tablet | Crew | Receiver | UTC time | Asset ID | Feature | Fix | Station ID | HRMS (m) | VRMS (m) | Batch | Stored easting | Stored northing | Stored elev. | Shift in stored E |
| T1-1001 | T1 | HPatterson | R-417 | 2026-01-13 14:12:04 |   | Control | RTK fixed | 2071 | 0.015 | 0.021 | T1-A | 2,589,856.55 | 493041 | 707.958 | 0 |
| T1-1002 | T1 | HPatterson | R-417 | 2026-01-13 14:18:42 | H-095 | Hydrant | RTK fixed | 2071 | 0.012 | 0.021 | T1-A | 2,588,190.85 | 494004 | 696.657 | 0 |
| T1-1003 | T1 | HPatterson | R-417 | 2026-01-13 14:32:52 | M-0329 | Meter | RTK fixed | 2071 | 0.009 | 0.023 | T1-A | 2,588,119.87 | 493945 | 696.17 | 0 |
| T1-1004 | T1 | HPatterson | R-417 | 2026-01-13 14:45:45 | M-0082 | Meter | RTK fixed | 2071 | 0.014 | 0.017 | T1-A | 2,589,127.50 | 491307 | 693.106 | 0 |
| T1-1005 | T1 | HPatterson | R-417 | 2026-01-13 14:59:23 | H-103 | Hydrant | RTK fixed | 2071 | 0.013 | 0.021 | T1-A | 2,588,379.31 | 499233 | 682.572 | 0 |
| T1-1006 | T1 | HPatterson | R-417 | 2026-01-13 15:06:47 | M-0351 | Meter | RTK fixed | 2071 | 0.013 | 0.017 | T1-A | 2,593,046.49 | 491368 | 716.985 | 0 |
| T1-1007 | T1 | HPatterson | R-417 | 2026-01-13 15:20:45 | M-0053 | Meter | RTK fixed | 2071 | 0.017 | 0.017 | T1-A | 2,593,204.41 | 494031 | 724.705 | 0 |
| T1-1008 | T1 | HPatterson | R-417 | 2026-01-13 15:34:00 | M-0030 | Meter | RTK fixed | 2071 | 0.01 | 0.027 | T1-A | 2,590,570.33 | 494546 | 713.393 | 0 |
| T1-1009 | T1 | HPatterson | R-417 | 2026-01-13 15:47:13 | H-098 | Hydrant | RTK fixed | 2071 | 0.015 | 0.021 | T1-A | 2,593,153.19 | 493787 | 725.092 | 0 |
| T1-1010 | T1 | HPatterson | R-417 | 2026-01-13 16:00:03 | V-058 | Valve | RTK fixed | 2071 | 0.014 | 0.016 | T1-A | 2,590,504.47 | 493178 | 711.26 | 0 |
| T1-1011 | T1 | HPatterson | R-417 | 2026-01-13 16:03:51 | V-193 | Valve | RTK fixed | 2071 | 0.011 | 0.022 | T1-A | 2,588,757.73 | 499295 | 682.93 | 0 |
| T1-1012 | T1 | HPatterson | R-417 | 2026-01-13 16:11:30 | V-085 | Valve | RTK fixed | 2071 | 0.01 | 0.017 | T1-A | 2,590,585.52 | 496639 | 705.613 | 0 |
| T1-1013 | T1 | HPatterson | R-417 | 2026-01-13 16:24:28 | M-0363 | Meter | RTK fixed | 2071 | 0.009 | 0.015 | T1-A | 2,590,565.44 | 496927 | 704.371 | 0 |
| T1-1014 | T1 | HPatterson | R-417 | 2026-01-13 16:34:19 | V-112 | Valve | RTK fixed | 2071 | 0.016 | 0.031 | T1-A | 2,593,144.24 | 495120 | 721.575 | 0 |
| T1-1015 | T1 | HPatterson | R-417 | 2026-01-13 16:46:17 | M-0052 | Meter | RTK fixed | 2071 | 0.014 | 0.022 | T1-A | 2,590,564.08 | 497540 | 700.858 | 0 |
| T1-1016 | T1 | HPatterson | R-417 | 2026-01-13 16:59:10 | V-063 | Valve | RTK fixed | 2071 | 0.016 | 0.017 | T1-A | 2,596,860.88 | 494013 | 727.225 | 0 |
| T1-1017 | T1 | HPatterson | R-417 | 2026-01-13 17:02:56 | V-103 | Valve | RTK fixed | 2071 | 0.009 | 0.021 | T1-A | 2,593,149.37 | 495897 | 716.899 | 0 |
| T1-1018 | T1 | HPatterson | R-417 | 2026-01-20 14:24:17 | V-145 | Valve | RTK fixed | 2071 | 0.016 | 0.019 | T1-A | 2,593,110.19 | 494009 | 723.454 | 0 |
| T1-1019 | T1 | HPatterson | R-417 | 2026-01-20 14:35:26 | M-0328 | Meter | RTK fixed | 2071 | 0.009 | 0.015 | T1-A | 2,593,155.74 | 494215 | 723.732 | 0 |
| T1-1020 | T1 | HPatterson | R-417 | 2026-01-20 14:39:06 | V-089 | Valve | RTK fixed | 2071 | 0.011 | 0.019 | T1-A | 2,587,920.46 | 499588 | 678.342 | 0 |
| T1-1021 | T1 | HPatterson | R-417 | 2026-01-20 14:51:52 | M-0310 | Meter | RTK fixed | 2071 | 0.01 | 0.031 | T1-A | 2,590,300.45 | 499226 | 683.103 | 0 |
| T1-1022 | T1 | HPatterson | R-417 | 2026-01-20 15:02:01 | V-182 | Valve | RTK fixed | 2071 | 0.016 | 0.016 | T1-A | 2,590,567.85 | 496520 | 705.844 | 0 |
| T1-1023 | T1 | HPatterson | R-417 | 2026-01-20 15:09:47 | H-030 | Hydrant | RTK fixed | 2071 | 0.014 | 0.024 | T1-A | 2,587,931.92 | 499795 | 673.826 | 0 |
| T1-1024 | T1 | HPatterson | R-417 | 2026-01-20 15:21:58 | V-020 | Valve | Satellite (SBAS) | 133 | 0.393 | 0.727 | T1-A | 2,593,149.65 | 495342 | 709.818 | 0 |
| T1-1025 | T1 | HPatterson | R-417 | 2026-01-20 15:30:32 | H-095 | Hydrant | RTK fixed | 2071 | 0.014 | 0.028 | T1-A | 2,588,190.92 | 494004 | 696.709 | 0 |
| T1-1026 | T1 | HPatterson | R-417 | 2026-01-20 15:36:24 | M-0177 | Meter | Satellite (SBAS) | 133 | 0.385 | 0.9 | T1-A | 2,593,142.35 | 493386 | 720.853 | 0 |
| T1-1027 | T1 | HPatterson | R-417 | 2026-01-20 15:45:51 | M-0088 | Meter | Satellite (SBAS) | 133 | 0.481 | 0.887 | T1-A | 2,597,371.51 | 493947 | 724.954 | 0 |
| T1-1028 | T1 | HPatterson | R-417 | 2026-01-20 15:54:13 | V-210 | Valve | Satellite (SBAS) | 133 | 0.394 | 0.687 | T1-A | 2,596,442.98 | 496593 | 707.173 | 0 |
| T1-1029 | T1 | HPatterson | R-417 | 2026-01-20 16:04:00 | M-0072 | Meter | Satellite (SBAS) | 133 | 0.377 | 1.064 | T1-A | 2,590,556.57 | 498505 | 686.487 | 0 |
| T1-1030 | T1 | HPatterson | R-417 | 2026-01-20 16:16:44 | V-162 | Valve | RTK fixed | 2071 | 0.017 | 0.028 | T1-A | 2,594,356.89 | 499287 | 682.039 | 0 |
| T1-1031 | T1 | HPatterson | R-417 | 2026-01-20 16:22:54 | H-056 | Hydrant | RTK fixed | 2071 | 0.011 | 0.024 | T1-A | 2,589,168.54 | 499292 | 682.582 | 0 |
| T1-1032 | T1 | HPatterson | R-417 | 2026-01-20 16:35:29 | V-058 | Valve | RTK fixed | 2071 | 0.012 | 0.031 | T1-A | 2,590,504.53 | 493178 | 711.359 | 0 |
| T1-1033 | T1 | HPatterson | R-417 | 2026-01-20 16:44:59 | M-0114 | Meter | RTK fixed | 2071 | 0.011 | 0.02 | T1-A | 2,595,845.96 | 495378 | 720.111 | 0 |
| T1-1034 | T1 | HPatterson | R-417 | 2026-01-20 16:58:40 | M-0342 | Meter | RTK fixed | 2071 | 0.011 | 0.029 | T1-A | 2,596,070.71 | 493948 | 726.808 | 0 |
| T1-1035 | T1 | HPatterson | R-417 | 2026-01-20 17:12:36 | M-0103 | Meter | RTK fixed | 2071 | 0.012 | 0.03 | T1-A | 2,593,215.51 | 499071 | 685.43 | 0 |
| T1-1036 | T1 | HPatterson | R-417 | 2026-01-28 14:17:07 |   | Control | RTK fixed | 2071 | 0.009 | 0.016 | T1-A | 2,604,173.67 | 508856 | 694.883 | 0 |
| T1-1037 | T1 | HPatterson | R-417 | 2026-01-28 14:23:27 | V-040 | Valve | RTK fixed | 2071 | 0.013 | 0.031 | T1-A | 2,587,926.53 | 503888 | 639.507 | 0 |
| T1-1038 | T1 | HPatterson | R-417 | 2026-01-28 14:31:39 | V-147 | Valve | RTK fixed | 2071 | 0.013 | 0.024 | T1-A | 2,590,009.82 | 504561 | 632.218 | 0 |
| T1-1039 | T1 | HPatterson | R-417 | 2026-01-28 14:40:37 | V-170 | Valve | RTK fixed | 2071 | 0.008 | 0.017 | T1-A | 2,590,568.31 | 507150 | 625.002 | 0 |
| T1-1040 | T1 | HPatterson | R-417 | 2026-01-28 14:53:26 | H-009 | Hydrant | RTK fixed | 2071 | 0.015 | 0.02 | T1-A | 2,589,786.79 | 507149 | 625.071 | 0 |
| T1-1041 | T1 | HPatterson | R-417 | 2026-01-28 14:58:58 | M-0309 | Meter | RTK fixed | 2071 | 0.01 | 0.027 | T1-A | 2,588,440.12 | 509787 | 636.135 | 0 |
| T1-1042 | T1 | HPatterson | R-417 | 2026-01-28 15:06:53 | H-099 | Hydrant | RTK fixed | 2071 | 0.016 | 0.021 | T1-A | 2,588,751.62 | 507202 | 627.246 | 0 |
| T1-1043 | T1 | HPatterson | R-417 | 2026-01-28 15:18:56 | M-0220 | Meter | RTK fixed | 2071 | 0.011 | 0.016 | T1-A | 2,588,006.25 | 509799 | 637.56 | 0 |
| T1-1044 | T1 | HPatterson | R-417 | 2026-01-28 15:30:12 | V-096 | Valve | RTK fixed | 2071 | 0.015 | 0.029 | T1-A | 2,587,880.27 | 508188 | 629.396 | 0 |
| T1-1045 | T1 | HPatterson | R-417 | 2026-01-28 15:36:30 | H-033 | Hydrant | RTK fixed | 2071 | 0.016 | 0.028 | T1-A | 2,590,834.79 | 504521 | 631.831 | 0 |
| T1-1046 | T1 | HPatterson | R-417 | 2026-01-28 15:41:38 | V-211 | Valve | RTK fixed | 2071 | 0.015 | 0.018 | T1-A | 2,590,267.53 | 504512 | 631.142 | 0 |
| T1-1047 | T1 | HPatterson | R-417 | 2026-01-28 15:54:38 | V-059 | Valve | RTK fixed | 2071 | 0.008 | 0.03 | T1-A | 2,590,563.23 | 505968 | 627.749 | 0 |
| T1-1048 | T1 | HPatterson | R-417 | 2026-01-28 16:04:39 | M-0304 | Meter | RTK fixed | 2071 | 0.018 | 0.027 | T1-A | 2,591,147.40 | 507155 | 626.317 | 0 |
| T1-1049 | T1 | HPatterson | R-417 | 2026-01-28 16:14:24 | M-0147 | Meter | RTK fixed | 2071 | 0.018 | 0.031 | T1-A | 2,593,155.60 | 506066 | 625.249 | 0 |
| T1-1050 | T1 | HPatterson | R-417 | 2026-01-28 16:17:54 | M-0327 | Meter | RTK fixed | 2071 | 0.017 | 0.021 | T1-A | 2,589,665.72 | 512492 | 651.081 | 0 |
| T1-1051 | T1 | HPatterson | R-417 | 2026-01-28 16:30:12 | M-0236 | Meter | RTK fixed | 2071 | 0.012 | 0.017 | T1-A | 2,590,570.48 | 503270 | 639.017 | 0 |
| T1-1052 | T1 | HPatterson | R-417 | 2026-01-28 16:36:58 | V-010 | Valve | RTK fixed | 2071 | 0.013 | 0.017 | T1-A | 2,587,928.33 | 511813 | 648.524 | 0 |
| T1-1053 | T1 | HPatterson | R-417 | 2026-02-04 14:15:49 | V-147 | Valve | RTK fixed | 2071 | 0.015 | 0.019 | T1-A | 2,590,009.87 | 504562 | 632.313 | 0 |
| T1-1054 | T1 | HPatterson | R-417 | 2026-02-04 14:23:09 | H-023 | Hydrant | RTK fixed | 2071 | 0.009 | 0.029 | T1-A | 2,591,764.52 | 507204 | 624.07 | 0 |
| T1-1055 | T1 | HPatterson | R-417 | 2026-02-04 14:37:58 | M-0305 | Meter | RTK fixed | 2071 | 0.008 | 0.02 | T1-A | 2,592,794.84 | 507155 | 627.553 | 0 |
| T1-1056 | T1 | HPatterson | R-417 | 2026-02-04 14:50:56 | V-062 | Valve | RTK fixed | 2071 | 0.019 | 0.023 | T1-A | 2,593,205.60 | 503469 | 637.553 | 0 |
| T1-1057 | T1 | HPatterson | R-417 | 2026-02-04 14:55:18 | M-0204 | Meter | RTK fixed | 2071 | 0.018 | 0.022 | T1-A | 2,593,211.24 | 508113 | 629.722 | 0 |

… (759 more rows and more columns in the original file)
