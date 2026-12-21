# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## N2\_Contractor.gpkg

[Open the file](output/N2_Contractor.gpkg) · map data, 76 KB

**Table: avoidance\_areas** (17 rows)

| fid | geom | area\_no | instruction | issued |
|---|---|---|---|---|
| 1 | (binary) | AZ-01 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 2 | (binary) | AZ-02 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 3 | (binary) | AZ-03 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 4 | (binary) | AZ-04 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 5 | (binary) | AZ-05 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 6 | (binary) | AZ-06 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 7 | (binary) | AZ-07 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 8 | (binary) | AZ-08 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 9 | (binary) | AZ-09 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 10 | (binary) | AZ-10 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 11 | (binary) | AZ-11 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 12 | (binary) | AZ-12 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 13 | (binary) | AZ-13 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 14 | (binary) | AZ-14 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |
| 15 | (binary) | AZ-15 | KEEP OUT. No dredging, anchoring, spudding or pipeline. | 2026-04-13 |

… (2 more rows in the original file)

**Table: caution\_lines** (1 rows)

| fid | geom | line\_no | instruction | issued |
|---|---|---|---|---|
| 1 | (binary) | C-1 | CAUTION. Possible buried cable or pipe, not identified. May run on past both ends. Confirm owner with the county before working near it. | 2026-04-13 |

## N2\_Targets\_v4.gpkg

[Open the file](output/N2_Targets_v4.gpkg) · map data, 180 KB

**Table: targets** (72 rows)

