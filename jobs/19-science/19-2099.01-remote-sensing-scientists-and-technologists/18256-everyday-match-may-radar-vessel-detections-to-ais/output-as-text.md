# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WG4\_2026-05\_map.pdf

[Open the file](output/WG4_2026-05_map.pdf) · PDF, 69 KB

```
3°24'W
3°12'W
3°00'W
2°48'W
2°36'W
2°24'W
2°12'W
3°42'N
3°48'N
3°54'N
4°00'N
4°06'N
4°12'N
4°18'N
4°24'N
4°30'N
0
5
10 nautical miles
Seasonal closure SC-2
Monitoring box WG-4
260504-012
260522-006
260504-008
260510-005
260510-014
260510-015
260516-012
260522-009
260522-010
260504-014
260510-011
260510-027
260522-005
260522-011
260528-007
260528-016
260528-020
New fixed object
260504-001
260510-003
260516-001
260516-008
260516-015
260516-016 (on line)
260522-022
260528-008
FX-01 oil production ship
FX-02 loading buoy
FX-03 oil production ship
FX-05 ocean data buoy
260528-005
260528-027
0
10
20 km
N
Unmatched detections
Code D: unmatched vessel. No AIS vessel
fits. High confidence
Code D, low confidence: weak echo, may
not be a vessel
Code G: unmatched, possible AIS-gap
vessel. No AIS was being received from
a vessel of fitting size expected
nearby. All three are high confidence
Pass date (about 18:30 UTC)
4 May 2026: 4 unmatched, 2 inside SC-2
10 May 2026: 6 unmatched, 4 inside SC-2
16 May 2026: 5 unmatched, 2 inside
SC-2, 1 on the line
22 May 2026: 6 unmatched, 5 inside SC-2
28 May 2026: 6 unmatched, 2 inside SC-2
Labels are detection IDs: yymmdd-number.
Other marks
Code M: vessel matched to AIS (80), at
its AIS position
Code F: known fixed structure
Code N: new fixed object, seen 10, 16,
22 and 28 May. Not a moving vessel.
Type not known
Seasonal closure SC-2: closed to all
fishing vessels, 1 May to 31 July 2026
Monitoring box WG-4
"On line" means within 1 km of the SC-2
boundary: too close to call, not counted as
inside.
How far off could a position be?
Radar plots a moving vessel too far north or south. If it was stopped, or steering 348° or 168°, the mark is in the right place.
If it was heading east or west, the error is up to about 40 m per knot: 160 m at 4 kn, 400 m at 10 kn, 600 m at 15 kn. On other courses it is less.
A westbound vessel was really SOUTH of its mark; an eastbound vessel was really NORTH of it. Marks are placed as imaged.
Vessels seen by satellite radar with no AIS match, May 2026
Monitoring box WG-4, Western Gulf.  27 unmatched detections on five passes: 15 inside closure SC-2, 1 on the line, 11 outside.
An unmatched mark means an object like a vessel was there without AIS, not that it was fishing. The same vessel may appear on more than one date.
Each mark is about 2 km across on the ground, wider than the likely position error. Radar ghosts and sea clutter are left out.  AIS: Automatic Identification System.
Contains modified Copernicus Sentinel data 2026.  Positions: WGS 84 latitude and longitude.  Farwater Institute, Maritime Analysis.
```

## WG4\_2026-05\_vessel\_detections.xlsx

[Open the file](output/WG4_2026-05_vessel_detections.xlsx) · Excel workbook, 51 KB

**Sheet: Passes**

