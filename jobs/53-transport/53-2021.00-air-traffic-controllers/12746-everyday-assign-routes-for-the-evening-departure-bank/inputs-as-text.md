# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ATCSCC\_advisories\_17SEP2026.txt

[Open the file](inputs/ATCSCC_advisories_17SEP2026.txt) · text, 3 KB

```
ATCSCC ADVISORIES RECEIVED - MHC OCC AIR TRAFFIC DESK
FILTER: ZOB ZID ZNY ZBW ZDC ZTL / PIT DEPARTURES
PRINTED 17 SEP 2026 1752Z
==============================================================

ATCSCC ADVZY 061 DCC 09/17/2026 OPERATIONS PLAN
EVENT TIME: 17/1715 - 18/0400

TERMINAL CONSTRAINTS:
  ORD/MDW - SHRA EARLY, VFR AFTER 2200Z
  ATL     - TSTMS AFTER 0100Z POSSIBLE
  N90/EWR - VOLUME, RWY 11/29 CLOSED
  BOS     - VOLUME, ARRIVAL FIX BALANCING
EN ROUTE CONSTRAINTS:
  ZOB/ZID - CONVECTION, LINE MOVG E 25-30KT
  ZDC     - TSTMS S CENTRAL VA / N CENTRAL NC
  ZJX     - ISOLD TSTMS COASTAL GA/SC, DISSIPATING
PLANNED INITIATIVES:
  ORD/MSP ROUTE STRUCTURE, RQD, AFTER 2300Z
  EWR ROUTE STRUCTURE, RQD, AFTER 2200Z
  ZID GAP ROUTES, NO STRUCTURE PLANNED. USERS FILE AS ABLE.
  NO GROUND DELAY PROGRAMS OR AFP EXPECTED FOR PIT DEPARTURES.
NEXT PLANNING WEBINAR: 1915Z
17/1718

--------------------------------------------------------------

ATCSCC ADVZY 066 DCC 09/17/2026 ROUTE RQD
NAME: ZOB_LAKES_WEST
CONSTRAINED AREA: ZOB, ZID
REASON: WEATHER / THUNDERSTORMS
INCLUDE TRAFFIC: KPIT KCLE KCAK DEPARTURES TO KORD KMDW KMKE KMSP
VALID: ETD 172300 TO 180400
FACILITIES INCLUDED: ZOB ZAU ZMP
PROBABILITY OF EXTENSION: MEDIUM
REMARKS: USERS FILE VIA DJB SVM PMM.
  PIT DEPARTURES TO KMSP CONTINUE PMM BAE ODI.
ASSOCIATED RESTRICTIONS: 20 MIT DJB
ROUTES:
ORIG   DEST       ROUTE
----   ----       -----
PIT    ORD MDW    EWC DJB SVM PMM
PIT    MSP        EWC DJB SVM PMM BAE ODI
CLE    ORD MDW    DJB SVM PMM
TMI ID: RRDCC066
17/1726

--------------------------------------------------------------

ATCSCC ADVZY 068 DCC 09/17/2026 ROUTE RQD
NAME: EWR_WEST_NORTHGATE
CONSTRAINED AREA: ZNY
REASON: VOLUME / RUNWAY CONSTRUCTION
INCLUDE TRAFFIC: KPIT KCLE KCMH DEPARTURES TO KEWR
VALID: ETD 172200 TO 180300
FACILITIES INCLUDED: ZOB ZNY
PROBABILITY OF EXTENSION: LOW
REMARKS: RAV ETX AND PTW ARRIVALS NOT AVAILABLE TO EWR.
ASSOCIATED RESTRICTIONS: 15 MIT LVZ
ROUTES:
ORIG   DEST       ROUTE
----   ----       -----
PIT    EWR        PSB FQM LVZ
CLE    EWR        SLT FQM LVZ
TMI ID: RRDCC068
17/1731

--------------------------------------------------------------

ATCSCC ADVZY 069 DCC 09/17/2026 ROUTE RMD
NAME: BOS_SOUTH_ARRIVAL
CONSTRAINED AREA: ZBW
REASON: VOLUME
INCLUDE TRAFFIC: KPIT KBWI KIAD DEPARTURES TO KBOS
VALID: ETD 180000 TO 180300
FACILITIES INCLUDED: ZOB ZNY ZBW
PROBABILITY OF EXTENSION: LOW
REMARKS: RECOMMENDED TO BALANCE BOS ARRIVAL FIXES. GDM ARRIVALS
  SATURATED 0130Z-0300Z.
ROUTES:
ORIG   DEST       ROUTE
----   ----       -----
PIT    BOS        PSB LVZ HUO PVD
TMI ID: RRDCC069
17/1738

--------------------------------------------------------------

ATCSCC ADVZY 071 DCC 09/17/2026 ROUTE FYI
NAME: FLORIDA_TO_NE_3
REASON: VOLUME
INCLUDE TRAFFIC: KMCO KTPA KJAX DEPARTURES TO ZNY ZBW
VALID: ETD 172000 TO 180200
REMARKS: NORTHBOUND TRAFFIC ONLY. NO EFFECT ON SOUTHBOUND FLOWS.
17/1744

END OF PRINT
```

## FPS\_candidate\_routes\_260917-0418.xlsx

[Open the file](inputs/FPS_candidate_routes_260917-0418.xlsx) · Excel workbook, 22 KB

**Sheet: Route summary**