| fid | geom | target\_id | x\_ft | y\_ft | pos\_source | target\_class | first\_survey | last\_seen | status | pi\_call | fmsf\_no | merged\_into | remarks | edited\_by | edited\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | T-001 | 542462 | 2,225,114.10 | M98-01 | MAG | S1998 | S1998 | NO\_COVERAGE | NFW |   |   | Isolated monopole. Position corrected from NAD27. 2026: Outside the 2026 lines and the county 2026 dredge limits. | SL | 2026-04-13 |
| 2 | (binary) | T-002 | 544796 | 2,225,595.10 | Mean of M26-006, M26-022 (adjacent lines) | MAG | S1998 | S2026 | CONFIRMED | NFW |   |   | 1998 position corrected from NAD27. T-024 merged in, same source. | SL | 2026-04-13 |
| 3 | (binary) | T-003 | 543948 | 2,224,933.10 | M98-03 | MAG | S1998 | S1998 | NO\_COVERAGE | NFW |   |   | Position corrected from NAD27. 2026: Inside the 2026 lines but too weak to expect: 11 nT when found, est. under 2 nT at the nearest 2026 line (26 ft off), under the 5 nT pick limit. | SL | 2026-04-13 |
| 4 | (binary) | T-004 | 542490 | 2,223,918.50 | Mean of M26-004, M26-015 (adjacent lines) | MAG | S1998 | S2026 | CONFIRMED | NFW |   |   | 1998 position corrected from NAD27. T-027 merged in, same source. | SL | 2026-04-13 |
| 5 | (binary) | T-005 | 544956 | 2,224,821.00 | Mean of M26-030, M26-043 (adjacent lines) | MAG | S1998 | S2026 | CONFIRMED | AVOID |   |   | Strong dipole, high gradient. Buried, nothing on 2012 or 2026 sonar. 1998 position corrected from NAD27. Dive Aug 2019 negative, but made on the v3 point, 180 ft SSW of the corrected position, with a 75 ft search. It does not clear this target. 2026 has it on two lines. | SL | 2026-04-13 |
| 6 | (binary) | T-006 | 544291 | 2,224,266.30 | Mean of SC26-14, SC26-18, SC26-20 | BOTH | S1998 | S2026 | CONFIRMED | AVOID |   |   | 1998 report App. B: monopole, strong and compact, avoid or dive. (The v3 remark "strong, sharp dipole" is not in the pages we hold.) T-029 merged in, angular partly buried contact, AVOID carries over. 1998 position corrected from NAD27. Call was NFW in v3. | SL | 2026-04-13 |
| 7 | (binary) | T-007 | 544897 | 2,223,404.10 | M98-07 | MAG | S1998 | S1998 | NOT\_SEEN | NFW |   |   | Position corrected from NAD27. 2026: Lines 146 and 147 pass 22 and 27 ft away with good mag and should have shown about 45 and 30 nT. Nothing there. | SL | 2026-04-13 |
| 8 | (binary) | T-008 | 546064 | 2,223,557.00 | Mean of M26-086, M26-094 (adjacent lines) | MAG | S1998 | S2026 | CONFIRMED | NFW |   |   | 1998 position corrected from NAD27. | SL | 2026-04-13 |
| 9 | (binary) | T-009 | 543738 | 2,223,601.50 | Mean of M26-029, M26-053 (adjacent lines) | MAG | S1998 | S2026 | CONFIRMED | NFW |   |   | 1998 position corrected from NAD27. T-035 merged in, same source. | SL | 2026-04-13 |
| 10 | (binary) | T-010 | 545294 | 2,223,287.10 | M98-10 | MAG | S1998 | S1998 | NO\_COVERAGE | NFW |   |   | Position corrected from NAD27. 2026: Inside the 2026 lines but too weak to expect: 12 nT when found, est. under 2 nT at the nearest 2026 line (23 ft off), under the 5 nT pick limit. | SL | 2026-04-13 |
| 11 | (binary) | T-011 | 543188 | 2,222,591.50 | Mean of M26-079, M26-095 (adjacent lines) | MAG | S1998 | S2026 | CONFIRMED | NFW |   |   | 1998 position corrected from NAD27. T-038 merged in, same source. | SL | 2026-04-13 |
| 12 | (binary) | T-012 | 546199 | 2,225,369.10 | M98-12 | MAG | S1998 | S1998 | MERGED | NFW |   | L-01 | Small, single line. v4: on the line of L-01, not a separate object. Position corrected from NAD27. | SL | 2026-04-13 |
| 13 | (binary) | T-013 | 545062 | 2,224,017.10 | M98-13 | MAG | S1998 | S1998 | NO\_COVERAGE | NFW |   |   | Position corrected from NAD27. 2026: Closest line (138) not run in 2026. Est. 3 nT at line 137 (28 ft off), under the 5 nT pick limit. | SL | 2026-04-13 |
| 14 | (binary) | T-014 | 544236 | 2,222,849.60 | Mean of SC26-26, SC26-31, SC26-35 | BOTH | S1998 | S2026 | CONFIRMED | AVOID |   |   | Strong and compact, avoid or dive (1998 report). "Possible anchor or large fitting" in v3 is not in the pages we hold. T-043 merged in: the oblong contact called NFW in 2012 lies on this anomaly. Now BOTH, margin goes from 100 to 200 ft. 1998 position corrected from NAD27. | SL | 2026-04-13 |
| 15 | (binary) | T-015 | 543349 | 2,223,203.10 | M98-15 | MAG | S1998 | S1998 | NO\_COVERAGE | NFW |   |   | Position corrected from NAD27. 2026: Inside the 2026 lines but too weak to expect: 10 nT when found, est. 1 nT at the nearest 2026 line (21 ft off), under the 5 nT pick limit. | SL | 2026-04-13 |

… (57 more rows in the original file)

**Table: observations** (198 rows)

