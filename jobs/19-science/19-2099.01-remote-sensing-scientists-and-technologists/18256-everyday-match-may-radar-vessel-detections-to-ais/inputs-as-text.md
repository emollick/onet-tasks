# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP-07\_SAR-AIS\_matching\_rev4.docx

[Open the file](inputs/AP-07_SAR-AIS_matching_rev4.docx) · Word document, 40 KB

| **Owner**            | **Grace Burton, Maritime Analysis**                                                                                 |
|----------------------|---------------------------------------------------------------------------------------------------------------------|
| **Applies to**       | Sentinel-1 IW GRDH (VV+VH) monitoring boxes, monthly partner reports                                                |
| **Changes in rev 4** | Match gate tightened from 500 m to 300 m. New code N for persistent returns. Gap rule (step 7) now limited to 3 km. |

#### 1. Files for a monthly run

- Detections: CFAR detector export, one row per detection, land and box edge already masked. Position is the centroid as imaged. Blank VH SNR means no VH detection.

- AIS positions: satellite and terrestrial feeds merged, 90 minutes either side of each pass, box plus 0.2 degrees. Feed is unfiltered.

- AIS vessels: static data from the last type 5 or type 24 message. Length 0 means not reported.

- Passes, fixed structures, and area polygons (WGS 84).

#### 2. Prepare the AIS

- Drop duplicate rows, default positions (91/181) and single fixes that imply more than 40 kn both in and out.

- Leave out aids to navigation, facilities on the fixed structures list, and fishing gear beacons. Gear beacons carry names such as NET or BUOY with a battery reading.

- Work out each vessel's position at the imaging time of the detection, not at scene start. Interpolate where the fixes either side are 30 minutes apart or less. Otherwise dead-reckon from the nearest fix if it is within 10 minutes. Otherwise the vessel is in an AIS gap at that pass and cannot be matched in step 3.

- Displace the AIS position for azimuth shift due to the vessel's motion before measuring any distance to a detection.

#### 3. Code every detection

Work down the table in order. The first code that fits is final. Every detection gets one code.

| **Step / code** | **Meaning**                        | **Test**                                                                                                                                                                                                                   |
|-----------------|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1 S**         | Split return                       | Within 250 m of a stronger detection (VV peak) in the same pass. Keep the stronger one and carry on with it.                                                                                                               |
| **2 F**         | Fixed structure                    | Inside the mask radius of an active entry on the fixed structures list.                                                                                                                                                    |
| **3 M**         | Matched to AIS                     | Within 300 m of a displaced AIS position, and SAR length within 30 m or 30% of AIS length, whichever is greater. Skip the length test if AIS length is 0. One vessel to one detection, closest pair first.                 |
| **4 A**         | Azimuth ambiguity                  | At the first azimuth ambiguity distance from a stronger detection in the same pass, either direction, with VV peak at least 15 dB lower. Use the PRF of the source's sub-swath. Tolerance 300 m along track, 200 m across. |
| **5 N**         | New persistent return              | Remaining detections that sit within 200 m of each other on three or more passes in the month. Propose for the fixed structures list.                                                                                      |
| **6 C**         | Sea clutter                        | No VH detection and VV SNR below 10 dB.                                                                                                                                                                                    |
| **7 G**         | Unmatched, possible AIS-gap vessel | Within 3 km of the straight line position of a vessel in an AIS gap (fixes either side, interpolated to imaging time), and passes the length test in step 3. Name the vessel as possible only.                             |
| **8 D**         | Unmatched vessel                   | Everything left.                                                                                                                                                                                                           |

#### 4. Confidence, position and closure

- Confidence for D and G: High if VV SNR is 12 dB or more and VH SNR is 6 dB or more. Otherwise Low.

- M vessels are reported at their AIS position at imaging time. D and G are reported at the imaged position, since their course and speed are not known.

- Closure status: In or Out of the polygon. A D or G within 1 km of the closure line is reported as On line and is not counted as In.

- Unmatched share = (D + G) / (M + D + G).

#### 5. Workbook

One .xlsx named \<box\>\_\<yyyy-mm\>\_vessel_detections.xlsx with these sheets:

| **Sheet**          | **Content**                                                                                                                                                                                                                 |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Passes**         | One row per pass and a month total: product, date and time UTC, wind, detections, count of each code, unmatched share.                                                                                                      |
| **Unmatched**      | All D and G, for the partner. Detection ID, date and time UTC, latitude, longitude, length, code, confidence, closure status, possible vessel (G only, with MMSI, gap length in minutes and distance), remark where useful. |
| **Closure**        | Every M, D and G that is In the closure: detection ID, time, position, code, vessel name, MMSI, flag, AIS type, length. Mark AIS fishing vessels (type 30).                                                                 |
| **AIS only**       | Vessels with a usable AIS position inside the box at the pass and no detection.                                                                                                                                             |
| **All detections** | Every row of the detector export plus code, matched MMSI and name or source detection or structure, match distance, closure status.                                                                                         |

#### 6. Map