| Flight planning system - candidate route run, PIT evening bank 17 Sep 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run FPS-260917-0418, 1748Z. Winds: 17/12Z model, valid 18/0000Z. Route database cycle 2609 (03 Sep - 01 Oct 2026). |   |   |   |   |   |   |   |   |   |   |   |
| Trip burn and ETE are takeoff to landing at the cruise level shown. Wind component: minus = headwind. |   |   |   |   |   |   |   |   |   |   |   |
| Route ID | Flight | Dest | Type | Route | Nav class | Cruise level | Distance (NM) | Avg wind comp (kt) | ETE (h:mm) | ETE (min) | Trip burn (lb) |
| MHC611-1 | MHC611 | KORD | B752 | KPIT EWC DJB GIJ KORD | RNAV | FL360 | 375 | -71 | 1:05 | 65 | 10770 |
| MHC611-2 | MHC611 | KORD | B752 | KPIT EWC DJB CRL LFD GIJ KORD | RNAV | FL360 | 387 | -70 | 1:07 | 67 | 11000 |
| MHC611-3 | MHC611 | KORD | B752 | KPIT EWC DJB SVM PMM KORD | RNAV | FL360 | 401 | -69 | 1:09 | 69 | 11250 |
| MHC611-4 | MHC611 | KORD | B752 | KPIT AIR APE VHP BVT KORD | RNAV | FL360 | 444 | -48 | 1:12 | 72 | 11630 |
| MHC635-1 | MHC635 | KSTL | B738 | KPIT AIR APE VHP KSTL | RNAV | FL360 | 493 | -67 | 1:25 | 85 | 9240 |
| MHC635-2 | MHC635 | KSTL | B738 | KPIT AIR HNN CVG ENL KSTL | RNAV | FL360 | 531 | -54 | 1:28 | 88 | 9530 |
| MHC635-3 | MHC635 | KSTL | B738 | KPIT HVQ VXV BNA PXV KSTL | RNAV | FL360 | 714 | -34 | 1:51 | 111 | 11510 |
| MHC902-1 | MHC902 | KSYR | AT76 | KPIT PSB FQM ULW KSYR | RNAV | FL190 | 286 | 36 | 1:01 | 61 | 1890 |
| MHC902-2 | MHC902 | KSYR | AT76 | KPIT SLT KSYR | RNAV | FL190 | 247 | 43 | 0:52 | 52 | 1650 |
| MHC902-3 | MHC902 | KSYR | AT76 | KPIT JHW GEE KSYR | RNAV | FL190 | 260 | 42 | 0:55 | 55 | 1720 |
| MHC623-1 | MHC623 | KMSP | B738 | KPIT EWC DJB GIJ BAE ODI KMSP | RNAV | FL360 | 664 | -57 | 1:49 | 109 | 11400 |
| MHC623-2 | MHC623 | KMSP | B738 | KPIT EWC DJB SVM PMM BAE ODI KMSP | RNAV | FL360 | 662 | -59 | 1:49 | 109 | 11410 |
| MHC623-3 | MHC623 | KMSP | B738 | KPIT CXR ECK MKG GRB KMSP | RNAV | FL360 | 687 | -55 | 1:52 | 112 | 11660 |
| MHC914-1 | MHC914 | KORF | AT76 | KPIT ESL GVE KORF | RNAV | FL190 | 293 | 10 | 1:07 | 67 | 2070 |
| MHC914-2 | MHC914 | KORF | AT76 | KPIT ESL LDN PXT KORF | RNAV | FL190 | 313 | 11 | 1:12 | 72 | 2190 |
| MHC914-3 | MHC914 | KORF | AT76 | KPIT JST EMI SBY KORF | RNAV | FL190 | 354 | 12 | 1:20 | 80 | 2420 |
| MHC702-1 | MHC702 | KATL | B752 | KPIT HVQ VXV KATL | RNAV | FL360 | 463 | -37 | 1:13 | 73 | 11730 |
| MHC702-2 | MHC702 | KATL | B752 | KPIT AIR HNN VXV KATL | RNAV | FL360 | 464 | -38 | 1:14 | 74 | 11770 |
| MHC702-3 | MHC702 | KATL | B752 | KPIT EKN PSK SPA KATL | RNAV | FL360 | 495 | -32 | 1:17 | 77 | 12150 |
| MHC714-1 | MHC714 | KCLT | B738 | KPIT BKW KCLT | RNAV | FL360 | 322 | -25 | 0:53 | 53 | 6400 |
| MHC714-2 | MHC714 | KCLT | B738 | KPIT MGW EKN PSK KCLT | CONV | FL360 | 325 | -22 | 0:53 | 53 | 6410 |
| MHC714-3 | MHC714 | KCLT | B738 | KPIT MGW EKN MOL GSO KCLT | CONV | FL360 | 364 | -18 | 0:58 | 58 | 6860 |
| MHC728-1 | MHC728 | KMCO | B752 | KPIT BKW CAE SAV CRG KMCO | RNAV | FL360 | 731 | -20 | 1:47 | 107 | 15900 |
| MHC728-2 | MHC728 | KMCO | B752 | KPIT EKN PSK CAE CRG KMCO | RNAV | FL360 | 729 | -19 | 1:47 | 107 | 15860 |
| MHC728-3 | MHC728 | KMCO | B752 | KPIT HVQ HMV ODF CRG KMCO | RNAV | FL360 | 773 | -20 | 1:53 | 113 | 16630 |
| MHC641-1 | MHC641 | KMEM | B752 | KPIT AIR HNN BWG KMEM | RNAV | FL360 | 576 | -50 | 1:32 | 92 | 14010 |
| MHC641-2 | MHC641 | KMEM | B752 | KPIT AIR HNN CVG PXV KMEM | RNAV | FL360 | 620 | -50 | 1:38 | 98 | 14850 |
| MHC641-3 | MHC641 | KMEM | B752 | KPIT HVQ VXV MSL KMEM | RNAV | FL360 | 640 | -42 | 1:39 | 99 | 14950 |
| MHC647-1 | MHC647 | KDFW | B738 | KPIT AIR HNN BWG LIT KDFW | RNAV | FL360 | 946 | -47 | 2:28 | 148 | 14860 |
| MHC647-2 | MHC647 | KDFW | B738 | KPIT AIR HNN CVG PXV LIT KDFW | RNAV | FL360 | 971 | -48 | 2:33 | 153 | 15260 |
| MHC647-3 | MHC647 | KDFW | B738 | KPIT HVQ VXV MSL SQS KDFW | RNAV | FL360 | 1015 | -41 | 2:37 | 157 | 15590 |
| MHC647-4 | MHC647 | KDFW | B738 | KPIT BKW HMV ODF MEI KDFW | RNAV | FL360 | 1108 | -36 | 2:48 | 168 | 16620 |
| MHC803-1 | MHC803 | KEWR | B738 | KPIT JST RAV ETX KEWR | RNAV | FL370 | 280 | 76 | 0:39 | 39 | 5200 |
| MHC803-2 | MHC803 | KEWR | B738 | KPIT PSB FQM LVZ KEWR | RNAV | FL370 | 292 | 78 | 0:40 | 40 | 5320 |
| MHC803-3 | MHC803 | KEWR | B738 | KPIT JST EMI PTW KEWR | RNAV | FL370 | 313 | 65 | 0:44 | 44 | 5600 |
| MHC815-1 | MHC815 | KBOS | B752 | KPIT PSB LVZ HUO PVD KBOS | RNAV | FL370 | 449 | 86 | 0:56 | 56 | 9660 |
| MHC815-2 | MHC815 | KBOS | B752 | KPIT SLT HNK ALB GDM KBOS | RNAV | FL370 | 449 | 90 | 0:56 | 56 | 9610 |
| MHC815-3 | MHC815 | KBOS | B752 | KPIT JHW SYR ALB GDM KBOS | RNAV | FL370 | 490 | 85 | 1:01 | 61 | 10250 |

**Sheet: Nav log**