| WG-4 monitoring box: Sentinel-1 passes and detection counts, May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pass | Sentinel-1 product | Date (UTC) | Start time (UTC) | Wind speed (m/s) | Wind from (°) | Detections | S<br>Split return | F<br>Fixed structure | M<br>Matched to AIS | A<br>Azimuth ambiguity | N<br>New persistent return | C<br>Sea clutter | G<br>Unmatched, possible AIS-gap vessel | D<br>Unmatched vessel | Unmatched share<br>(D+G)/(M+D+G) |
| P1 | S1C\_IW\_GRDH\_1SDV\_20260504T182931\_20260504T182956\_007512\_00F0A3\_7C21 | 2026-05-04 | 18:29 | 5.1 | 215 | 29 | 1 | 3 | 16 | 4 | 0 | 1 | 0 | 4 | 0.2 |
| P2 | S1A\_IW\_GRDH\_1SDV\_20260510T182958\_20260510T183023\_064463\_080E5B\_E40D | 2026-05-10 | 18:29 | 6.4 | 220 | 30 | 0 | 3 | 15 | 3 | 1 | 2 | 1 | 5 | 0.2857 |
| P3 | S1C\_IW\_GRDH\_1SDV\_20260516T182932\_20260516T182957\_007687\_00F5D8\_19BA | 2026-05-16 | 18:29 | 10.8 | 205 | 33 | 0 | 2 | 17 | 2 | 1 | 6 | 0 | 5 | 0.2273 |
| P4 | S1A\_IW\_GRDH\_1SDV\_20260522T182959\_20260522T183024\_064638\_081472\_A3F6 | 2026-05-22 | 18:29 | 4.6 | 225 | 29 | 1 | 3 | 14 | 4 | 1 | 0 | 1 | 5 | 0.3 |
| P5 | S1C\_IW\_GRDH\_1SDV\_20260528T182932\_20260528T182957\_007862\_00FB11\_52CE | 2026-05-28 | 18:29 | 8.9 | 210 | 34 | 0 | 2 | 18 | 3 | 1 | 4 | 1 | 5 | 0.25 |
| May 2026 total |   |   |   |   |   | 155 | 2 | 13 | 80 | 16 | 4 | 13 | 3 | 24 | 0.2523 |
| Proposed change to the fixed structures list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ADD a new structure at 4.2960, -2.3843 (code N). Radar size about 85 x 38 m. Imaged on 10, 16, 22 and 28 May (260510-016, 260516-014, 260522-014, 260528-021), all four positions within 72 m of each other. Not imaged on 4 May. No AIS vessel within 3 km at any of the four imaging times. Suggested … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Counts are detections, not different vessels. The same vessel can be counted on more than one pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AIS clean-up: 4,308 rows received; removed 148 duplicates, 20 default positions (91/181), 2 single-fix jumps over 40 kn (LUCKY ORIOLE 4 May 18:27:29, GULF PLOVER 10 May 18:04:10), and 439 rows from two FPSOs, the metocean buoy and five fishing gear beacons. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Match quality: all 80 matches lie within 74 m of the AIS position after azimuth shift (median 22 m; gate 300 m). One match is dead-reckoned (260516-023, EBRIE GUARD, last fix 1.8 min before imaging); the rest are interpolated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Azimuth shift = -(slant range x radial speed / platform velocity), with radial speed from the AIS track, look direction 77.9° and the incidence angle of the detection. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Persistent no-VH returns near the two FPSOs (about 4.5 km north and south of FX-01, 5.2 km south and north of FX-03) are radar ghosts of the FPSOs and are coded A, not N. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FX-04 is listed as removed, so it was not used as a mask. FX-02 gave no detection on 16 and 28 May, as its list note says can happen. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Unmatched**