One landscape page, PDF, named \<box\>\_\<yyyy-mm\>\_map.pdf. Show the box, the closure, D and G by pass and confidence with detection IDs, M as small grey marks, fixed structures and any N. Include a lat/long grid, scale bar, north arrow, legend, pass dates and the imagery credit "Contains modified Copernicus Sentinel data 2026".

## ais\_positions\_2026-05.csv

[Open the file](inputs/ais_positions_2026-05.csv) · CSV table, 294 KB

| timestamp\_utc | mmsi | lat | lon | sog\_kn | cog\_deg | heading\_deg | msg\_type | source |
|---|---|---|---|---|---|---|---|---|
| 2026-05-04T17:00:04Z | 370982300 | 3.89541 | -2.44306 | 11.5 | 265.0 | 270 | 1 | T-AIS |
| 2026-05-04T17:00:05Z | 350947200 | 4.01051 | -2.61636 | 1.3 | 348.0 | 347 | 1 | S-AIS |
| 2026-05-04T17:00:10Z | 627900110 | 4.43206 | -2.91238 | 0.0 | 202.8 | 202 | 3 | S-AIS |
| 2026-05-04T17:00:13Z | 619220051 | 4.31015 | -2.61001 | 6.1 | 74.2 | 511 | 18 | S-AIS |
| 2026-05-04T17:00:43Z | 620518700 | 4.09119 | -2.68726 | 10.7 | 244.5 | 248 | 1 | S-AIS |
| 2026-05-04T17:00:48Z | 636099420 | 4.38525 | -3.21471 | 0.0 | 201.0 | 201 | 3 | S-AIS |
| 2026-05-04T17:00:57Z | 477914880 | 4.29349 | -2.83757 | 12.2 | 269.3 | 269 | 1 | S-AIS |
| 2026-05-04T17:01:21Z | 311001584 | 4.40734 | -2.41439 | 13.7 | 87.1 | 86 | 3 | S-AIS |
| 2026-05-04T17:01:46Z | 627044310 | 4.3957 | -2.51618 | 2.9 | 75.5 | 73 | 1 | S-AIS |
| 2026-05-04T17:01:53Z | 627110980 | 4.39091 | -2.9261 | 0.5 | 280.0 | 274 | 1 | S-AIS |
| 2026-05-04T17:01:53Z | 627110980 | 4.39091 | -2.9261 | 0.5 | 280.0 | 274 | 1 | S-AIS |
| 2026-05-04T17:02:14Z | 996271004 | 4.22395 | -2.31055 | 102.3 | 360.0 | 511 | 21 | T-AIS |
| 2026-05-04T17:02:36Z | 636026033 | 4.35784 | -2.40421 | 12.7 | 85.7 | 86 | 1 | T-AIS |
| 2026-05-04T17:02:59Z | 538012651 | 3.96163 | -3.03673 | 13.3 | 30.1 | 29 | 1 | S-AIS |
| 2026-05-04T17:03:03Z | 538012277 | 3.59989 | -2.46186 | 12.1 | 317.8 | 317 | 1 | S-AIS |
| 2026-05-04T17:03:05Z | 627110420 | 4.23432 | -3.13432 | 9.4 | 55.1 | 55 | 1 | T-AIS |
| 2026-05-04T17:03:06Z | 374572900 | 3.88436 | -2.77864 | 13.3 | 268.9 | 268 | 3 | S-AIS |
| 2026-05-04T17:03:12Z | 311002247 | 4.37318 | -3.19836 | 11.7 | 269.7 | 270 | 1 | S-AIS |
| 2026-05-04T17:03:19Z | 636024817 | 4.63232 | -3.10741 | 11.0 | 141.5 | 139 | 1 | T-AIS |
| 2026-05-04T17:03:24Z | 627310118 | 4.41106 | -2.23926 | 4.5 | 232.3 | 511 | 18 | T-AIS |
| 2026-05-04T17:03:50Z | 619008460 | 4.21217 | -3.36697 | 4.2 | 154.2 | 156 | 1 | S-AIS |
| 2026-05-04T17:03:55Z | 477914880 | 4.29311 | -2.84753 | 12.2 | 268.6 | 269 | 1 | T-AIS |
| 2026-05-04T17:04:50Z | 996271004 | 4.22397 | -2.31063 | 102.3 | 360.0 | 511 | 21 | S-AIS |
| 2026-05-04T17:05:29Z | 627092170 | 3.69869 | -3.09428 | 4.0 | 37.4 | 36 | 3 | S-AIS |
| 2026-05-04T17:05:34Z | 538012651 | 3.97004 | -3.03185 | 13.5 | 29.5 | 28 | 1 | T-AIS |
| 2026-05-04T17:05:36Z | 374231900 | 4.34823 | -2.96044 | 3.8 | 83.8 | 86 | 3 | T-AIS |
| 2026-05-04T17:05:46Z | 370982300 | 3.89369 | -2.46121 | 11.5 | 264.9 | 267 | 1 | S-AIS |
| 2026-05-04T17:05:48Z | 311001584 | 4.40822 | -2.39762 | 13.6 | 84.1 | 83 | 1 | S-AIS |
| 2026-05-04T17:05:49Z | 627310118 | 4.40931 | -2.24155 | 4.5 | 233.1 | 511 | 18 | S-AIS |
| 2026-05-04T17:06:07Z | 627110980 | 4.3911 | -2.92678 | 0.6 | 285.5 | 286 | 1 | S-AIS |
| 2026-05-04T17:06:08Z | 619008460 | 4.20974 | -3.36567 | 4.1 | 155.8 | 154 | 3 | S-AIS |
| 2026-05-04T17:06:23Z | 636026033 | 4.35845 | -2.39105 | 12.6 | 86.8 | 87 | 1 | S-AIS |
| 2026-05-04T17:06:44Z | 636099420 | 4.38526 | -3.21481 | 0.0 | 205.4 | 208 | 3 | T-AIS |
| 2026-05-04T17:07:10Z | 350947200 | 4.01376 | -2.61625 | 1.6 | 357.3 | 358 | 1 | S-AIS |
| 2026-05-04T17:07:51Z | 477914880 | 4.29256 | -2.86091 | 12.5 | 267.1 | 265 | 3 | T-AIS |
| 2026-05-04T17:08:01Z | 619220051 | 4.31342 | -2.59794 | 5.8 | 74.3 | 511 | 18 | S-AIS |
| 2026-05-04T17:08:10Z | 538012277 | 3.61287 | -2.4734 | 12.1 | 317.9 | 316 | 1 | S-AIS |
| 2026-05-04T17:08:37Z | 374572900 | 3.88446 | -2.79933 | 13.5 | 270.7 | 267 | 3 | S-AIS |
| 2026-05-04T17:09:17Z | 627092170 | 3.70179 | -3.09179 | 4.2 | 37.3 | 39 | 1 | T-AIS |
| 2026-05-04T17:09:24Z | 350947200 | 4.01472 | -2.61627 | 1.6 | 357.7 | 357 | 1 | T-AIS |
| 2026-05-04T17:09:40Z | 538012651 | 3.98357 | -3.02425 | 13.6 | 28.2 | 28 | 1 | S-AIS |
| 2026-05-04T17:09:46Z | 311001584 | 4.40906 | -2.38271 | 13.7 | 86.6 | 85 | 1 | S-AIS |
| 2026-05-04T17:09:55Z | 374572900 | 3.88451 | -2.80409 | 13.6 | 271.2 | 275 | 1 | S-AIS |
| 2026-05-04T17:09:58Z | 627044310 | 4.39763 | -2.50935 | 3.0 | 73.4 | 75 | 1 | S-AIS |
| 2026-05-04T17:10:00Z | 636099420 | 4.38529 | -3.21464 | 0.0 | 204.1 | 204 | 3 | S-AIS |
| 2026-05-04T17:10:21Z | 311002247 | 4.37206 | -3.22193 | 12.1 | 268.7 | 270 | 3 | S-AIS |
| 2026-05-04T17:10:31Z | 538012277 | 3.6186 | -2.4787 | 11.8 | 318.6 | 320 | 3 | T-AIS |
| 2026-05-04T17:10:44Z | 627110980 | 4.39144 | -2.92751 | 0.7 | 283.0 | 284 | 1 | S-AIS |
| 2026-05-04T17:10:49Z | 636026033 | 4.35948 | -2.37534 | 12.7 | 85.6 | 84 | 3 | T-AIS |
| 2026-05-04T17:11:19Z | 619008460 | 4.20424 | -3.36321 | 4.0 | 151.2 | 150 | 1 | S-AIS |
| 2026-05-04T17:11:38Z | 627310118 | 4.40476 | -2.24742 | 4.7 | 232.6 | 511 | 18 | S-AIS |
| 2026-05-04T17:12:00Z | 374231900 | 4.34889 | -2.95348 | 4.0 | 82.4 | 84 | 1 | T-AIS |
| 2026-05-04T17:12:00Z | 374231900 | 4.34889 | -2.95348 | 4.0 | 82.4 | 84 | 1 | T-AIS |
| 2026-05-04T17:12:04Z | 370982300 | 3.89195 | -2.48146 | 11.7 | 265.5 | 264 | 1 | T-AIS |
| 2026-05-04T17:12:34Z | 620518700 | 4.07676 | -2.71927 | 10.5 | 246.3 | 245 | 3 | S-AIS |
| 2026-05-04T17:12:40Z | 311001584 | 4.40958 | -2.37167 | 13.7 | 85.9 | 86 | 3 | T-AIS |
| 2026-05-04T17:12:45Z | 374572900 | 3.88444 | -2.81466 | 13.2 | 270.8 | 272 | 1 | T-AIS |
| 2026-05-04T17:12:47Z | 627110420 | 4.24887 | -3.11309 | 9.4 | 55.8 | 56 | 1 | T-AIS |
| 2026-05-04T17:12:47Z | 627110420 | 4.24887 | -3.11309 | 9.4 | 55.8 | 56 | 1 | T-AIS |