| Nav log by candidate route |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Elapsed time is from takeoff (ETOT). Positions are WGS-84 decimal degrees, west negative. True track at start of leg. |   |   |   |   |   |   |   |   |   |   |
| Route ID | Seq | Fix | Lat | Lon | Leg (NM) | Cum dist (NM) | True track | Wind comp (kt) | Elapsed (min) | Elapsed (h:mm) |
| MHC611-1 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC611-1 | 2 | EWC | 40.8253 | -80.2117 | 20 | 20 | 3 | 32 | 7 | 0:07 |
| MHC611-1 | 3 | DJB | 41.3581 | -82.1619 | 94 | 114 | 290 | -67 | 21 | 0:21 |
| MHC611-1 | 4 | GIJ | 41.7686 | -86.3183 | 189 | 303 | 279 | -82 | 51 | 0:51 |
| MHC611-1 | 5 | KORD | 41.9786 | -87.9048 | 72 | 375 | 281 | -79 | 65 | 1:05 |
| MHC611-2 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC611-2 | 2 | EWC | 40.8253 | -80.2117 | 20 | 20 | 3 | 32 | 7 | 0:07 |
| MHC611-2 | 3 | DJB | 41.3581 | -82.1619 | 94 | 114 | 290 | -67 | 21 | 0:21 |
| MHC611-2 | 4 | CRL | 42.048 | -83.4577 | 71 | 185 | 306 | -53 | 32 | 0:32 |
| MHC611-2 | 5 | LFD | 42.0625 | -84.765 | 58 | 243 | 271 | -91 | 41 | 0:41 |
| MHC611-2 | 6 | GIJ | 41.7686 | -86.3183 | 72 | 315 | 256 | -96 | 53 | 0:53 |
| MHC611-2 | 7 | KORD | 41.9786 | -87.9048 | 72 | 387 | 281 | -79 | 67 | 1:07 |
| MHC611-3 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC611-3 | 2 | EWC | 40.8253 | -80.2117 | 20 | 20 | 3 | 32 | 7 | 0:07 |
| MHC611-3 | 3 | DJB | 41.3581 | -82.1619 | 94 | 114 | 290 | -67 | 21 | 0:21 |
| MHC611-3 | 4 | SVM | 42.4088 | -83.5942 | 90 | 204 | 315 | -41 | 34 | 0:34 |
| MHC611-3 | 5 | PMM | 42.4658 | -86.1056 | 112 | 316 | 273 | -91 | 52 | 0:52 |
| MHC611-3 | 6 | KORD | 41.9786 | -87.9048 | 85 | 401 | 251 | -98 | 69 | 1:09 |
| MHC611-4 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC611-4 | 2 | AIR | 40.0171 | -80.8173 | 39 | 39 | 224 | -69 | 10 | 0:10 |
| MHC611-4 | 3 | APE | 40.1511 | -82.5883 | 82 | 121 | 276 | -67 | 23 | 0:23 |
| MHC611-4 | 4 | VHP | 39.8147 | -86.3675 | 175 | 296 | 265 | -71 | 50 | 0:50 |
| MHC611-4 | 5 | BVT | 40.5561 | -87.0693 | 55 | 351 | 324 | -15 | 57 | 0:57 |
| MHC611-4 | 6 | KORD | 41.9786 | -87.9048 | 93 | 444 | 336 | 3 | 72 | 1:12 |
| MHC635-1 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC635-1 | 2 | AIR | 40.0171 | -80.8173 | 39 | 39 | 224 | -69 | 10 | 0:10 |
| MHC635-1 | 3 | APE | 40.1511 | -82.5883 | 82 | 121 | 276 | -67 | 23 | 0:23 |
| MHC635-1 | 4 | VHP | 39.8147 | -86.3675 | 175 | 296 | 265 | -71 | 51 | 0:51 |
| MHC635-1 | 5 | KSTL | 38.7487 | -90.37 | 197 | 493 | 252 | -64 | 85 | 1:25 |
| MHC635-2 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC635-2 | 2 | AIR | 40.0171 | -80.8173 | 39 | 39 | 224 | -69 | 10 | 0:10 |
| MHC635-2 | 3 | HNN | 38.7542 | -82.0261 | 94 | 133 | 217 | -55 | 25 | 0:25 |
| MHC635-2 | 4 | CVG | 39.016 | -84.7033 | 126 | 259 | 278 | -53 | 44 | 0:44 |
| MHC635-2 | 5 | ENL | 38.42 | -89.1589 | 212 | 471 | 262 | -56 | 76 | 1:16 |
| MHC635-2 | 6 | KSTL | 38.7487 | -90.37 | 60 | 531 | 289 | -38 | 88 | 1:28 |
| MHC635-3 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC635-3 | 2 | HVQ | 38.3498 | -81.7699 | 147 | 147 | 210 | -50 | 26 | 0:26 |
| MHC635-3 | 3 | VXV | 35.9048 | -83.8947 | 178 | 325 | 215 | -39 | 53 | 0:53 |
| MHC635-3 | 4 | BNA | 36.137 | -86.6848 | 137 | 462 | 277 | -38 | 73 | 1:13 |
| MHC635-3 | 5 | PXV | 37.9283 | -87.7624 | 119 | 581 | 335 | 0 | 88 | 1:28 |
| MHC635-3 | 6 | KSTL | 38.7487 | -90.37 | 133 | 714 | 293 | -35 | 111 | 1:51 |
| MHC902-1 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC902-1 | 2 | PSB | 40.9163 | -77.9927 | 105 | 105 | 75 | 41 | 23 | 0:23 |
| MHC902-1 | 3 | FQM | 41.3386 | -76.7746 | 61 | 166 | 65 | 44 | 35 | 0:35 |
| MHC902-1 | 4 | ULW | 42.0964 | -77.025 | 47 | 213 | 346 | 5 | 45 | 0:45 |
| MHC902-1 | 5 | KSYR | 43.1112 | -76.1063 | 73 | 286 | 33 | 40 | 61 | 1:01 |
| MHC902-2 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC902-2 | 2 | SLT | 41.5128 | -77.97 | 120 | 120 | 58 | 43 | 26 | 0:26 |
| MHC902-2 | 3 | KSYR | 43.1112 | -76.1063 | 127 | 247 | 40 | 43 | 52 | 0:52 |
| MHC902-3 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC902-3 | 2 | JHW | 42.1886 | -79.1213 | 113 | 113 | 26 | 33 | 25 | 0:25 |
| MHC902-3 | 3 | GEE | 42.8345 | -77.7327 | 73 | 186 | 57 | 49 | 39 | 0:39 |
| MHC902-3 | 4 | KSYR | 43.1112 | -76.1063 | 74 | 260 | 76 | 50 | 55 | 0:55 |
| MHC623-1 | 1 | KPIT | 40.4915 | -80.2329 |   | 0 |   |   | 0 | 0:00 |
| MHC623-1 | 2 | EWC | 40.8253 | -80.2117 | 20 | 20 | 3 | 32 | 7 | 0:07 |
| MHC623-1 | 3 | DJB | 41.3581 | -82.1619 | 94 | 114 | 290 | -67 | 22 | 0:22 |
| MHC623-1 | 4 | GIJ | 41.7686 | -86.3183 | 189 | 303 | 279 | -82 | 52 | 0:52 |

… (151 more rows in the original file)

## MET\_convective\_outlook\_26-260-B.geojson

[Open the file](inputs/MET_convective_outlook_26-260-B.geojson) · map data, 7 KB