| fid | geom | obs\_id | target\_id | survey\_id | sensor | line | heading\_deg | x\_src | y\_src | src\_crs | x\_ft | y\_ft | peak\_nt | mag\_type | duration\_ft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | M98-01 | T-001 | S1998 | MAG | 98-05 | 60 | 386240 | 2,224,943.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 542462 | 2,225,114.10 | 53 | M- | 36 |
| 2 | (binary) | M98-02 | T-002 | S1998 | MAG | 98-10 | 240 | 388569 | 2,225,425.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 544791 | 2,225,596.10 | 113 | M- | 33 |
| 3 | (binary) | M98-03 | T-003 | S1998 | MAG | 98-11 | 60 | 387726 | 2,224,762.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 543948 | 2,224,933.10 | 11 | D | 37 |
| 4 | (binary) | M98-04 | T-004 | S1998 | MAG | 98-12 | 240 | 386266 | 2,223,746.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 542488 | 2,223,917.10 | 77 | D | 33 |
| 5 | (binary) | M98-05 | T-005 | S1998 | MAG | 98-15 | 60 | 388730 | 2,224,651.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 544952 | 2,224,822.10 | 337 | D | 36 |
| 6 | (binary) | M98-06 | T-006 | S1998 | MAG | 98-16 | 240 | 388062 | 2,224,094.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 544284 | 2,224,265.10 | 582 | M- | 33 |
| 7 | (binary) | M98-07 | T-007 | S1998 | MAG | 98-23 | 60 | 388675 | 2,223,233.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 544897 | 2,223,404.10 | 210 | M+ | 38 |
| 8 | (binary) | M98-08 | T-008 | S1998 | MAG | 98-26 | 240 | 389847 | 2,223,390.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 546069 | 2,223,561.10 | 180 | M- | 35 |
| 9 | (binary) | M98-09 | T-009 | S1998 | MAG | 98-18 | 240 | 387522 | 2,223,434.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 543744 | 2,223,605.10 | 182 | M- | 35 |
| 10 | (binary) | M98-10 | T-010 | S1998 | MAG | 98-25 | 60 | 389072 | 2,223,116.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 545294 | 2,223,287.10 | 12 | D | 29 |
| 11 | (binary) | M98-11 | T-011 | S1998 | MAG | 98-22 | 240 | 386962 | 2,222,418.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 543184 | 2,222,589.00 | 90 | M- | 35 |
| 12 | (binary) | M98-12 | L-01 | S1998 | MAG | 98-16 | 240 | 389977 | 2,225,198.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 546199 | 2,225,369.10 | 22 | D | 39 |
| 13 | (binary) | M98-13 | T-013 | S1998 | MAG | 98-20 | 240 | 388840 | 2,223,846.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 545062 | 2,224,017.10 | 24 | M- | 50 |
| 14 | (binary) | M98-14 | T-014 | S1998 | MAG | 98-24 | 240 | 388013 | 2,222,676.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 544235 | 2,222,847.10 | 371 | D | 41 |
| 15 | (binary) | M98-15 | T-015 | S1998 | MAG | 98-19 | 60 | 387127 | 2,223,032.00 | NAD27 / Florida East, US survey ft (EPSG:26758) | 543349 | 2,223,203.10 | 10 | M+ | 38 |

… (183 more rows and more columns in the original file)

**Table: avoidance\_zones** (17 rows)

| fid | geom | zone\_id | target\_id | margin\_ft | basis | remarks | edited\_by | edited\_on |
|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | AZ-01 | T-005 | 100 | DHR letter 11 Sep 2013 | Redrawn v4: 100 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). Part of this zone is only the old circle, drawn on the uncorrected 1998 position. Releasing that part needs DHR … | SL | 2026-04-13 |
| 2 | (binary) | AZ-02 | T-014 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). Part of this zone is only the old circle, drawn on the uncorrected 1998 position. Releasing that part needs DHR … | SL | 2026-04-13 |
| 3 | (binary) | AZ-03 | T-017 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). Part of this zone is only the old circle, drawn on the uncorrected 1998 position. Releasing that part needs DHR … | SL | 2026-04-13 |
| 4 | (binary) | AZ-04 | T-021 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). | SL | 2026-04-13 |
| 5 | (binary) | AZ-05 | T-022 | 100 | DHR letter 11 Sep 2013 | Redrawn v4: 100 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). Target is crab traps, NFW. Can go once DHR concurs in writing. | SL | 2026-04-13 |
| 6 | (binary) | AZ-06 | T-006 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). Issued in 2013 under T-029, now T-006. | SL | 2026-04-13 |
| 7 | (binary) | AZ-07 | T-031 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). Target recovered in 2019. Can go once DHR concurs in writing. | SL | 2026-04-13 |
| 8 | (binary) | AZ-08 | T-036 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). | SL | 2026-04-13 |
| 9 | (binary) | AZ-09 | T-037 | 100 | DHR letter 11 Sep 2013 | Redrawn v4: 100 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). | SL | 2026-04-13 |
| 10 | (binary) | AZ-10 | T-040 | 100 | DHR letter 11 Sep 2013 | Redrawn v4: 100 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). | SL | 2026-04-13 |
| 11 | (binary) | AZ-11 | T-042 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). | SL | 2026-04-13 |
| 12 | (binary) | AZ-12 | T-044 | 200 | DHR letter 11 Sep 2013 | Redrawn v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). The 2013 circle is kept inside it (condition 3). | SL | 2026-04-13 |
| 13 | (binary) | AZ-13 | T-056 | 200 | PI call AVOID 26 Mar 2026; margin per DHR letter 11 Sep 2013 | New in v4: 200 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). | SL | 2026-04-13 |
| 14 | (binary) | AZ-14 | T-060 | 100 | PI call AVOID 26 Mar 2026; margin per DHR letter 11 Sep 2013 | New in v4: 100 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). | SL | 2026-04-13 |
| 15 | (binary) | AZ-15 | T-062 | 100 | PI call AVOID 26 Mar 2026; margin per DHR letter 11 Sep 2013 | New in v4: 100 ft from the outermost recorded limits of all observations (mag duration along the line, half the sonar length all round). | SL | 2026-04-13 |