| Monitoring box WG-4, May 2026: vessels seen by satellite radar with no AIS match |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 27 unmatched detections on five passes (4, 10, 16, 22 and 28 May 2026, each about 18:30 UTC): 15 inside seasonal closure SC-2, 1 on the line, 11 outside. 22 are high confidence and 5 low. These are detections, not different vessels: the same vessel may appear on more than one date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| POSITION OF A MOVING VESSEL. Radar plots a moving vessel too far north or south. A vessel that was stopped, or steering along the satellite track (348° or 168°), is plotted correctly. For a vessel heading east or west the error is up to about 40 m per knot: 160 m at 4 kn, 400 m at 10 kn, 600 m at … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What "unmatched" means |   | The radar saw an object that looks like a vessel, and no vessel sending AIS was at that place and time. It does not show what the vessel was doing, or that it was fishing. Small boats may not have to carry AIS (Automatic Identification System). |   |   |   |   |   |   |   |   |   |   |   |   |
| Code D |   | Unmatched vessel. No AIS vessel fits. |   |   |   |   |   |   |   |   |   |   |   |   |
| Code G |   | Unmatched, possible AIS-gap vessel. No AIS was received for over 30 minutes from a known vessel of fitting size, and a straight line across that gap puts it within 3 km. The gap may be poor reception. The name is a possibility only, not an identification. |   |   |   |   |   |   |   |   |   |   |   |   |
| Confidence |   | High: clear echo in both radar channels. Low: weak echo, or echo in one channel only; it may not be a vessel. |   |   |   |   |   |   |   |   |   |   |   |   |
| Closure status |   | Position against seasonal closure SC-2 (closed to all fishing vessels, 1 May to 31 July 2026). In: inside. Out: outside. On line: within 1 km of the boundary, too close to call, not counted as In. |   |   |   |   |   |   |   |   |   |   |   |   |
| Length |   | Measured from the radar image. For vessels under 100 m with AIS this month it was mostly within 10 m of the true length. |   |   |   |   |   |   |   |   |   |   |   |   |
| Detection ID | Date (UTC) | Time (UTC) | Latitude (decimal °) | Longitude (decimal °) | Latitude (deg, min) | Longitude (deg, min) | Length (m) | Code and meaning | Confidence | Closure SC-2 status | Possible vessel (code G only) | AIS gap (min) | Distance from its straight-line AIS position (m) | Remark |
| 260504-001 | 2026-05-04 | 18:29 | 3.8041 | -2.503 | 03° 48.24' N | 002° 30.18' W | 41 | D: Unmatched vessel | Low | Out |   |   |   | Weak echo in one of the two radar channels; may not be a vessel. |
| 260504-008 | 2026-05-04 | 18:29 | 3.9035 | -3.0542 | 03° 54.21' N | 003° 03.25' W | 34 | D: Unmatched vessel | High | In |   |   |   |   |
| 260504-012 | 2026-05-04 | 18:29 | 4.0522 | -2.9816 | 04° 03.13' N | 002° 58.89' W | 62 | D: Unmatched vessel | High | In |   |   |   |   |
| 260504-014 | 2026-05-04 | 18:29 | 4.3126 | -2.4581 | 04° 18.76' N | 002° 27.49' W | 88 | D: Unmatched vessel | High | Out |   |   |   |   |
| 260510-003 | 2026-05-10 | 18:30 | 3.9527 | -2.3562 | 03° 57.16' N | 002° 21.37' W | 47 | D: Unmatched vessel | High | Out |   |   |   |   |
| 260510-005 | 2026-05-10 | 18:30 | 3.8773 | -2.9465 | 03° 52.64' N | 002° 56.79' W | 31 | D: Unmatched vessel | Low | In |   |   |   | Echo in only one of the two radar channels; may not be a vessel. |
| 260510-011 | 2026-05-10 | 18:30 | 3.9861 | -3.1042 | 03° 59.17' N | 003° 06.25' W | 65 | G: Unmatched, possible AIS-gap vessel | High | In | Possible: ORIENT PIONEER 606, MMSI 374226100 | 70 | 1010 | No AIS received from ORIENT PIONEER 606 (61 m fishing vessel) between 17:50 and 19:00 UTC. Size fits. Identity not confirmed. |
| 260510-014 | 2026-05-10 | 18:30 | 4.101 | -3.0231 | 04° 06.06' N | 003° 01.39' W | 58 | D: Unmatched vessel | High | In |   |   |   | About 700 m from 260510-015 (115 m), also without AIS. |
| 260510-015 | 2026-05-10 | 18:30 | 4.1053 | -3.0187 | 04° 06.32' N | 003° 01.12' W | 115 | D: Unmatched vessel | High | In |   |   |   | About 700 m from 260510-014 (58 m), also without AIS. Longer than any fishing vessel on AIS in the box in May (84 m). |
| 260510-027 | 2026-05-10 | 18:30 | 4.4014 | -3.1289 | 04° 24.08' N | 003° 07.73' W | 29 | D: Unmatched vessel | High | Out |   |   |   |   |
| 260516-001 | 2026-05-16 | 18:29 | 3.784 | -2.4217 | 03° 47.04' N | 002° 25.30' W | 29 | D: Unmatched vessel | Low | Out |   |   |   | Echo in only one of the two radar channels; may not be a vessel. |
| 260516-008 | 2026-05-16 | 18:29 | 4.0192 | -3.1526 | 04° 01.15' N | 003° 09.15' W | 38 | D: Unmatched vessel | High | In |   |   |   |   |
| 260516-012 | 2026-05-16 | 18:29 | 4.1517 | -2.8935 | 04° 09.10' N | 002° 53.61' W | 66 | D: Unmatched vessel | High | In |   |   |   |   |
| 260516-015 | 2026-05-16 | 18:29 | 4.2862 | -2.6049 | 04° 17.17' N | 002° 36.30' W | 72 | D: Unmatched vessel | High | Out |   |   |   |   |
| 260516-016 | 2026-05-16 | 18:29 | 4.2143 | -2.947 | 04° 12.86' N | 002° 56.82' W | 54 | D: Unmatched vessel | High | On line |   |   |   | Imaged about 630 m inside the northern line of SC-2; too close to call. |
| 260522-005 | 2026-05-22 | 18:30 | 3.9316 | -2.859 | 03° 55.90' N | 002° 51.54' W | 75 | D: Unmatched vessel | High | In |   |   |   | PO 1 SKIFF (14 m fishing boat, MMSI 627310460) was on AIS about 200 m away at 2 kn. Too small to be this vessel; may be working with it. |
| 260522-006 | 2026-05-22 | 18:30 | 3.9682 | -2.992 | 03° 58.09' N | 002° 59.52' W | 45 | D: Unmatched vessel | High | In |   |   |   |   |
| 260522-009 | 2026-05-22 | 18:30 | 4.014 | -2.9177 | 04° 00.84' N | 002° 55.06' W | 57 | D: Unmatched vessel | High | In |   |   |   |   |
| 260522-010 | 2026-05-22 | 18:30 | 4.0848 | -3.0494 | 04° 05.09' N | 003° 02.96' W | 33 | D: Unmatched vessel | Low | In |   |   |   | Weak echo in one of the two radar channels; may not be a vessel. |
| 260522-011 | 2026-05-22 | 18:30 | 4.1419 | -2.8216 | 04° 08.52' N | 002° 49.30' W | 61 | G: Unmatched, possible AIS-gap vessel | High | In | Possible: OCEAN LARK 27, MMSI 620518700 | 100 | 1130 | No AIS received from OCEAN LARK 27 (57 m fishing vessel) between 17:42 and 19:22 UTC. Size fits. Identity not confirmed. |
| 260522-022 | 2026-05-22 | 18:30 | 4.3478 | -3.0574 | 04° 20.87' N | 003° 03.44' W | 36 | D: Unmatched vessel | High | Out |   |   |   |   |
| 260528-005 | 2026-05-28 | 18:29 | 3.7614 | -3.3187 | 03° 45.68' N | 003° 19.12' W | 30 | D: Unmatched vessel | Low | Out |   |   |   | Weak echo in one of the two radar channels; may not be a vessel. |
| 260528-007 | 2026-05-28 | 18:29 | 3.8622 | -3.0238 | 03° 51.73' N | 003° 01.43' W | 40 | D: Unmatched vessel | High | In |   |   |   | Fishing gear beacon NET 17 (MMSI 412890117) was on AIS about 200 m away; NET 18 and NET 21 lay 1.3 km and 2.4 km away. All three inside SC-2. |
| 260528-008 | 2026-05-28 | 18:29 | 3.9905 | -2.4438 | 03° 59.43' N | 002° 26.63' W | 52 | D: Unmatched vessel | High | Out |   |   |   |   |
| 260528-016 | 2026-05-28 | 18:29 | 4.1185 | -2.861 | 04° 07.11' N | 002° 51.66' W | 64 | D: Unmatched vessel | High | In |   |   |   |   |
| 260528-020 | 2026-05-28 | 18:29 | 4.2503 | -2.5283 | 04° 15.02' N | 002° 31.70' W | 64 | G: Unmatched, possible AIS-gap vessel | High | Out | Possible: AFIA STAR, MMSI 627081650 | 83 | 910 | No AIS received from AFIA STAR (55 m fishing vessel) between 17:49 and 19:12 UTC. Size fits. Identity not confirmed. |
| 260528-027 | 2026-05-28 | 18:29 | 4.4186 | -2.7053 | 04° 25.11' N | 002° 42.32' W | 95 | D: Unmatched vessel | High | Out |   |   |   |   |
| Source: Sentinel-1 radar images and merged satellite and shore AIS. Positions are WGS 84. Contains modified Copernicus Sentinel data 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Closure**