… (4,249 more rows in the original file)

## ais\_vessels\_2026-05.csv

[Open the file](inputs/ais_vessels_2026-05.csv) · CSV table, 2 KB

| mmsi | name | flag | ais\_class | ship\_type | length\_m | beam\_m |
|---|---|---|---|---|---|---|
| 224907140 | MONTE OLABERRIZ | ES | A | 30 | 77 | 13 |
| 224918370 | PLAYA LARRAGOITI | ES | A | 30 | 84 | 14 |
| 229907460 | LEVANT SPIRIT | MT | A | 80 | 274 | 48 |
| 244150930 | ZUIDERDIEP | NL | A | 70 | 90 | 14 |
| 248119730 | VALLETTA STAR | MT | A | 80 | 144 | 23 |
| 255916820 | MADEIRA FEEDER | PT | A | 71 | 172 | 27 |
| 256988410 | AEGEAN CORVUS | MT | A | 80 | 249 | 44 |
| 256990250 | IONIAN TEAL | MT | A | 80 | 183 | 32 |
| 305877930 | ANNEKE B | AG | A | 70 | 118 | 18 |
| 305880470 | FRISIA DOLLART | AG | A | 71 | 147 | 23 |
| 311001584 | ISLAND COURIER | BS | A | 70 | 139 | 21 |
| 311001961 | BERMUDIAN REED | BS | A | 89 | 228 | 42 |
| 311002247 | NASSAU LARK | BS | A | 70 | 154 | 24 |
| 341776200 | SEA BOUNTY 5 | KN | A | 30 | 46 | 8 |
| 350947200 | GOLDEN TERN | PA | A | 30 | 0 | 0 |
| 352004180 | SERENE VOYAGER | PA | A | 71 | 222 | 30 |
| 370982300 | GRAND MERIDIAN | PA | A | 70 | 334 | 60 |
| 374226100 | ORIENT PIONEER 606 | PA | A | 30 | 61 | 11 |
| 374231900 | ORIENT PIONEER 608 | PA | A | 30 | 61 | 11 |
| 374550800 | CALLA MERCY | PA | A | 70 | 180 | 30 |
| 374561700 | LADY MARISOL | PA | A | 70 | 107 | 17 |
| 374572900 | BLUE AZURITE | PA | A | 70 | 292 | 45 |
| 412890117 | NET 17-86% |   | B | 0 | 0 | 0 |
| 412890118 | NET 18-79% |   | B | 0 | 0 | 0 |
| 412890121 | NET 21-12.4V |   | B | 0 | 0 | 0 |
| 477913560 | JADE CAPELLA | HK | A | 70 | 229 | 32 |
| 477914880 | LUCKY ORIOLE | HK | A | 70 | 225 | 32 |
| 538011936 | HARMATTAN TIDE | MH | A | 52 | 66 | 16 |
| 538012277 | NORDIC ALDER | MH | A | 80 | 183 | 32 |
| 538012651 | SKAGEN GALE | MH | A | 80 | 183 | 32 |
| 538013092 | ELGIN TRADER | MH | A | 70 | 200 | 32 |
| 538013377 | GULF PLOVER | MH | A | 80 | 0 | 0 |
| 538013804 | SILVER PETREL | MH | A | 71 | 255 | 37 |
| 563218470 | STRAITS OSPREY | SG | A | 71 | 260 | 37 |
| 563220190 | PACIFIC EGRET | SG | A | 71 | 366 | 51 |
| 563221740 | TANJONG HERALD | SG | A | 80 | 176 | 31 |
| 619007830 | SAN PEDRO BELIER | CI | A | 30 | 42 | 8 |
| 619008460 | LAGUNE 12 | CI | A | 30 | 38 | 8 |
| 619015270 | EBRIE GUARD | CI | A | 90 | 52 | 11 |
| 619220035 | PECHEUR 35 | CI | B | 30 | 17 | 5 |
| 619220051 | PECHEUR 51 | CI | B | 30 | 15 | 4 |
| 620518400 | OCEAN LARK 21 | KM | A | 30 | 57 | 10 |
| 620518700 | OCEAN LARK 27 | KM | A | 30 | 57 | 10 |
| 627044310 | NANA KWEKU 7 | GH | A | 30 | 48 | 9 |
| 627044320 | NANA KWEKU 8 | GH | A | 30 | 48 | 9 |
| 627081650 | AFIA STAR | GH | A | 30 | 55 | 10 |
| 627092170 | TWO BROTHERS 3 | GH | A | 30 | 52 | 0 |
| 627110420 | VOLTA RESOLVE | GH | A | 90 | 78 | 18 |
| 627110980 | VOLTA ENDEAVOUR | GH | A | 90 | 74 | 17 |
| 627310044 | ADOM NE FIE | GH | B | 30 | 14 | 4 |
| 627310118 | OBAA YAA | GH | B | 30 | 16 | 4 |
| 627310207 | EMELIA II | GH | B | 30 | 13 | 0 |
| 627310460 | PO 1 SKIFF |   | B | 30 | 14 | 4 |
| 627900110 | WG DEEP FPSO ALPHA | GH | A | 90 | 310 | 56 |
| 636024817 | BRAE SENTINEL | LR | A | 90 | 85 | 19 |
| 636025104 | KESTREL BAY | LR | A | 70 | 190 | 32 |
| 636025618 | HANSA LUCERNE | LR | A | 71 | 294 | 32 |
| 636026033 | VISTULA LYNX | LR | A | 79 | 199 | 32 |
| 636026478 | BALTIC HERON | LR | A | 70 | 169 | 27 |