… (2 more rows in the original file)

**Table: linear\_features** (1 rows)

| fid | geom | line\_id | description | basis | remarks | edited\_by | edited\_on |
|---|---|---|---|---|---|---|---|
| 1 | (binary) | L-01 | Possible buried cable or pipe. Owner not known. | 19 mag picks 2026 (lines 121-137, 141, 142), M12-029, M12-034, M98-12. Best-fit straight line. | 1,487 ft, grid bearing 015/195, all 2026 picks within 7 ft of it. 7-17 nT, nothing on sonar, so buried. Runs off the survey at the NE end. Not picked SW of line 142; may go on below 5 nT. All picks NFW (AW), no zone. Not tied to any chart or permit yet. | SL | 2026-04-13 |

**Table: survey\_areas** (5 rows)

| fid | geom | area\_id | description |
|---|---|---|---|
| 1 | (binary) | S2012 | 2012 survey limits, Borrow Area N-2 |
| 2 | (binary) | N2-2026 | N-2 dredge limits, reduced footprint (county, Jan 2026) |
| 3 | (binary) | S2026 | 2026 survey limits, lines 101-161 as run (boat track) |
| 4 | (binary) | S2026-GAP1 | No 2026 mag between lines 137 and 141 (138-140 not run). Sonar covers it. |
| 5 | (binary) | S2026-GAP2 | No usable 2026 mag on line 149, signal LOW, about 900 ft. Sonar covers it. |

**Table: surveys** (3 rows)

| fid | survey\_id | survey\_year | contractor | sensors | line\_spacing\_ft | mag\_threshold\_nt | notes |
|---|---|---|---|---|---|---|---|
| 1 | S1998 | 1998 | Tidewater Archaeological Surveys, Savannah GA | mag, (sonar poor quality, no contacts reported) | 150 | 10 | From paper report, App. B table. Plane coordinates keyed by LH. Coordinates are on NAD27 (report 3.2), corrected to NAD83 in v4. |
| 2 | S2012 | 2012 | Sawpit Creek Marine Archaeology (in-house) | mag, sonar | 100 | 10 | HYPACK, NAD83. Layback applied and checked on reciprocal lines. Only the strongest pick per target was kept, except T-044. |
| 3 | S2026 | 2026 | Sawpit Creek Marine Archaeology (in-house) | mag (G-882), sonar (EdgeTech 4125, 600 kHz, 50 m range) | 50 | 5 | 17-19 Mar 2026, job 26-011, lines 101-161, RTK. Lines 138-140 not run. Mag LOW on line 149 events 28-35, not rerun. Fish 26-28 ft off bottom on lines 121, 123, 125, 132, 134, 136. Mag picks on lines 122, 124, 126-131, 133, 135, 137 and 141 were logged with the wrong layback and are corrected here. … |

**Table: change\_log** (36 rows)