| Detections inside seasonal closure SC-2, May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 29 detections: 14 matched to AIS (code M), 13 unmatched (D) and 2 unmatched with a possible AIS-gap vessel (G). 5 of the matched detections are AIS fishing vessels (type 30), from 4 vessels; they are shaded. SC-2 is closed to all fishing vessels from 1 May to 31 July 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M is placed at its AIS position at imaging time. D and G are placed as imaged. For G the vessel is a possibility only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Detection ID | Date (UTC) | Time (UTC) | Latitude (decimal °) | Longitude (decimal °) | Code | Code meaning | Vessel name | MMSI | Flag | AIS type | AIS fishing vessel (type 30) | AIS length (m) | Radar length (m) | Remark |
| 260504-007 | 2026-05-04 | 18:29 | 3.8854 | -3.1008 | M | Matched to AIS | BLUE AZURITE | 374572900 | PA | 70 Cargo | No | 292 | 296 | AIS speed 13.4 kn. |
| 260504-008 | 2026-05-04 | 18:29 | 3.9035 | -3.0542 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 34 |   |
| 260504-010 | 2026-05-04 | 18:29 | 3.9865 | -2.9293 | M | Matched to AIS | OCEAN LARK 27 | 620518700 | KM | 30 Fishing | Yes | 57 | 61 | AIS speed 10.6 kn. Transit speed. |
| 260504-012 | 2026-05-04 | 18:29 | 4.0522 | -2.9816 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 62 |   |
| 260510-005 | 2026-05-10 | 18:30 | 3.8773 | -2.9465 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 31 | Echo in only one of the two radar channels; may not be a vessel. |
| 260510-008 | 2026-05-10 | 18:30 | 3.9133 | -2.9113 | M | Matched to AIS | MONTE OLABERRIZ | 224907140 | ES | 30 Fishing | Yes | 77 | 82 | AIS speed 2.9 kn. |
| 260510-009 | 2026-05-10 | 18:30 | 3.927 | -2.8795 | M | Matched to AIS | CAPE ANSELM | 636026941 | LR | 80 Tanker | No | 333 | 345 | AIS speed 13.2 kn. |
| 260510-010 | 2026-05-10 | 18:30 | 3.9647 | -2.9003 | M | Matched to AIS | CALLA MERCY | 374550800 | PA | 70 Cargo | No | 180 | 181 | AIS speed 12.2 kn. |
| 260510-011 | 2026-05-10 | 18:30 | 3.9861 | -3.1042 | G | Unmatched, possible AIS-gap vessel | Possible: ORIENT PIONEER 606 | Possible: 374226100 | Possible: PA | Possible: 30 Fishing | Possible | Possible: 61 | 65 | See Unmatched sheet. Identity not confirmed. |
| 260510-014 | 2026-05-10 | 18:30 | 4.101 | -3.0231 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 58 | About 700 m from 260510-015 (115 m), also without AIS. |
| 260510-015 | 2026-05-10 | 18:30 | 4.1053 | -3.0187 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 115 | About 700 m from 260510-014 (58 m), also without AIS. Longer than any fishing vessel on AIS in the box in May (84 m). |
| 260516-006 | 2026-05-16 | 18:29 | 3.9921 | -3.119 | M | Matched to AIS | FRISIA DOLLART | 305880470 | AG | 71 Cargo | No | 147 | 159 | AIS speed 16.1 kn. |
| 260516-008 | 2026-05-16 | 18:29 | 4.0192 | -3.1526 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 38 |   |
| 260516-012 | 2026-05-16 | 18:29 | 4.1517 | -2.8935 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 66 |   |
| 260516-013 | 2026-05-16 | 18:29 | 4.1134 | -3.0896 | M | Matched to AIS | LEVANT SPIRIT | 229907460 | MT | 80 Tanker | No | 274 | 300 | AIS speed 13.4 kn. |
| 260522-004 | 2026-05-22 | 18:30 | 3.9439 | -2.7876 | M | Matched to AIS | SEA BOUNTY 5 | 341776200 | KN | 30 Fishing | Yes | 46 | 49 | AIS speed 1.5 kn. |
| 260522-005 | 2026-05-22 | 18:30 | 3.9316 | -2.859 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 75 | PO 1 SKIFF (14 m fishing boat, MMSI 627310460) was on AIS about 200 m away at 2 kn. Too small to be this vessel; may be working with it. |
| 260522-006 | 2026-05-22 | 18:30 | 3.9682 | -2.992 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 45 |   |
| 260522-007 | 2026-05-22 | 18:30 | 3.9825 | -2.9722 | M | Matched to AIS | VALLETTA STAR | 248119730 | MT | 80 Tanker | No | 144 | 138 | AIS speed 14.2 kn. |
| 260522-008 | 2026-05-22 | 18:30 | 4.0222 | -2.8554 | M | Matched to AIS | MONTE OLABERRIZ | 224907140 | ES | 30 Fishing | Yes | 77 | 79 | AIS speed 4.0 kn. |
| 260522-009 | 2026-05-22 | 18:30 | 4.014 | -2.9177 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 57 |   |
| 260522-010 | 2026-05-22 | 18:30 | 4.0848 | -3.0494 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 33 | Weak echo in one of the two radar channels; may not be a vessel. |
| 260522-011 | 2026-05-22 | 18:30 | 4.1419 | -2.8216 | G | Unmatched, possible AIS-gap vessel | Possible: OCEAN LARK 27 | Possible: 620518700 | Possible: KM | Possible: 30 Fishing | Possible | Possible: 57 | 61 | See Unmatched sheet. Identity not confirmed. |
| 260528-007 | 2026-05-28 | 18:29 | 3.8622 | -3.0238 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 40 | Fishing gear beacon NET 17 (MMSI 412890117) was on AIS about 200 m away; NET 18 and NET 21 lay 1.3 km and 2.4 km away. All three inside SC-2. |
| 260528-009 | 2026-05-28 | 18:29 | 3.8626 | -3.2071 | M | Matched to AIS | ORIENT PIONEER 608 | 374231900 | PA | 30 Fishing | Yes | 61 | 72 | AIS speed 3.1 kn. |
| 260528-011 | 2026-05-28 | 18:29 | 3.9924 | -2.7948 | M | Matched to AIS | NORDIC ALDER | 538012277 | MH | 80 Tanker | No | 183 | 187 | AIS speed 12.1 kn. |
| 260528-013 | 2026-05-28 | 18:29 | 3.9589 | -3.1262 | M | Matched to AIS | SERENE VOYAGER | 352004180 | PA | 71 Cargo | No | 222 | 216 | AIS speed 15.1 kn. |
| 260528-014 | 2026-05-28 | 18:29 | 4.0171 | -3.0906 | M | Matched to AIS | NORTHGATE ELM | 636027359 | LR | 70 Cargo | No | 180 | 187 | AIS speed 13.2 kn. |
| 260528-016 | 2026-05-28 | 18:29 | 4.1185 | -2.861 | D | Unmatched vessel | Not known |   |   |   | Not known |   | 64 |   |
| Not listed above: 260516-016 (code D, High) was imaged about 630 m inside the northern line and is reported as On line. Two AIS fishing vessels were inside SC-2 on 22 May with no radar detection: PO 1 SKIFF (14 m) and PECHEUR 51 (15 m); see the AIS only sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: AIS only**