… (6 more rows in the original file)

## areas\_WG4.geojson

[Open the file](inputs/areas_WG4.geojson) · map data, 1 KB

```
{
 "type": "FeatureCollection",
 "name": "WG4_areas",
 "features": [
  {
   "type": "Feature",
   "properties": {
    "area_id": "WG-4",
    "name": "Monitoring box WG-4",
    "kind": "monitoring_box"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -3.4,
       3.7
      ],
      [
       -2.2,
       3.7
      ],
      [
       -2.2,
       4.5
      ],
      [
       -3.4,
       4.5
      ],
      [
       -3.4,
       3.7
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area_id": "SC-2",
    "name": "Seasonal closure SC-2",
    "kind": "closure",
    "closed_to": "all fishing vessels",
    "valid_from": "2026-05-01",
    "valid_to": "2026-07-31"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -3.2,
       3.8
      ],
      [
       -2.9,
       3.78
      ],
      [
       -2.7,
       3.95
      ],
      [
       -2.78,
       4.22
      ],
      [
       -3.1,
       4.22
      ],
      [
       -3.28,
       3.98
      ],
      [
       -3.2,
       3.8
      ]
     ]
    ]
   }
  }
 ]
}
```

## detections\_2026-05.csv

[Open the file](inputs/detections_2026-05.csv) · CSV table, 15 KB