```
{
 "type": "FeatureCollection",
 "name": "MHC MET convective outlook 26-260-B",
 "issued": "2026-09-17T17:40:00Z",
 "features": [
  {
   "type": "Feature",
   "properties": {
    "area": "A",
    "valid": "2026-09-18T00:00:00Z",
    "coverage": "HIGH",
    "tops_fl": 450
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-84.6, 41.38],
      [-83.7, 41.3],
      [-84.2, 40.6],
      [-85.2, 39.5],
      [-86.3, 39.45],
      [-85.4, 40.6],
      [-84.6, 41.38]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "B",
    "valid": "2026-09-18T00:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 410
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-87.3, 37.95],
      [-86.3, 37.95],
      [-86.7, 37.0],
      [-87.2, 36.2],
      [-88.3, 36.2],
      [-87.8, 37.0],
      [-87.3, 37.95]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "C",
    "valid": "2026-09-18T00:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 360
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-78.9, 38.0],
      [-77.8, 38.1],
      [-77.4, 37.2],
      [-78.2, 36.4],
      [-79.5, 36.4],
      [-79.5, 37.2],
      [-78.9, 38.0]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "D",
    "valid": "2026-09-18T00:00:00Z",
    "coverage": "LOW",
    "tops_fl": 290
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-81.6, 33.1],
      [-80.3, 33.1],
      [-80.9, 31.6],
      [-82.0, 31.6],
      [-81.6, 33.1]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "A",
    "valid": "2026-09-18T01:00:00Z",
    "coverage": "HIGH",
    "tops_fl": 450
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-84.1, 41.38],
      [-83.2, 41.3],
      [-83.6, 40.6],
      [-84.6, 39.5],
      [-85.7, 39.45],
      [-84.8, 40.6],
      [-84.1, 41.38]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "B",
    "valid": "2026-09-18T01:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 410
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-86.7, 37.95],
      [-85.7, 37.95],
      [-86.1, 37.0],
      [-86.6, 36.2],
      [-87.7, 36.2],
      [-87.2, 37.0],
      [-86.7, 37.95]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "C",
    "valid": "2026-09-18T01:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 360
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-78.8, 38.05],
      [-77.7, 38.15],
      [-77.3, 37.25],
      [-78.1, 36.4],
      [-79.4, 36.4],
      [-79.4, 37.2],
      [-78.8, 38.05]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "D",
    "valid": "2026-09-18T01:00:00Z",
    "coverage": "LOW",
    "tops_fl": 290
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-81.5, 33.1],
      [-80.2, 33.1],
      [-80.8, 31.6],
      [-81.9, 31.6],
      [-81.5, 33.1]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "A",
    "valid": "2026-09-18T02:00:00Z",
    "coverage": "HIGH",
    "tops_fl": 450
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-83.4, 41.3],
      [-82.5, 41.2],
      [-82.9, 40.5],
      [-83.9, 39.2],
      [-84.5, 38.5],
      [-85.6, 38.5],
      [-85.0, 39.3],
      [-84.1, 40.5],
      [-83.4, 41.3]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "B",
    "valid": "2026-09-18T02:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 410
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-86.0, 38.3],
      [-84.9, 38.3],
      [-85.5, 37.0],
      [-86.0, 36.2],
      [-87.1, 36.2],
      [-86.6, 37.0],
      [-86.0, 38.3]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "C",
    "valid": "2026-09-18T02:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 360
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-78.6, 38.1],
      [-77.6, 38.15],
      [-77.2, 37.3],
      [-78.0, 36.5],
      [-79.2, 36.5],
      [-79.2, 37.3],
      [-78.6, 38.1]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "D",
    "valid": "2026-09-18T02:00:00Z",
    "coverage": "LOW",
    "tops_fl": 290
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-81.5, 32.9],
      [-80.3, 32.9],
      [-80.8, 31.6],
      [-81.8, 31.6],
      [-81.5, 32.9]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "A",
    "valid": "2026-09-18T03:00:00Z",
    "coverage": "HIGH",
    "tops_fl": 450
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-82.8, 41.3],
      [-81.9, 41.1],
      [-82.3, 40.3],
      [-83.2, 39.1],
      [-83.9, 38.2],
      [-85.0, 38.2],
      [-84.3, 39.2],
      [-83.5, 40.4],
      [-82.8, 41.3]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "B",
    "valid": "2026-09-18T03:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 410
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-85.3, 38.1],
      [-84.2, 38.1],
      [-84.9, 37.0],
      [-85.4, 36.1],
      [-86.5, 36.1],
      [-86.0, 37.0],
      [-85.3, 38.1]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "C",
    "valid": "2026-09-18T03:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 360
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-78.4, 38.1],
      [-77.5, 38.15],
      [-77.2, 37.4],
      [-77.9, 36.7],
      [-78.9, 36.7],
      [-78.9, 37.4],
      [-78.4, 38.1]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "D",
    "valid": "2026-09-18T03:00:00Z",
    "coverage": "LOW",
    "tops_fl": 290
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-81.3, 32.7],
      [-80.4, 32.7],
      [-80.8, 31.7],
      [-81.6, 31.7],
      [-81.3, 32.7]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "A",
    "valid": "2026-09-18T04:00:00Z",
    "coverage": "HIGH",
    "tops_fl": 450
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-82.1, 41.1],
      [-81.3, 41.0],
      [-81.6, 40.2],
      [-82.5, 39.0],
      [-83.2, 38.0],
      [-84.3, 38.0],
      [-83.6, 39.1],
      [-82.8, 40.3],
      [-82.1, 41.1]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "B",
    "valid": "2026-09-18T04:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 410
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-84.6, 37.9],
      [-83.5, 37.9],
      [-84.3, 37.0],
      [-84.8, 36.1],
      [-85.9, 36.1],
      [-85.4, 37.0],
      [-84.6, 37.9]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area": "C",
    "valid": "2026-09-18T04:00:00Z",
    "coverage": "MEDIUM",
    "tops_fl": 360
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-78.1, 38.1],
      [-77.5, 38.1],
      [-77.3, 37.5],
      [-77.8, 36.9],
      [-78.5, 36.9],
      [-78.6, 37.5],
      [-78.1, 38.1]
     ]
    ]
   }
  }
 ]
}
```

## MET\_convective\_outlook\_26-260-B.pdf

[Open the file](inputs/MET_convective_outlook_26-260-B.pdf) · PDF, 485 KB