| AIS vessels inside WG-4 at the pass with no radar detection, May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 cases from 6 vessels, all 13 to 17 m long. Boats this small are often missed by this radar mode. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| With no detection to give an imaging time, the time is taken from the timing of the other detections in the same pass at that position. Fixed structures, the metocean buoy and fishing gear beacons are left out. ORIENT PIONEER 606 (10 May), OCEAN LARK 27 (22 May) and AFIA STAR (28 May) were in AIS … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass | Date (UTC) | Imaging time (UTC) | MMSI | Vessel name | Flag | AIS class | AIS type | AIS length (m) | Latitude (decimal °) | Longitude (decimal °) | Speed (kn) | Course (°) | Closure SC-2 status | Remark |
| P1 | 2026-05-04 | 18:29 | 627310118 | OBAA YAA | GH | B | 30 Fishing | 16 | 4.3451 | -2.3273 | 4.6 | 234 | Out |   |
| P1 | 2026-05-04 | 18:29 | 619220051 | PECHEUR 51 | CI | B | 30 Fishing | 15 | 4.3474 | -2.4708 | 5.8 | 75 | Out |   |
| P2 | 2026-05-10 | 18:30 | 627310118 | OBAA YAA | GH | B | 30 Fishing | 16 | 4.1905 | -3.2559 | 3.8 | 335 | Out |   |
| P3 | 2026-05-16 | 18:29 | 619220051 | PECHEUR 51 | CI | B | 30 Fishing | 15 | 4.2468 | -2.7966 | 2.2 | 47 | Out |   |
| P3 | 2026-05-16 | 18:29 | 627310207 | EMELIA II | GH | B | 30 Fishing | 13 | 4.314 | -2.7132 | 4.1 | 30 | Out |   |
| P3 | 2026-05-16 | 18:29 | 627310118 | OBAA YAA | GH | B | 30 Fishing | 16 | 4.3796 | -2.44 | 3.6 | 141 | Out |   |
| P3 | 2026-05-16 | 18:29 | 619220035 | PECHEUR 35 | CI | B | 30 Fishing | 17 | 4.3026 | -3.2053 | 5.1 | 143 | Out |   |
| P4 | 2026-05-22 | 18:30 | 627310460 | PO 1 SKIFF | Not in AIS file | B | 30 Fishing | 14 | 3.933 | -2.8574 | 2.1 | 31 | In | About 200 m from 260522-005 (75 m). Not matched: fails the length test. |
| P4 | 2026-05-22 | 18:30 | 619220051 | PECHEUR 51 | CI | B | 30 Fishing | 15 | 4.1607 | -3.0745 | 3.5 | 256 | In |   |
| P5 | 2026-05-28 | 18:29 | 627310118 | OBAA YAA | GH | B | 30 Fishing | 16 | 4.4066 | -2.4457 | 2.2 | 2 | Out |   |
| P5 | 2026-05-28 | 18:29 | 619220051 | PECHEUR 51 | CI | B | 30 Fishing | 15 | 4.4418 | -3.1051 | 2.8 | 310 | Out |   |
| P5 | 2026-05-28 | 18:29 | 627310044 | ADOM NE FIE | GH | B | 30 Fishing | 14 | 4.465 | -3.1951 | 4 | 204 | Out |   |