| det\_id | pass\_id | az\_time\_utc | lat | lon | inc\_deg | subswath | slant\_range\_km | length\_m | width\_m | orient\_deg | vv\_peak\_db | vv\_snr\_db | vh\_snr\_db | n\_pixels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 260504-001 | P1 | 2026-05-04T18:29:37.670Z | 3.80407 | -2.50305 | 39.14 | IW2 | 874.7 | 41 | 12 | 57 | -1.1 | 15.3 | 5.1 | 5 |
| 260504-002 | P1 | 2026-05-04T18:29:38.416Z | 3.8178 | -2.65706 | 38.15 | IW2 | 864.5 | 195 | 36 | 142 | 11.8 | 26.8 | 19.4 | 61 |
| 260504-003 | P1 | 2026-05-04T18:29:38.588Z | 3.75025 | -3.02105 | 35.57 | IW1 | 839.9 | 56 | 12 | 69 | 5.6 | 20.2 | 13.7 | 5 |
| 260504-004 | P1 | 2026-05-04T18:29:38.901Z | 3.8345 | -2.72097 | 37.75 | IW2 | 860.5 | 168 | 72 | 83 | -2.4 | 12.8 |   | 114 |
| 260504-005 | P1 | 2026-05-04T18:29:39.552Z | 3.87374 | -2.72862 | 37.75 | IW2 | 860.5 | 58 | 36 | 85 | 13.1 | 28.6 | 12.0 | 21 |
| 260504-006 | P1 | 2026-05-04T18:29:39.563Z | 3.87419 | -2.72972 | 37.75 | IW2 | 860.5 | 251 | 65 | 74 | 19.1 | 34.3 | 27.2 | 186 |
| 260504-007 | P1 | 2026-05-04T18:29:41.075Z | 3.88905 | -3.10165 | 35.21 | IW1 | 836.6 | 296 | 58 | 93 | 17.8 | 32.4 | 27.8 | 181 |
| 260504-008 | P1 | 2026-05-04T18:29:41.141Z | 3.90347 | -3.05418 | 35.57 | IW1 | 839.8 | 34 | 12 | 136 | 5.3 | 20.3 | 14.9 | 4 |
| 260504-009 | P1 | 2026-05-04T18:29:41.928Z | 4.04857 | -2.60965 | 38.79 | IW2 | 871.0 | 54 | 12 | 26 | 6.7 | 23.2 | 15.6 | 5 |
| 260504-010 | P1 | 2026-05-04T18:29:42.088Z | 3.98973 | -2.92972 | 36.56 | IW2 | 849.0 | 61 | 13 | 68 | 7.5 | 22.6 | 17.7 | 6 |
| 260504-011 | P1 | 2026-05-04T18:29:43.148Z | 4.12999 | -2.58737 | 39.05 | IW2 | 873.7 | 26 | 20 | 86 | -8.5 | 7.8 |   | 4 |
| 260504-012 | P1 | 2026-05-04T18:29:43.261Z | 4.05223 | -2.98158 | 36.29 | IW1 | 846.5 | 62 | 15 | 31 | 9.2 | 24.5 | 16.6 | 8 |
| 260504-013 | P1 | 2026-05-04T18:29:45.580Z | 4.12532 | -3.31836 | 34.03 | IW1 | 826.4 | 48 | 12 | 145 | 3.9 | 18.1 | 11.1 | 4 |
| 260504-014 | P1 | 2026-05-04T18:29:45.613Z | 4.31259 | -2.45812 | 40.13 | IW2 | 885.4 | 88 | 16 | 99 | 11.0 | 27.8 | 19.1 | 11 |
| 260504-015 | P1 | 2026-05-04T18:29:45.937Z | 4.24364 | -2.87296 | 37.32 | IW2 | 856.2 | 175 | 40 | 36 | 14.4 | 29.6 | 22.9 | 72 |
| 260504-016 | P1 | 2026-05-04T18:29:47.097Z | 4.45265 | -2.24053 | 41.67 | IW2 | 903.0 | 247 | 34 | 154 | 15.8 | 32.5 | 25.3 | 80 |
| 260504-017 | P1 | 2026-05-04T18:29:47.400Z | 4.42684 | -2.44872 | 40.34 | IW2 | 887.7 | 47 | 12 | 54 | 6.2 | 22.2 | 14.0 | 6 |
| 260504-018 | P1 | 2026-05-04T18:29:47.525Z | 4.28604 | -3.13935 | 35.55 | IW1 | 839.6 | 219 | 35 | 85 | 14.5 | 29.6 | 23.4 | 71 |
| 260504-019 | P1 | 2026-05-04T18:29:47.813Z | 4.36251 | -2.86801 | 37.52 | IW2 | 858.2 | 73 | 12 | 81 | 7.2 | 22.2 | 14.8 | 7 |
| 260504-020 | P1 | 2026-05-04T18:29:47.973Z | 4.35671 | -2.94174 | 37.01 | IW2 | 853.3 | 71 | 25 | 60 | 8.4 | 22.8 | 18.2 | 16 |
| 260504-021 | P1 | 2026-05-04T18:29:48.559Z | 4.39381 | -2.94022 | 37.08 | IW2 | 853.9 | 81 | 21 | 90 | 11.4 | 25.5 | 20.5 | 15 |
| 260504-022 | P1 | 2026-05-04T18:29:48.586Z | 4.33864 | -3.20443 | 35.17 | IW1 | 836.2 | 208 | 73 | 30 | 2.9 | 17.8 |   | 132 |
| 260504-023 | P1 | 2026-05-04T18:29:49.036Z | 4.42337 | -2.94219 | 37.11 | IW2 | 854.2 | 86 | 22 | 138 | 9.1 | 24.4 | 17.5 | 17 |
| 260504-024 | P1 | 2026-05-04T18:29:49.074Z | 4.43224 | -2.91222 | 37.32 | IW2 | 856.3 | 302 | 70 | 24 | 23.6 | 39.2 | 32.2 | 222 |
| 260504-025 | P1 | 2026-05-04T18:29:49.287Z | 4.44802 | -2.9009 | 37.42 | IW2 | 857.2 | 24 | 18 | 40 | 0.3 | 15.2 | 8.0 | 4 |
| 260504-026 | P1 | 2026-05-04T18:29:49.366Z | 4.38548 | -3.21457 | 35.17 | IW1 | 836.2 | 337 | 64 | 32 | 22.5 | 37.3 | 32.2 | 216 |
| 260504-027 | P1 | 2026-05-04T18:29:49.609Z | 4.41946 | -3.12745 | 35.83 | IW1 | 842.2 | 187 | 48 | 155 | -2.8 | 11.8 |   | 74 |
| 260504-028 | P1 | 2026-05-04T18:29:49.740Z | 4.47216 | -2.92099 | 37.32 | IW2 | 856.2 | 182 | 69 | 36 | 0.7 | 16.7 |   | 102 |
| 260504-029 | P1 | 2026-05-04T18:29:50.387Z | 4.46614 | -3.13764 | 35.83 | IW1 | 842.1 | 280 | 48 | 159 | 19.8 | 35.1 | 28.4 | 116 |
| 260510-001 | P2 | 2026-05-10T18:30:04.128Z | 3.72505 | -2.71215 | 37.65 | IW2 | 859.5 | 41 | 12 | 55 | 6.9 | 21.5 | 14.1 | 4 |
| 260510-002 | P2 | 2026-05-10T18:30:06.428Z | 3.87702 | -2.67706 | 38.1 | IW2 | 864.0 | 112 | 23 | 105 | 13.3 | 28.7 | 20.1 | 25 |
| 260510-003 | P2 | 2026-05-10T18:30:06.532Z | 3.95265 | -2.35623 | 40.29 | IW2 | 887.1 | 47 | 12 | 15 | 6.3 | 21.3 | 15.1 | 5 |
| 260510-004 | P2 | 2026-05-10T18:30:07.187Z | 3.88332 | -2.86933 | 36.82 | IW2 | 851.4 | 241 | 91 | 97 | 0.6 | 14.5 |   | 193 |
| 260510-005 | P2 | 2026-05-10T18:30:07.356Z | 3.87735 | -2.9465 | 36.28 | IW1 | 846.3 | 31 | 12 | 143 | 0.1 | 13.9 |   | 4 |
| 260510-006 | P2 | 2026-05-10T18:30:07.463Z | 3.81753 | -3.25555 | 34.01 | IW1 | 826.2 | 63 | 12 | 87 | 7.4 | 20.4 | 14.8 | 6 |
| 260510-007 | P2 | 2026-05-10T18:30:07.596Z | 4.01204 | -2.3906 | 40.15 | IW2 | 885.6 | 172 | 37 | 30 | 16.5 | 31.6 | 23.0 | 54 |
| 260510-008 | P2 | 2026-05-10T18:30:07.799Z | 3.91274 | -2.91116 | 36.57 | IW2 | 849.1 | 82 | 16 | 20 | 9.0 | 23.7 | 17.5 | 12 |
| 260510-009 | P2 | 2026-05-10T18:30:07.854Z | 3.92329 | -2.87824 | 36.82 | IW2 | 851.4 | 345 | 76 | 98 | 20.1 | 35.0 | 27.2 | 252 |
| 260510-010 | P2 | 2026-05-10T18:30:08.647Z | 3.9682 | -2.90095 | 36.73 | IW2 | 850.5 | 181 | 42 | 107 | 16.7 | 31.4 | 25.5 | 60 |
| 260510-011 | P2 | 2026-05-10T18:30:09.629Z | 3.98614 | -3.10416 | 35.34 | IW1 | 837.8 | 65 | 12 | 69 | 8.9 | 23.0 | 18.0 | 6 |
| 260510-012 | P2 | 2026-05-10T18:30:10.136Z | 4.08209 | -2.80631 | 37.53 | IW2 | 858.3 | 27 | 12 | 79 | -6.1 | 8.7 |   | 4 |
| 260510-013 | P2 | 2026-05-10T18:30:10.619Z | 4.16646 | -2.55535 | 39.31 | IW2 | 876.5 | 16 | 15 | 63 | -7.2 | 7.8 |   | 4 |
| 260510-014 | P2 | 2026-05-10T18:30:11.179Z | 4.10095 | -3.0231 | 36.08 | IW1 | 844.5 | 58 | 12 | 37 | 7.4 | 21.1 | 14.2 | 7 |
| 260510-015 | P2 | 2026-05-10T18:30:11.234Z | 4.10532 | -3.01868 | 36.12 | IW1 | 844.8 | 115 | 27 | 46 | 12.5 | 26.1 | 19.8 | 31 |
| 260510-016 | P2 | 2026-05-10T18:30:12.100Z | 4.29624 | -2.3846 | 40.57 | IW2 | 890.3 | 82 | 38 | 67 | 14.9 | 29.3 | 18.0 | 33 |
| 260510-017 | P2 | 2026-05-10T18:30:12.275Z | 4.25133 | -2.64415 | 38.85 | IW2 | 871.6 | 172 | 33 | 95 | 17.7 | 32.3 | 25.6 | 59 |
| 260510-018 | P2 | 2026-05-10T18:30:12.476Z | 4.35223 | -2.23398 | 41.58 | IW2 | 901.9 | 151 | 25 | 83 | 12.6 | 29.3 | 20.3 | 35 |
| 260510-019 | P2 | 2026-05-10T18:30:13.642Z | 4.18733 | -3.34026 | 33.97 | IW1 | 825.9 | 56 | 12 | 53 | 8.6 | 21.1 | 15.3 | 6 |
| 260510-020 | P2 | 2026-05-10T18:30:14.209Z | 4.3075 | -2.94753 | 36.9 | IW2 | 852.2 | 189 | 33 | 94 | 16.2 | 30.1 | 22.4 | 57 |
| 260510-021 | P2 | 2026-05-10T18:30:14.507Z | 4.38785 | -2.66122 | 38.92 | IW2 | 872.5 | 56 | 13 | 66 | 6.9 | 21.5 | 13.1 | 6 |
| 260510-022 | P2 | 2026-05-10T18:30:14.814Z | 4.30812 | -3.12106 | 35.71 | IW1 | 841.1 | 41 | 12 | 119 | 6.6 | 20.6 | 14.1 | 4 |
| 260510-023 | P2 | 2026-05-10T18:30:15.303Z | 4.37694 | -2.944 | 37.03 | IW2 | 853.4 | 55 | 12 | 38 | 5.5 | 19.2 | 12.5 | 6 |
| 260510-024 | P2 | 2026-05-10T18:30:15.407Z | 4.39218 | -2.90356 | 37.32 | IW2 | 856.3 | 220 | 82 | 21 | 2.1 | 16.4 |   | 179 |
| 260510-025 | P2 | 2026-05-10T18:30:16.072Z | 4.43204 | -2.91244 | 37.32 | IW2 | 856.2 | 306 | 71 | 23 | 22.9 | 38.2 | 31.2 | 238 |
| 260510-026 | P2 | 2026-05-10T18:30:16.286Z | 4.44796 | -2.90102 | 37.42 | IW2 | 857.2 | 24 | 18 | 40 | 1.3 | 16.6 | 8.0 | 4 |
| 260510-027 | P2 | 2026-05-10T18:30:16.326Z | 4.4014 | -3.1289 | 35.79 | IW1 | 841.8 | 29 | 12 | 77 | 4.7 | 18.3 | 11.4 | 4 |
| 260510-028 | P2 | 2026-05-10T18:30:16.368Z | 4.38565 | -3.21442 | 35.17 | IW1 | 836.2 | 318 | 65 | 30 | 22.6 | 35.6 | 31.2 | 208 |
| 260510-029 | P2 | 2026-05-10T18:30:16.741Z | 4.47222 | -2.92095 | 37.32 | IW2 | 856.3 | 195 | 76 | 17 | 0.3 | 13.8 |   | 149 |
| 260510-030 | P2 | 2026-05-10T18:30:17.430Z | 4.44552 | -3.24601 | 35.03 | IW1 | 835.1 | 69 | 21 | 178 | 10.1 | 23.8 | 18.3 | 15 |