```
--- page 1 of 3 ---
MHC OCC Meteorology - Convective Outlook 26-260-B
Page 1
Convective Outlook 26-260-B
Monongahela Air Cargo, OCC Meteorology. Issued 17 Sep 2026 1740Z (1340 EDT) by A. Henderson. Valid 18 Sep 0000Z to 0400Z. Supersedes 26-260-A.
Discussion
A cold front from lower Michigan to western Kentucky moves east through the evening. A line of strong storms (Area A) is expected over eastern Indiana and
western Ohio at 0000Z, moving east at 25 to 30 kt and reaching eastern Ohio by 0400Z. The north end of the line is held near the Lake Erie shore by stable air
over the lakes.
A second cluster (Area B) runs from the Ohio River near Owensboro into middle Tennessee. Between A and B there is an opening over southern Indiana and
the Cincinnati area at 0000Z and 0100Z. It is expected to fill quickly from about 0130Z as new cells form on the outflow from both areas, and to stay closed after
that. The south end of B stays north of 36N.
Area C is a slow-moving cluster over south central Virginia and north central North Carolina. It weakens after 0300Z. Area D is leftover sea breeze activity along
the Georgia and South Carolina coast, with widely spaced cells and low tops, gone before 0400Z.
West and southwest flow aloft, 70 to 100 kt at FL340 to FL380, strongest from the lakes to New England. No significant turbulence is forecast outside the
convective areas. Confidence: high for A and C, medium to high for B and D. Next issuance 2140Z.
Areas
Area
Coverage
Max tops
Movement
Notes
A
HIGH (75-100%)
FL450
E 25-30 kt
Solid line, no usable breaks within the area
B
MEDIUM (40-74%)
FL410
E 25-30 kt
Cells merging after 0130Z
C
MEDIUM (40-74%)
FL360
NE 5-10 kt
Slow weakening after 0300Z
D
LOW (25-39%)
FL290
Nearly stationary
Dissipating, no outline at 0400Z

--- page 2 of 3 ---
MHC OCC Meteorology - Convective Outlook 26-260-B
Page 2

--- page 3 of 3 ---
MHC OCC Meteorology - Convective Outlook 26-260-B
Page 3
Area outlines
Corner points in order, decimal degrees. The same outlines are in MET_convective_outlook_26-260-B.geojson.
Valid
Area
Outline
18/0000Z
A
41.38N 84.60W, 41.30N 83.70W, 40.60N 84.20W, 39.50N 85.20W, 39.45N 86.30W, 40.60N 85.40W
18/0000Z
B
37.95N 87.30W, 37.95N 86.30W, 37.00N 86.70W, 36.20N 87.20W, 36.20N 88.30W, 37.00N 87.80W
18/0000Z
C
38.00N 78.90W, 38.10N 77.80W, 37.20N 77.40W, 36.40N 78.20W, 36.40N 79.50W, 37.20N 79.50W
18/0000Z
D
33.10N 81.60W, 33.10N 80.30W, 31.60N 80.90W, 31.60N 82.00W
18/0100Z
A
41.38N 84.10W, 41.30N 83.20W, 40.60N 83.60W, 39.50N 84.60W, 39.45N 85.70W, 40.60N 84.80W
18/0100Z
B
37.95N 86.70W, 37.95N 85.70W, 37.00N 86.10W, 36.20N 86.60W, 36.20N 87.70W, 37.00N 87.20W
18/0100Z
C
38.05N 78.80W, 38.15N 77.70W, 37.25N 77.30W, 36.40N 78.10W, 36.40N 79.40W, 37.20N 79.40W
18/0100Z
D
33.10N 81.50W, 33.10N 80.20W, 31.60N 80.80W, 31.60N 81.90W
18/0200Z
A
41.30N 83.40W, 41.20N 82.50W, 40.50N 82.90W, 39.20N 83.90W, 38.50N 84.50W, 38.50N 85.60W, 39.30N 85.00W, 40.50N 84.10W
18/0200Z
B
38.30N 86.00W, 38.30N 84.90W, 37.00N 85.50W, 36.20N 86.00W, 36.20N 87.10W, 37.00N 86.60W
18/0200Z
C
38.10N 78.60W, 38.15N 77.60W, 37.30N 77.20W, 36.50N 78.00W, 36.50N 79.20W, 37.30N 79.20W
18/0200Z
D
32.90N 81.50W, 32.90N 80.30W, 31.60N 80.80W, 31.60N 81.80W
18/0300Z
A
41.30N 82.80W, 41.10N 81.90W, 40.30N 82.30W, 39.10N 83.20W, 38.20N 83.90W, 38.20N 85.00W, 39.20N 84.30W, 40.40N 83.50W
18/0300Z
B
38.10N 85.30W, 38.10N 84.20W, 37.00N 84.90W, 36.10N 85.40W, 36.10N 86.50W, 37.00N 86.00W
18/0300Z
C
38.10N 78.40W, 38.15N 77.50W, 37.40N 77.20W, 36.70N 77.90W, 36.70N 78.90W, 37.40N 78.90W
18/0300Z
D
32.70N 81.30W, 32.70N 80.40W, 31.70N 80.80W, 31.70N 81.60W
18/0400Z
A
41.10N 82.10W, 41.00N 81.30W, 40.20N 81.60W, 39.00N 82.50W, 38.00N 83.20W, 38.00N 84.30W, 39.10N 83.60W, 40.30N 82.80W
18/0400Z
B
37.90N 84.60W, 37.90N 83.50W, 37.00N 84.30W, 36.10N 84.80W, 36.10N 85.90W, 37.00N 85.40W
18/0400Z
C
38.10N 78.10W, 38.10N 77.50W, 37.50N 77.30W, 36.90N 77.80W, 36.90N 78.50W, 37.50N 78.60W
```

## MHC\_PIT\_evening\_bank\_17SEP2026.xlsx

[Open the file](inputs/MHC_PIT_evening_bank_17SEP2026.xlsx) · Excel workbook, 8 KB

**Sheet: Evening bank 17 Sep**

| Monongahela Air Cargo (MHC) - PIT evening outbound bank, Thu 17 Sep 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Schedule rev 2, Load Control figures as of 1735Z (1335 EDT). Prepared: A. Smith, Load Control. MEL items: G. Vargas, Maintenance Control. |   |   |   |   |   |   |   |   |   |   |   |   |
| ETOT = estimated takeoff time. Z times are 18 Sep. All flights depart KPIT. Weights in lb. Alternates set by Dispatch. |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Flight | A/C type | Tail | Dest | City | ETOT (Z) | ETOT (EDT) | Planned payload (lb) | Dest altn | Burn to altn (lb) | Ramp spot | MEL / remarks |
| 1 | MHC611 | B752 | N617MC | KORD | Chicago O'Hare | 0005 | 2005 | 58400 | KMKE | 1750 | C4 |   |
| 2 | MHC635 | B738 | N838MC | KSTL | St. Louis | 0010 | 2010 | 37850 | KMCI | 2950 | C7 |   |
| 3 | MHC902 | AT76 | N724MC | KSYR | Syracuse | 0015 | 2015 | 17900 | KROC | 640 | F2 |   |
| 4 | MHC623 | B738 | N841MC | KMSP | Minneapolis | 0020 | 2020 | 40200 | KRST | 1650 | C8 |   |
| 5 | MHC914 | AT76 | N729MC | KORF | Norfolk | 0025 | 2025 | 19500 | KSBY | 640 | F3 | Bulk loaded. Perishables 1,150 lb priority. |
| 6 | MHC702 | B752 | N622MC | KATL | Atlanta | 0035 | 2035 | 63250 | KBHM | 2600 | C2 |   |
| 7 | MHC714 | B738 | N835MC | KCLT | Charlotte | 0045 | 2045 | 33900 | KGSP | 1500 | C9 | MEL 34-61-02 FMC/RNAV inop, DMI 26-4471. Conventional (VOR) navigation only. RVSM unaffected. |
| 8 | MHC728 | B752 | N619MC | KMCO | Orlando | 0050 | 2050 | 51700 | KTPA | 1900 | C5 |   |
| 9 | MHC641 | B752 | N625MC | KMEM | Memphis | 0100 | 2100 | 66900 | KLIT | 2500 | C1 | DG on board, NOTOC 2 items. |
| 10 | MHC647 | B738 | N844MC | KDFW | Dallas/Fort Worth | 0110 | 2110 | 41600 | KOKC | 2300 | C10 |   |
| 11 | MHC803 | B738 | N836MC | KEWR | Newark | 0120 | 2120 | 29450 | KPHL | 1650 | C11 | EWR ramp slot 0215Z. |
| 12 | MHC815 | B752 | N616MC | KBOS | Boston | 0130 | 2130 | 49300 | KBDL | 2150 | C6 | MEL 49-11-01 APU inop, DMI 26-4460. GPU and air start at PIT and BOS. |