**Sheet: All detections**

| WG-4: every detector row with its code, May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| matched\_name\_or\_source: M = AIS vessel; G = possible vessel; F = structure; S = stronger detection kept; A = source of the ghost; N = proposed new structure.   match\_distance\_m: M = to the AIS position after azimuth shift; G = to the straight-line AIS position; F = to the listed position; S = to … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| det\_id | pass\_id | az\_time\_utc | lat | lon | inc\_deg | subswath | slant\_range\_km | length\_m | width\_m | orient\_deg | vv\_peak\_db | vv\_snr\_db | vh\_snr\_db | n\_pixels | code |
| 260504-001 | P1 | 2026-05-04T18:29:37.670Z | 3.8041 | -2.503 | 39.14 | IW2 | 874.7 | 41 | 12 | 57 | -1.1 | 15.3 | 5.1 | 5 | D |
| 260504-002 | P1 | 2026-05-04T18:29:38.416Z | 3.8178 | -2.6571 | 38.15 | IW2 | 864.5 | 195 | 36 | 142 | 11.8 | 26.8 | 19.4 | 61 | M |
| 260504-003 | P1 | 2026-05-04T18:29:38.588Z | 3.7502 | -3.021 | 35.57 | IW1 | 839.9 | 56 | 12 | 69 | 5.6 | 20.2 | 13.7 | 5 | M |
| 260504-004 | P1 | 2026-05-04T18:29:38.901Z | 3.8345 | -2.721 | 37.75 | IW2 | 860.5 | 168 | 72 | 83 | -2.4 | 12.8 |   | 114 | A |
| 260504-005 | P1 | 2026-05-04T18:29:39.552Z | 3.8737 | -2.7286 | 37.75 | IW2 | 860.5 | 58 | 36 | 85 | 13.1 | 28.6 | 12 | 21 | S |
| 260504-006 | P1 | 2026-05-04T18:29:39.563Z | 3.8742 | -2.7297 | 37.75 | IW2 | 860.5 | 251 | 65 | 74 | 19.1 | 34.3 | 27.2 | 186 | M |
| 260504-007 | P1 | 2026-05-04T18:29:41.075Z | 3.8891 | -3.1016 | 35.21 | IW1 | 836.6 | 296 | 58 | 93 | 17.8 | 32.4 | 27.8 | 181 | M |
| 260504-008 | P1 | 2026-05-04T18:29:41.141Z | 3.9035 | -3.0542 | 35.57 | IW1 | 839.8 | 34 | 12 | 136 | 5.3 | 20.3 | 14.9 | 4 | D |
| 260504-009 | P1 | 2026-05-04T18:29:41.928Z | 4.0486 | -2.6096 | 38.79 | IW2 | 871 | 54 | 12 | 26 | 6.7 | 23.2 | 15.6 | 5 | M |
| 260504-010 | P1 | 2026-05-04T18:29:42.088Z | 3.9897 | -2.9297 | 36.56 | IW2 | 849 | 61 | 13 | 68 | 7.5 | 22.6 | 17.7 | 6 | M |
| 260504-011 | P1 | 2026-05-04T18:29:43.148Z | 4.13 | -2.5874 | 39.05 | IW2 | 873.7 | 26 | 20 | 86 | -8.5 | 7.8 |   | 4 | C |
| 260504-012 | P1 | 2026-05-04T18:29:43.261Z | 4.0522 | -2.9816 | 36.29 | IW1 | 846.5 | 62 | 15 | 31 | 9.2 | 24.5 | 16.6 | 8 | D |
| 260504-013 | P1 | 2026-05-04T18:29:45.580Z | 4.1253 | -3.3184 | 34.03 | IW1 | 826.4 | 48 | 12 | 145 | 3.9 | 18.1 | 11.1 | 4 | M |
| 260504-014 | P1 | 2026-05-04T18:29:45.613Z | 4.3126 | -2.4581 | 40.13 | IW2 | 885.4 | 88 | 16 | 99 | 11 | 27.8 | 19.1 | 11 | D |
| 260504-015 | P1 | 2026-05-04T18:29:45.937Z | 4.2436 | -2.873 | 37.32 | IW2 | 856.2 | 175 | 40 | 36 | 14.4 | 29.6 | 22.9 | 72 | M |
| 260504-016 | P1 | 2026-05-04T18:29:47.097Z | 4.4527 | -2.2405 | 41.67 | IW2 | 903 | 247 | 34 | 154 | 15.8 | 32.5 | 25.3 | 80 | M |
| 260504-017 | P1 | 2026-05-04T18:29:47.400Z | 4.4268 | -2.4487 | 40.34 | IW2 | 887.7 | 47 | 12 | 54 | 6.2 | 22.2 | 14 | 6 | M |
| 260504-018 | P1 | 2026-05-04T18:29:47.525Z | 4.286 | -3.1393 | 35.55 | IW1 | 839.6 | 219 | 35 | 85 | 14.5 | 29.6 | 23.4 | 71 | M |
| 260504-019 | P1 | 2026-05-04T18:29:47.813Z | 4.3625 | -2.868 | 37.52 | IW2 | 858.2 | 73 | 12 | 81 | 7.2 | 22.2 | 14.8 | 7 | M |
| 260504-020 | P1 | 2026-05-04T18:29:47.973Z | 4.3567 | -2.9417 | 37.01 | IW2 | 853.3 | 71 | 25 | 60 | 8.4 | 22.8 | 18.2 | 16 | M |
| 260504-021 | P1 | 2026-05-04T18:29:48.559Z | 4.3938 | -2.9402 | 37.08 | IW2 | 853.9 | 81 | 21 | 90 | 11.4 | 25.5 | 20.5 | 15 | M |
| 260504-022 | P1 | 2026-05-04T18:29:48.586Z | 4.3386 | -3.2044 | 35.17 | IW1 | 836.2 | 208 | 73 | 30 | 2.9 | 17.8 |   | 132 | A |
| 260504-023 | P1 | 2026-05-04T18:29:49.036Z | 4.4234 | -2.9422 | 37.11 | IW2 | 854.2 | 86 | 22 | 138 | 9.1 | 24.4 | 17.5 | 17 | M |
| 260504-024 | P1 | 2026-05-04T18:29:49.074Z | 4.4322 | -2.9122 | 37.32 | IW2 | 856.3 | 302 | 70 | 24 | 23.6 | 39.2 | 32.2 | 222 | F |
| 260504-025 | P1 | 2026-05-04T18:29:49.287Z | 4.448 | -2.9009 | 37.42 | IW2 | 857.2 | 24 | 18 | 40 | 0.3 | 15.2 | 8 | 4 | F |
| 260504-026 | P1 | 2026-05-04T18:29:49.366Z | 4.3855 | -3.2146 | 35.17 | IW1 | 836.2 | 337 | 64 | 32 | 22.5 | 37.3 | 32.2 | 216 | F |
| 260504-027 | P1 | 2026-05-04T18:29:49.609Z | 4.4195 | -3.1275 | 35.83 | IW1 | 842.2 | 187 | 48 | 155 | -2.8 | 11.8 |   | 74 | A |
| 260504-028 | P1 | 2026-05-04T18:29:49.740Z | 4.4722 | -2.921 | 37.32 | IW2 | 856.2 | 182 | 69 | 36 | 0.7 | 16.7 |   | 102 | A |
| 260504-029 | P1 | 2026-05-04T18:29:50.387Z | 4.4661 | -3.1376 | 35.83 | IW1 | 842.1 | 280 | 48 | 159 | 19.8 | 35.1 | 28.4 | 116 | M |
| 260510-001 | P2 | 2026-05-10T18:30:04.128Z | 3.725 | -2.7121 | 37.65 | IW2 | 859.5 | 41 | 12 | 55 | 6.9 | 21.5 | 14.1 | 4 | M |
| 260510-002 | P2 | 2026-05-10T18:30:06.428Z | 3.877 | -2.6771 | 38.1 | IW2 | 864 | 112 | 23 | 105 | 13.3 | 28.7 | 20.1 | 25 | M |
| 260510-003 | P2 | 2026-05-10T18:30:06.532Z | 3.9527 | -2.3562 | 40.29 | IW2 | 887.1 | 47 | 12 | 15 | 6.3 | 21.3 | 15.1 | 5 | D |
| 260510-004 | P2 | 2026-05-10T18:30:07.187Z | 3.8833 | -2.8693 | 36.82 | IW2 | 851.4 | 241 | 91 | 97 | 0.6 | 14.5 |   | 193 | A |
| 260510-005 | P2 | 2026-05-10T18:30:07.356Z | 3.8773 | -2.9465 | 36.28 | IW1 | 846.3 | 31 | 12 | 143 | 0.1 | 13.9 |   | 4 | D |
| 260510-006 | P2 | 2026-05-10T18:30:07.463Z | 3.8175 | -3.2555 | 34.01 | IW1 | 826.2 | 63 | 12 | 87 | 7.4 | 20.4 | 14.8 | 6 | M |
| 260510-007 | P2 | 2026-05-10T18:30:07.596Z | 4.012 | -2.3906 | 40.15 | IW2 | 885.6 | 172 | 37 | 30 | 16.5 | 31.6 | 23 | 54 | M |
| 260510-008 | P2 | 2026-05-10T18:30:07.799Z | 3.9127 | -2.9112 | 36.57 | IW2 | 849.1 | 82 | 16 | 20 | 9 | 23.7 | 17.5 | 12 | M |
| 260510-009 | P2 | 2026-05-10T18:30:07.854Z | 3.9233 | -2.8782 | 36.82 | IW2 | 851.4 | 345 | 76 | 98 | 20.1 | 35 | 27.2 | 252 | M |
| 260510-010 | P2 | 2026-05-10T18:30:08.647Z | 3.9682 | -2.9009 | 36.73 | IW2 | 850.5 | 181 | 42 | 107 | 16.7 | 31.4 | 25.5 | 60 | M |
| 260510-011 | P2 | 2026-05-10T18:30:09.629Z | 3.9861 | -3.1042 | 35.34 | IW1 | 837.8 | 65 | 12 | 69 | 8.9 | 23 | 18 | 6 | G |
| 260510-012 | P2 | 2026-05-10T18:30:10.136Z | 4.0821 | -2.8063 | 37.53 | IW2 | 858.3 | 27 | 12 | 79 | -6.1 | 8.7 |   | 4 | C |
| 260510-013 | P2 | 2026-05-10T18:30:10.619Z | 4.1665 | -2.5553 | 39.31 | IW2 | 876.5 | 16 | 15 | 63 | -7.2 | 7.8 |   | 4 | C |
| 260510-014 | P2 | 2026-05-10T18:30:11.179Z | 4.101 | -3.0231 | 36.08 | IW1 | 844.5 | 58 | 12 | 37 | 7.4 | 21.1 | 14.2 | 7 | D |
| 260510-015 | P2 | 2026-05-10T18:30:11.234Z | 4.1053 | -3.0187 | 36.12 | IW1 | 844.8 | 115 | 27 | 46 | 12.5 | 26.1 | 19.8 | 31 | D |
| 260510-016 | P2 | 2026-05-10T18:30:12.100Z | 4.2962 | -2.3846 | 40.57 | IW2 | 890.3 | 82 | 38 | 67 | 14.9 | 29.3 | 18 | 33 | N |
| 260510-017 | P2 | 2026-05-10T18:30:12.275Z | 4.2513 | -2.6441 | 38.85 | IW2 | 871.6 | 172 | 33 | 95 | 17.7 | 32.3 | 25.6 | 59 | M |
| 260510-018 | P2 | 2026-05-10T18:30:12.476Z | 4.3522 | -2.234 | 41.58 | IW2 | 901.9 | 151 | 25 | 83 | 12.6 | 29.3 | 20.3 | 35 | M |
| 260510-019 | P2 | 2026-05-10T18:30:13.642Z | 4.1873 | -3.3403 | 33.97 | IW1 | 825.9 | 56 | 12 | 53 | 8.6 | 21.1 | 15.3 | 6 | M |
| 260510-020 | P2 | 2026-05-10T18:30:14.209Z | 4.3075 | -2.9475 | 36.9 | IW2 | 852.2 | 189 | 33 | 94 | 16.2 | 30.1 | 22.4 | 57 | M |
| 260510-021 | P2 | 2026-05-10T18:30:14.507Z | 4.3879 | -2.6612 | 38.92 | IW2 | 872.5 | 56 | 13 | 66 | 6.9 | 21.5 | 13.1 | 6 | M |
| 260510-022 | P2 | 2026-05-10T18:30:14.814Z | 4.3081 | -3.1211 | 35.71 | IW1 | 841.1 | 41 | 12 | 119 | 6.6 | 20.6 | 14.1 | 4 | M |
| 260510-023 | P2 | 2026-05-10T18:30:15.303Z | 4.3769 | -2.944 | 37.03 | IW2 | 853.4 | 55 | 12 | 38 | 5.5 | 19.2 | 12.5 | 6 | M |
| 260510-024 | P2 | 2026-05-10T18:30:15.407Z | 4.3922 | -2.9036 | 37.32 | IW2 | 856.3 | 220 | 82 | 21 | 2.1 | 16.4 |   | 179 | A |
| 260510-025 | P2 | 2026-05-10T18:30:16.072Z | 4.432 | -2.9124 | 37.32 | IW2 | 856.2 | 306 | 71 | 23 | 22.9 | 38.2 | 31.2 | 238 | F |
| 260510-026 | P2 | 2026-05-10T18:30:16.286Z | 4.448 | -2.901 | 37.42 | IW2 | 857.2 | 24 | 18 | 40 | 1.3 | 16.6 | 8 | 4 | F |
| 260510-027 | P2 | 2026-05-10T18:30:16.326Z | 4.4014 | -3.1289 | 35.79 | IW1 | 841.8 | 29 | 12 | 77 | 4.7 | 18.3 | 11.4 | 4 | D |
| 260510-028 | P2 | 2026-05-10T18:30:16.368Z | 4.3857 | -3.2144 | 35.17 | IW1 | 836.2 | 318 | 65 | 30 | 22.6 | 35.6 | 31.2 | 208 | F |

… (98 more rows and more columns in the original file)