… (96 more rows in the original file)

## fixed\_structures.csv

[Open the file](inputs/fixed_structures.csv) · CSV table, 1 KB

| structure\_id | description | lat | lon | length\_m | mask\_radius\_m | mmsi | status | date\_added | notes |
|---|---|---|---|---|---|---|---|---|---|
| FX-01 | FPSO, spread-moored | 4.4321 | -2.9124 | 310 | 500 | 627900110 | active | 2023-02-11 |   |
| FX-02 | Offloading buoy (CALM) | 4.4478 | -2.901 | 22 | 300 |   | active | 2023-02-11 | Weak return, not seen on every pass |
| FX-03 | FPSO, spread-moored | 4.3853 | -3.2147 | 330 | 500 | 636099420 | active | 2024-08-30 |   |
| FX-04 | Semi-submersible drilling unit | 4.3412 | -2.6635 | 95 | 500 |   | removed | 2025-06-17 | Off location 2026-03-19 |
| FX-05 | Metocean data buoy | 4.224 | -2.3106 | 6 | 200 | 996271004 | active | 2025-01-09 | Too small for IW, listed for AIS clean-up |

## passes\_2026-05.csv

[Open the file](inputs/passes_2026-05.csv) · CSV table, 1 KB

| pass\_id | product\_id | start\_utc | stop\_utc | orbit\_dir | look\_side | platform\_heading\_deg | platform\_velocity\_mps | radar\_wavelength\_m | prf\_iw1\_hz | prf\_iw2\_hz | prf\_iw3\_hz | wind\_speed\_mps | wind\_from\_deg | box\_coverage\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | S1C\_IW\_GRDH\_1SDV\_20260504T182931\_20260504T182956\_007512\_00F0A3\_7C21 | 2026-05-04T18:29:31Z | 2026-05-04T18:29:56Z | ASC | RIGHT | 347.9 | 7593.0 | 0.055466 | 1717.13 | 1451.63 | 1685.82 | 5.1 | 215 | 100 |
| P2 | S1A\_IW\_GRDH\_1SDV\_20260510T182958\_20260510T183023\_064463\_080E5B\_E40D | 2026-05-10T18:29:58Z | 2026-05-10T18:30:23Z | ASC | RIGHT | 347.9 | 7593.0 | 0.055466 | 1717.13 | 1451.63 | 1685.82 | 6.4 | 220 | 100 |
| P3 | S1C\_IW\_GRDH\_1SDV\_20260516T182932\_20260516T182957\_007687\_00F5D8\_19BA | 2026-05-16T18:29:32Z | 2026-05-16T18:29:57Z | ASC | RIGHT | 347.9 | 7593.0 | 0.055466 | 1717.13 | 1451.63 | 1685.82 | 10.8 | 205 | 100 |
| P4 | S1A\_IW\_GRDH\_1SDV\_20260522T182959\_20260522T183024\_064638\_081472\_A3F6 | 2026-05-22T18:29:59Z | 2026-05-22T18:30:24Z | ASC | RIGHT | 347.9 | 7593.0 | 0.055466 | 1717.13 | 1451.63 | 1685.82 | 4.6 | 225 | 100 |
| P5 | S1C\_IW\_GRDH\_1SDV\_20260528T182932\_20260528T182957\_007862\_00FB11\_52CE | 2026-05-28T18:29:32Z | 2026-05-28T18:29:57Z | ASC | RIGHT | 347.9 | 7593.0 | 0.055466 | 1717.13 | 1451.63 | 1685.82 | 8.9 | 210 | 100 |