**Sheet: Aircraft data**

| Planning data by type (fleet standard) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Weights and fuel in lb. Source: Aircraft Planning Data, rev 31, Aug 2026. |   |   |   |   |   |   |   |   |   |   |
| Type | Aircraft | Tails in fleet | Operating empty wt | Max zero fuel wt | Max takeoff wt | Max landing wt | Usable fuel | Cruise burn (lb/hr) | Taxi fuel | Cruise TAS (kt) |
| B752 | 757-200 freighter | 14 | 115000 | 186000 | 240000 | 198000 | 75500 | 7400 | 350 | 458 |
| B738 | 737-800 freighter | 17 | 92000 | 138300 | 174200 | 146300 | 46000 | 5300 | 250 | 448 |
| AT76 | ATR 72-600 freighter | 9 | 26700 | 46297 | 50705 | 49273 | 11020 | 1650 | 50 | 272 |

## OCM\_Ch7\_Bank\_Route\_Planning\_Rev12.pdf

[Open the file](inputs/OCM_Ch7_Bank_Route_Planning_Rev12.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
MHC Operations Control Manual, Chapter 7, Rev 12
Page 1
Operations Control Manual
Chapter 7: Air Traffic Desk, Bank Route Planning
Revision 12, effective 1 June 2026. Owner: G. Robinson, Director, Operations Control Center.
7.1 Scope
The Air Traffic Desk assigns one route to each flight in a bank from the candidate routes in the flight planning system
run. Dispatchers build and sign the releases from that plan. Routes are assigned as they appear in the run. A route
that is not in the run needs a new run and is not added by hand.
7.2 When a route is acceptable
A route is acceptable when it meets all of the following.
7.2.1  Convective weather. At the time the flight passes, the track is at least 20 NM from the edge of every area in
the MHC convective outlook, whatever its coverage. An area may be overflown if the planned cruise level is at
least 5,000 ft above its maximum tops.
7.2.2  Timing. Time over a point is ETOT plus elapsed time from the nav log, interpolated along the leg. Each outline
in the outlook applies from 30 minutes before to 30 minutes after its valid time.
7.2.3  Special use airspace. If the airspace is active when the flight passes, the track is at least 5 NM outside it, or
the cruise level is above its ceiling.
7.2.4  Navigation. RNAV routes need a serviceable RNAV system. An aircraft without one is assigned a CONV route,
and every VOR on that route must be in service. VOR and DME outages do not affect aircraft flying RNAV.
7.2.5  Traffic management. Where an ATCSCC route advisory marked RQD covers the flight, only the advisory route
is acceptable.
7.3 Choosing among acceptable routes
7.3.1  Assign the acceptable route with the lowest trip burn.
7.3.2  Where an advisory marked RMD covers the flight, assign the recommended route if it is acceptable and its trip
burn is no more than 3% above the lowest. Advisories marked FYI need no action.
7.4 Fuel and weight check
7.4.1  Release fuel = taxi + trip burn + burn to alternate + 45 minutes reserve + contingency. Reserve and contingency
are at the cruise burn for the type. Round the total up to the next 100 lb.
7.4.2  Contingency is 15 minutes. It is 30 minutes if the destination TAF shows thunderstorms, in any group including
TEMPO and PROB, at any time within one hour of ETA.
7.4.3  Check zero fuel weight, takeoff weight (after taxi burn), landing weight at destination (after trip burn) and tank
capacity against the limits for the type.
7.4.4  If a limit is exceeded, keep the route and state the payload reduction needed, rounded up to the next 100 lb.
Load Control decides what comes off. Release fuel is not recalculated for the lower payload.
7.5 The bank route plan
The plan is one Excel workbook and one chart.
7.5.1  Route plan sheet. One row per flight in ETOT order: flight, tail, type, destination, ETOT, route ID, full route,
cruise level, distance, ETE, ETA, trip burn, contingency minutes, release fuel, takeoff and landing weight,
payload reduction if any, governing advisory, and a short reason for the route that a dispatcher can act on.
7.5.2  Candidate review sheet. One row per candidate route in the run: acceptable or not, and if not, the area,
airspace, advisory or equipment item that rules it out, with the place and time of the conflict. For convective
areas give the closest distance in NM.

--- page 2 of 2 ---
MHC Operations Control Manual, Chapter 7, Rev 12
Page 2
7.5.3  Fuel and weight sheet. The build-up of release fuel and each limit check for the assigned routes.
7.5.4  Bank chart. One landscape page, PDF. Shows every assigned track labelled by flight, the fixes used, the
convective areas with valid times, and any active special use airspace. It is posted at the dispatch desks and
must be readable when printed in letter or tabloid size.
7.6 Later changes
The plan stands until the evening desk reviews it against the next outlook, normally two hours before the first ETOT.
Changes after that are made flight by flight with the dispatcher.
```

## TAF\_NOTAM\_SUA\_packet\_17SEP2026.txt

[Open the file](inputs/TAF_NOTAM_SUA_packet_17SEP2026.txt) · text, 3 KB

```
MHC OCC BRIEFING PACKET - PIT EVENING BANK 17 SEP 2026
COMPILED 17/1750Z
==============================================================
SECTION 1  TERMINAL FORECASTS (DEPARTURE AND DESTINATIONS)
==============================================================
TAF KPIT 171730Z 1718/1824 20009KT P6SM SCT050 BKN250
  FM180000 19008KT P6SM BKN120
  FM180600 22012G20KT 5SM -TSRA BR BKN035CB
  FM180900 28010KT P6SM BKN025 =

TAF KORD 171720Z 1718/1824 27012KT P6SM VCSH BKN035
  FM172200 29011KT P6SM SCT040 BKN100
  FM180400 31008KT P6SM SCT250 =

TAF KSTL 171722Z 1718/1818 24012G20KT P6SM BKN040
  TEMPO 1720/1723 3SM TSRA BKN030CB
  FM172300 29010KT P6SM SCT050
  FM180500 32006KT P6SM SKC =

TAF KSYR 171725Z 1718/1818 19008KT P6SM SCT060 BKN200
  FM180200 18007KT P6SM BKN100 =

TAF KMSP 171720Z 1718/1824 31011KT P6SM SCT035
  FM180000 32007KT P6SM FEW050 =

TAF KORF 171728Z 1718/1818 17011KT P6SM SCT045 BKN120
  TEMPO 1723/1803 3SM TSRA BKN035CB
  FM180500 19006KT P6SM BKN060 =

TAF KATL 171720Z 1718/1824 20008KT P6SM SCT050 BKN250
  FM180000 21008KT P6SM BKN060
  PROB30 1801/1805 2SM TSRA BKN030CB
  FM180900 27008KT P6SM BKN020 =

TAF KCLT 171723Z 1718/1824 19007KT P6SM SCT055
  FM180000 18006KT P6SM BKN080
  FM180700 22006KT 5SM -SHRA BKN040 =

TAF KMCO 171730Z 1718/1824 12009KT P6SM SCT040 BKN100
  TEMPO 1718/1801 3SM TSRA BKN035CB
  FM180100 14005KT P6SM SCT050 =

TAF KMEM 171721Z 1718/1824 22013G22KT P6SM BKN045
  TEMPO 1721/1801 2SM TSRA BKN030CB
  FM180100 28009KT P6SM BKN060
  FM180600 32007KT P6SM SCT250 =

TAF KDFW 171720Z 1718/1824 18012KT P6SM SCT050 BKN250
  FM180000 17010KT P6SM BKN080
  TEMPO 1802/1806 3SM TSRA BKN040CB
  FM180800 33012KT P6SM BKN030 =

TAF KEWR 171732Z 1718/1824 20010KT P6SM SCT050
  FM180100 20007KT P6SM BKN250 =

TAF KBOS 171731Z 1718/1824 19011KT P6SM FEW050 SCT250
  FM180200 20008KT P6SM BKN200 =

==============================================================
SECTION 2  NOTAMS
==============================================================
!PIT 09/088 PIT TWY F2 CLSD 2609150400-2609302000
!PIT 09/101 PIT RWY 10C/28C CLSD 2609180500-2609180900
!ORD 09/214 ORD RWY 04L/22R CLSD 2609171300-2609190100
!STL 09/047 STL ILS RWY 11 GP U/S 2609160900-2609232100
!SYR 09/019 SYR APRON CARGO RAMP N 100FT CLSD 2609141200-2609251200
!GSO 09/041 GSO NAV VOR U/S 2609141300-2609252100
!PSB 09/012 PSB NAV DME U/S 2609161400-2609182100
!MKG 09/008 MKG NAV VOR U/S 2609091200-2610091200
!MCO 09/133 MCO RWY 17R/35L CLSD 2609180300-2609181000
!DFW 09/302 DFW TWY EM CLSD 2609011100-2609302300
!EWR 09/176 EWR RWY 11/29 CLSD 2609080300-2610152200
!ATL 09/158 ATL RWY 09R/27L CLSD 2609180400-2609181000
!CLT 09/092 CLT OBST CRANE 1.2NM NNE 914FT MSL 2609101200-2611302300

==============================================================
SECTION 3  SPECIAL USE AIRSPACE ON MHC ROUTES, 17/2300Z-18/0500Z
==============================================================
DUKE MOA/ATCAA    ACTIVE  17/2300Z-18/0200Z   8,000 FT - FL230
  BOUNDARY  4150N07855W  4150N07755W  4115N07755W  4115N07845W
EVERS MOA         NOT SCHEDULED
PRUITT MOA        NOT SCHEDULED
SNOWBIRD MOA      NOT SCHEDULED
SOURCE: CENTER SUA SCHEDULE, 17/1700Z. NO OTHER ACTIVITY REPORTED.

END OF PACKET
```

## chart\_base\_map.geojson

[Open the file](inputs/chart_base_map.geojson) · map data, 15 KB

```
{
 "type": "FeatureCollection",
 "name": "MHC chart base, simplified, not for navigation",
 "features": [
  {
   "type": "Feature",
   "properties": {
    "layer": "lake",
    "name": "Lake Erie"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-83.47, 41.7],
      [-82.72, 41.54],
      [-82.5, 41.43],
      [-81.7, 41.51],
      [-81.28, 41.76],
      [-80.55, 41.97],
      [-80.1, 42.15],
      [-79.35, 42.49],
      [-78.89, 42.88],
      [-79.25, 42.87],
      [-79.9, 42.82],
      [-80.05, 42.57],
      [-80.6, 42.6],
      [-81.21, 42.66],
      [-81.9, 42.26],
      [-82.51, 41.91],
      [-82.9, 42.02],
      [-83.13, 42.05],
      [-83.47, 41.7]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "lake",
    "name": "Lake Ontario"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-79.8, 43.3],
      [-79.4, 43.19],
      [-79.07, 43.26],
      [-78.4, 43.37],
      [-77.6, 43.26],
      [-77.0, 43.3],
      [-76.51, 43.46],
      [-76.2, 43.9],
      [-76.4, 44.1],
      [-77.3, 43.95],
      [-78.2, 43.95],
      [-79.38, 43.63],
      [-79.8, 43.3]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "lake",
    "name": "Lake Huron"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-82.42, 43.0],
      [-82.6, 43.6],
      [-82.95, 44.05],
      [-83.9, 43.65],
      [-83.35, 44.3],
      [-83.4, 45.06],
      [-84.73, 45.78],
      [-83.9, 46.0],
      [-82.5, 45.9],
      [-81.67, 45.25],
      [-81.4, 44.5],
      [-81.72, 43.75],
      [-81.9, 43.2],
      [-82.42, 43.0]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "lake",
    "name": "Lake Michigan"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [-84.75, 45.78],
      [-85.0, 45.4],
      [-85.6, 44.9],
      [-86.05, 44.9],
      [-86.5, 44.0],
      [-86.33, 43.2],
      [-86.28, 42.4],
      [-86.85, 41.76],
      [-87.3, 41.62],
      [-87.6, 41.85],
      [-87.8, 42.5],
      [-87.88, 43.05],
      [-87.72, 43.8],
      [-87.5, 44.5],
      [-86.98, 45.25],
      [-88.0, 44.55],
      [-87.6, 45.1],
      [-87.05, 45.75],
      [-86.2, 45.95],
      [-85.4, 46.08],
      [-84.75, 45.87],
      [-84.75, 45.78]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "coast"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-70.25, 43.65],
     [-70.7, 43.08],
     [-70.6, 42.66],
     [-71.0, 42.36],
     [-70.65, 41.95],
     [-70.5, 41.75],
     [-70.0, 41.78],
     [-70.2, 42.06],
     [-70.1, 42.05],
     [-69.95, 41.65],
     [-70.6, 41.55],
     [-71.1, 41.5],
     [-71.4, 41.7],
     [-71.45, 41.45],
     [-71.86, 41.32],
     [-72.9, 41.27],
     [-73.6, 41.0],
     [-73.85, 40.8],
     [-74.03, 40.7],
     [-74.0, 40.45],
     [-74.1, 39.75],
     [-74.42, 39.35],
     [-74.93, 38.94],
     [-75.1, 39.2],
     [-75.55, 39.5],
     [-75.4, 39.1],
     [-75.09, 38.79],
     [-75.1, 38.3],
     [-75.4, 37.9],
     [-75.95, 37.13],
     [-75.95, 37.5],
     [-75.85, 38.0],
     [-76.2, 38.6],
     [-76.2, 39.2],
     [-76.05, 39.54],
     [-76.5, 39.2],
     [-76.53, 38.7],
     [-76.42, 38.32],
     [-76.33, 38.05],
     [-77.0, 38.3],
     [-76.25, 37.9],
     [-76.3, 37.3],
     [-76.3, 36.95],
     [-76.0, 36.92],
     [-75.87, 36.55],
     [-75.6, 35.9],
     [-75.53, 35.23],
     [-76.53, 34.6],
     [-77.1, 34.7],
     [-78.0, 33.9],
     [-78.55, 33.85],
     [-79.2, 33.2],
     [-79.9, 32.75],
     [-80.85, 32.05],
     [-81.4, 31.15],
     [-81.4, 30.4],
     [-81.02, 29.3],
     [-80.53, 28.45],
     [-80.45, 27.8],
     [-80.05, 26.9]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "coast"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-82.0, 26.5],
     [-82.7, 27.5],
     [-82.8, 28.2],
     [-82.8, 29.0],
     [-83.5, 29.7],
     [-84.1, 30.1],
     [-85.1, 29.7],
     [-85.7, 30.15],
     [-86.5, 30.38],
     [-87.5, 30.3],
     [-88.0, 30.6],
     [-88.5, 30.35],
     [-89.3, 30.35],
     [-89.6, 30.1],
     [-89.5, 29.5],
     [-89.3, 29.1],
     [-90.1, 29.2],
     [-90.9, 29.1],
     [-91.5, 29.5],
     [-92.3, 29.6],
     [-93.5, 29.75],
     [-93.85, 29.7],
     [-94.75, 29.35],
     [-95.4, 28.9]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "coast"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-74.0, 40.6],
     [-73.7, 40.9],
     [-72.6, 40.97],
     [-72.3, 41.15],
     [-71.87, 41.07],
     [-72.5, 40.85],
     [-73.6, 40.58],
     [-74.0, 40.6]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-80.52, 41.98],
     [-80.52, 39.72]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-80.52, 39.72],
     [-75.79, 39.72]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-79.76, 42.27],
     [-79.76, 42.0],
     [-75.35, 42.0],
     [-74.7, 41.36],
     [-75.13, 40.98],
     [-75.2, 40.69],
     [-75.06, 40.42],
     [-74.76, 40.2],
     [-75.14, 39.95],
     [-75.42, 39.8],
     [-75.55, 39.5]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-74.7, 41.36],
     [-73.9, 41.0],
     [-74.03, 40.7]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-75.5, 39.82],
     [-75.79, 39.72],
     [-75.69, 38.46],
     [-75.05, 38.45]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-80.52, 40.64],
     [-80.62, 40.4],
     [-80.73, 40.07],
     [-80.85, 39.7],
     [-81.2, 39.4],
     [-81.56, 39.27],
     [-81.77, 39.0],
     [-82.14, 38.84],
     [-82.45, 38.42],
     [-82.59, 38.4],
     [-82.99, 38.73],
     [-83.77, 38.65],
     [-84.5, 39.1],
     [-84.82, 39.1],
     [-84.9, 38.75],
     [-85.38, 38.73],
     [-85.75, 38.28],
     [-86.3, 37.95],
     [-86.75, 37.9],
     [-87.1, 37.78],
     [-87.57, 37.97],
     [-88.05, 37.8],
     [-88.1, 37.45],
     [-88.6, 37.1],
     [-89.13, 36.98]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-82.59, 38.4],
     [-82.47, 37.9],
     [-81.97, 37.54],
     [-81.68, 37.2],
     [-81.25, 37.24],
     [-80.3, 37.5],
     [-79.98, 38.0],
     [-79.65, 38.5],
     [-78.87, 38.77],
     [-78.35, 39.2],
     [-77.83, 39.13],
     [-77.73, 39.32]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-79.48, 39.72],
     [-79.48, 39.2],
     [-79.05, 39.45],
     [-78.77, 39.65],
     [-78.45, 39.55],
     [-78.2, 39.7],
     [-77.83, 39.6],
     [-77.73, 39.32],
     [-77.35, 39.07],
     [-77.05, 38.9],
     [-77.3, 38.4],
     [-77.0, 38.3]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-81.97, 37.54],
     [-83.68, 36.6]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-75.87, 36.55],
     [-79, 36.54],
     [-80.3, 36.55],
     [-81.68, 36.59],
     [-83.68, 36.6],
     [-86.5, 36.6],
     [-88.07, 36.64],
     [-88.07, 36.5],
     [-89.5, 36.5]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-81.68, 36.59],
     [-82.1, 36.1],
     [-82.6, 36.0],
     [-83.1, 35.77],
     [-83.5, 35.56],
     [-84.05, 35.25],
     [-84.32, 34.99]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-83.11, 34.99],
     [-90.3, 34.99]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-83.11, 34.99],
     [-82.35, 35.2],
     [-81.04, 35.17],
     [-80.8, 34.82],
     [-79.67, 34.8],
     [-78.55, 33.85]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-83.11, 34.99],
     [-83.1, 34.5],
     [-82.75, 34.35],
     [-81.95, 33.5],
     [-81.4, 32.6],
     [-80.85, 32.05]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-85.6, 34.99],
     [-85.18, 32.87],
     [-84.95, 32.3],
     [-85.0, 31.0],
     [-84.86, 30.7],
     [-82.22, 30.57],
     [-82.1, 30.36],
     [-82.0, 30.75],
     [-81.45, 30.7]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-85.0, 31.0],
     [-87.6, 31.0],
     [-87.5, 30.3]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-88.2, 34.99],
     [-88.45, 32.0],
     [-88.4, 30.35]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-89.13, 36.98],
     [-89.5, 36.5],
     [-89.7, 36.0],
     [-90.07, 35.15],
     [-90.3, 34.99],
     [-90.7, 34.3],
     [-91.2, 33.6],
     [-91.17, 33.0],
     [-90.9, 32.35],
     [-91.4, 31.6],
     [-91.6, 31.0],
     [-89.73, 31.0],
     [-89.6, 30.2]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-89.7, 36.0],
     [-90.37, 36.0],
     [-90.15, 36.5],
     [-94.62, 36.5],
     [-94.43, 35.4],
     [-94.48, 33.64],
     [-94.04, 33.55],
     [-94.04, 31.99],
     [-93.6, 31.2],
     [-93.7, 30.1],
     [-93.85, 29.7]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-91.17, 33.0],
     [-94.04, 33.0]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-94.48, 33.64],
     [-95.3, 33.9],
     [-96.6, 33.85],
     [-97.1, 33.75],
     [-98.1, 34.1],
     [-99, 34.1]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-94.62, 36.5],
     [-94.61, 39.1],
     [-94.9, 39.8],
     [-95.3, 40.0],
     [-95.77, 40.6],
     [-91.73, 40.6],
     [-91.42, 40.38]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-94.62, 37.0],
     [-99, 37.0]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "layer": "boundary"
   },
   "geometry": {
    "type": "LineString",
    "coordinates": [
     [-89.13, 36.98],
     [-89.5, 37.3],
     [-89.85, 37.9],
     [-90.18, 38.63],
     [-90.5, 38.97],
     [-91.43, 39.9],
     [-91.42, 40.38],
     [-91.1, 40.8],
     [-90.55, 41.5],
     [-90.2, 41.8],
     [-90.65, 42.5],

… (the rest is in the original file)
```