| fid | log\_date | who | table\_name | change | reason |
|---|---|---|---|---|---|
| 1 | 2012-11-12 | LH | all | Database created (v1). |   |
| 2 | 2012-11-14 | LH | targets, observations | Loaded T-001 to T-018 from 1998 report. | X + 156,166.67 to go from 500,000 to 656,166.67 false easting. Y unchanged, same origin latitude. |
| 3 | 2012-12-03 | LH | targets, observations | Loaded T-019 to T-052 from 2012 survey. | PI calls from AW list 11/30/2012. |
| 4 | 2012-12-04 | LH | targets | 1998 targets with no 2012 pick within 50 ft set to NOT\_SEEN. | All 18. 150 ft lines in 1998, positions probably poor. |
| 5 | 2013-09-19 | LH | avoidance\_zones | Loaded AZ-01 to AZ-12. | DHR letter 11 Sep 2013 |
| 6 | 2013-09-20 | LH | all | Issued as v2. Zones to county and DHR. |   |
| 7 | 2018-11-06 | LH | all | Converted Access/shapefile set to GeoPackage, no content changes. Issued as v3. |   |
| 8 | 2026-04-13 | SL | surveys | Added S2026. | March 2026 survey loaded. |
| 9 | 2026-04-13 | SL | surveys | S1998 notes: datum added. | Report section 3.2. |
| 10 | 2026-04-13 | SL | observations, targets | 1998 positions recomputed from NAD27: M98-01 to M98-18. Moved 55 ft E and 171 ft N (180 ft) from v3. x\_src, y\_src unchanged. | v3 added 156,166.67 to X and left Y alone. The 1998 sheets are NAD27 (report 3.2), so the datum shift was missing. Used the report's own monument shift (+0.8099 in lat, 0.5991 in lon), no grid file. Check: 7 of the 18 then fall within 10 ft of a 2012 source. |
| 11 | 2026-04-13 | SL | observations | Loaded 2026: M26-001 to M26-100 and SC26-01 to SC26-36. PI call for each is in remarks. M26-091 left without a target (vessel noise, see its remarks). | March 2026 survey. Sonar lat/lon file does not name a datum; taken as NAD83(2011), the HYPACK setup. It agrees with 2012 contacts within about 10 ft. |
| 12 | 2026-04-13 | SL | observations | 41 mag picks moved 77 ft back along the line: M26-038, M26-039, M26-040, M26-041, M26-042, M26-043, M26-044, M26-045, M26-046, M26-047, M26-048, M26-049, M26-050, M26-051, M26-052, M26-053, M26-054, M26-055, M26-056, M26-057, M26-058, M26-059, M26-060, M26-061, M26-062, M26-063, M26-064, M26-065, … | Cable let out from 100 to 175 ft after line 136 on 18 Mar; HYPACK layback stayed at 116 ft until the morning of 19 Mar, when it was set to 193 ft (field log). Nav confirms 116 ft was used. Sonar is pole mounted and not affected. |
| 13 | 2026-04-13 | SL | targets | Added 20 new targets, T-053 to T-072. | 2026 detections that match nothing already in the table. Ledge contacts entered as NFW targets, as T-030 was in 2012. |
| 14 | 2026-04-13 | SL | targets, observations | T-024 MERGED into T-002. M12-006 moved to T-002. | Same source: 4 ft apart once the 1998 position is corrected from NAD27. Lower number kept (dict. 4.2). |
| 15 | 2026-04-13 | SL | targets, observations | T-027 MERGED into T-004. M12-009 moved to T-004. | Same source: 8 ft apart once the 1998 position is corrected from NAD27. Lower number kept (dict. 4.2). |

… (21 more rows in the original file)

## N2\_v4\_Memo.docx

[Open the file](output/N2_v4_Memo.docx) · Word document, 39 KB

**To:** Rebecca Nunez **From:** Sophia Little **Date:** April 13, 2026  
**Internal. Names target locations and a recorded site. Do not forward outside.**

#### Know this before you walk in

- **Nothing comes off the avoidance list today.** Bruce’s dives support dropping two of the four, T‑022 and T‑031, but only after the state agrees in writing. T‑005 and T‑040 stay.

- **The contractor file cannot go on the county web page.** It shows exactly where the sites are, including the recorded wreck.

- **The zones the county has had since 2013 are wrong.** Three targets (T‑005, T‑014, T‑017) lie outside their own circles. Nobody should dredge from the old zones.

- **There may be a buried cable or pipe across the northeast end** of the dredge area. We need the owner.

- **Hold the contractor file until Amy rules on T‑061** (below). It has no zone now and may need one. Janet should also agree in writing not to pass the file on.

#### For the county

- **The dives, for Gloria.** T‑031: trawl door recovered, spot clear. T‑022: crab traps, still there, modern. T‑005: Bruce dived 180 ft from the real position because v3 had it plotted wrong, and the March survey still sees it. T‑040: the chain came out but something solid is still there at 4.5 ft, and March still sees it.

- **The web page.** Gloria can post words without a map or coordinates: “The borrow area has been surveyed three times. Seventeen areas, about 56 of its 310 acres, are closed to dredging.” Check with the state before giving the county the file itself, since county records can be requested by the public.

- **More closed ground.** Zones take up 56 acres of the dredge area, up from 21. Five new zones account for 16. The rest is mostly from measuring margins from the edge of each anomaly, as the 2013 letter requires, where v3 measured from the center.

- **The cable or pipe (L‑01).** A straight line of small magnetic hits, 1,490 ft long, seen on all 19 lines run across it. Amy called every hit no further work, so it has no zone. I put it in the contractor file as a caution line.

- **The skipped lines.** With 138 to 140 not run, a 200 ft strip through the middle of the dredge area has no magnetometer data. Line 149 also lost about 900 ft. Sonar covers both, but would miss anything buried. I recommend running these four lines before anyone dredges there.

#### For Amy, back on the 20th

- **T‑061, most urgent.** She called this sonar contact a ledge because there was no mag within 60 ft. Two mag picks were plotted 77 ft off. Corrected, they sit 28 and 33 ft from it, one on each side. I kept her call (no further work, no zone). If Janet needs the file sooner, I can add a temporary 200 ft keep-out there.

- **T‑022 and T‑031.** Her agreement to ask the state to release them.

- **Five new zones** (T‑056, T‑060, T‑062, T‑068, T‑071). The letter lets us add zones on her determination. I used her pick calls. At T‑060 she gave two picks different calls, so I used AVOID. T‑071 is DEFER and needs another look.

- **M26‑091**, the 640 ft anomaly she held for the log. The log has a tug and barge crossing close ahead at the time. I gave it no target or zone.

- **T‑037.** Strong in 2012, gone in March on two good lines. AVOID and its zone stand.

#### For the state, one letter once Amy agrees

- Ask for written concurrence to drop the zones for T‑022 and T‑031 (about 4 acres back), and the misplaced 2013 circles for T‑005, T‑014 and T‑017 (under 1 acre). All are still in the files until then.

- Send the v4 zones and corrected positions. T‑029 in their letter is now T‑006.

- **Tell them about 2019.** Bruce’s memo says it was never sent. We recovered the door and the chain from two targets their letter says to avoid, and both were scrapped.

- Report that more of the wreck, T‑044 (8DU24117), is exposed than in 2012.

#### Where the targets stand

**62 targets, plus the cable or pipe.** v3 had 52. I added 20, and 10 were merged as duplicates or parts of the cable.

| **Status**      | **Targets** | **What it means**                                                                  |
|-----------------|-------------|------------------------------------------------------------------------------------|
| **Confirmed**   | 43          | Seen in March: 23 old, 20 new                                                      |
| **Not seen**    | 3           | Should have shown and didn’t: T‑007, T‑030, T‑037                                  |
| **No coverage** | 15          | 6 outside the survey, 3 where we have no mag data, 6 too weak for our line spacing |
| **Removed**     | 1           | T‑031                                                                              |

**Calls:** 15 AVOID (T‑031 is still one, until Amy changes it), 1 DEFER, 46 no further work. **Zones:** 17, one for each AVOID and DEFER target plus T‑022 until the state releases it.

#### What changed from v3

- **1998 positions.** The 1998 report used the older NAD27 datum, and v3 converted it only in part. All 18 targets moved 180 ft north-northeast. Seven then matched 2012 targets within 10 ft and were merged: T‑024 into T‑002, T‑027 into T‑004, T‑029 into T‑006, T‑035 into T‑009, T‑038 into T‑011, T‑043 into T‑014 and T‑049 into T‑016.

- **New targets.** T‑053 to T‑072: 4 AVOID, 1 DEFER, 15 no further work.

- **Cable or pipe.** L‑01 takes in T‑012, T‑046 and T‑051.

- **Calls.** T‑006 is now AVOID, since it is the same object as T‑029. T‑022 is now no further work on Amy’s March calls.

- **March mag positions.** On the 18th the cable was let out after line 136, but HYPACK kept the old layback. I moved 41 picks back 77 ft. Sonar was not affected.

- **Margins.** T‑014 and T‑017 went from 100 to 200 ft because both now have sonar contacts. No 2013 zone was moved or made smaller.

- **My judgment calls.** I listed the six weak targets as “no coverage” rather than “not seen”. All six are no further work, so no zone depends on it. I also took the sonar coordinates as NAD83(2011), since the file doesn’t say. They match the 2012 positions.
