# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PI-TN-031\_movement\_tables\_revC.docx

[Open the file](inputs/PI-TN-031_movement_tables_revC.docx) · Word document, 37 KB

#### Main movement tables: layout and status rules

Punta Serena Water Company, Pipeline Integrity. PI-TN-031 rev C, 14 October 2026. Owner: Evelyn Tanaka

##### 1. What the tables are for

The tables load into the integrity dashboard after every flight. The duty engineer uses them to decide where to put a crew. Station movement means movement of the ground at the pipe relative to ground that is not moving. The main is buried throughout and is taken to move with the ground.

##### 2. station_movement.csv

One row per station per interval: each pair of flights in turn, plus the first flight to the latest. A station is the same piece of ground in every flight.

| column             | meaning                                                                                  |
|--------------------|------------------------------------------------------------------------------------------|
| station            | as in main_stationing.xlsx, e.g. 17+50                                                   |
| from_date, to_date | flight dates, YYYY-MM-DD                                                                 |
| dE_ft, dN_ft       | movement east and north, US survey feet, 2 decimals; blank if there is no measurement    |
| mag_ft, az_deg     | size and direction of movement, degrees clockwise from grid north                        |
| unc95_ft           | 95% uncertainty of the movement                                                          |
| quality            | MEASURED, INFERRED (not seen directly in this pair, worked out some other way) or NODATA |
| note               | reason for anything other than a plain measurement                                       |

##### 3. segment_status.csv

One row per segment, S01 to S40, for the latest flight. Lengths are horizontal, station to station.

| column                    | meaning                                                                                                                                                                       |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| segment, from_sta, to_sta | as in main_stationing.xlsx                                                                                                                                                    |
| material                  | pipe now in the ground                                                                                                                                                        |
| elong_ft                  | change in length that the pipe now in the ground has been put through since 4 August 2026; lengthening positive, shortening negative                                          |
| unc95_ft                  | 95% uncertainty of elong_ft                                                                                                                                                   |
| strain_pct                | elong_ft over the starting length, percent                                                                                                                                    |
| limit_pct                 | the limit that applies, from section 4                                                                                                                                        |
| days_to_limit             | days from the latest flight until the segment reaches its limit if each station keeps moving as it did in the latest interval; 0 if already there; blank if not heading there |
| status                    | see section 5                                                                                                                                                                 |
| note                      | short                                                                                                                                                                         |

##### 4. Planning limits, 12-inch main

| material                             | lengthening | shortening |
|--------------------------------------|-------------|------------|
| WSP, welded steel, 1961              | 0.5%        | 0.5%       |
| RJDIP, restrained-joint ductile iron | 1.5%        | 1.0%       |
| HDPE, DR11 butt fused                | 3.0%        | 2.0%       |

These are company planning limits averaged over a segment. They are not failure strains.

##### 5. Status

| status     | when                                                                 |
|------------|----------------------------------------------------------------------|
| ACT        | at or past the limit, or projected to reach it within 30 days        |
| WATCH      | projected to reach it in 31 to 90 days                               |
| OK         | more than 90 days, or no change in length that can be told from zero |
| UNRESOLVED | the imagery does not support a call; the note says what would        |

Each ACT costs a crew day and a partial shutdown, so a false one is expensive. A missed one is worse.

## flight\_log.csv

[Open the file](inputs/flight_log.csv) · CSV table, 1 KB

| flight | date | start\_local | end\_local | aircraft | camera | height\_agl\_ft | native\_gsd\_in | ortho\_file | ortho\_gsd | gcp\_used | checkpoint\_h\_rmse\_ft | sky | pilot | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CS-05 | 2026-08-04 | 10:21 | 10:44 | M350 #2 | 45 MP full frame | 390 | 0.61 | ortho\_2026-08-04.tif | 0.5 ftUS | 5 | 0.21 | clear | P. Greene | first flight on the new corridor; main marked out and shot in the same day |
| CS-06 | 2026-09-02 | 10:30 | 10:53 | M350 #2 | 45 MP full frame | 390 | 0.61 | ortho\_2026-09-02.tif | 0.5 ftUS | 4 | 0.74 | clear | P. Greene | GCP 3 buried under spoil, not used |
| CS-07 | 2026-10-06 | 14:56 | 15:20 | M350 #2 | 45 MP full frame | 410 | 0.64 | ortho\_2026-10-06.tif | 0.5 ftUS | 4 | 0.69 | marine layer till 14:00, then clear | P. Greene | late start, waited out the fog |
| CS-08 | 2026-11-05 | 10:52 | 11:17 | M350 #3 | 45 MP full frame | 400 | 0.63 | ortho\_2026-11-05.tif | 0.15 m | 3 | 0.83 | clear | P. Coleman | aircraft #2 in for service; export template on #3 laptop is metric |

## main\_stationing.xlsx

[Open the file](inputs/main_stationing.xlsx) · Excel workbook, 9 KB

**Sheet: Stations**

| 12-inch Cordero Canyon main, Sta 10+00 to 22+00. NAD83(2011) CA zone 5, US survey feet, NAVD88. |   |   |   |   |   |
|---|---|---|---|---|---|
| Main located with EM locator and shot 4 Aug 2026, field book 311 p. 14-22. Issued 6 Aug 2026. |   |   |   |   |   |
| station | northing\_ft | easting\_ft | ground\_elev\_ft | cover\_ft | feature |
| 10+00 | 1,721,666.84 | 6,447,269.90 | 596.8 | 4.6 | BV-112, vault (tie to 16-inch) |
| 10+30 | 1,721,667.47 | 6,447,299.97 | 596.2 | 4.3 |   |
| 10+60 | 1,721,667.85 | 6,447,330.13 | 594.8 | 3.7 |   |
| 10+90 | 1,721,668.16 | 6,447,359.92 | 594.7 | 3.7 |   |
| 11+20 | 1,721,668.87 | 6,447,390.08 | 595 | 3.9 |   |
| 11+50 | 1,721,668.95 | 6,447,420.02 | 594 | 3.6 |   |
| 11+80 | 1,721,669.71 | 6,447,449.87 | 593.3 | 3.5 |   |
| 12+10 | 1,721,669.72 | 6447480 | 591.5 | 3.8 | WSP/HDPE transition |
| 12+40 | 1,721,670.21 | 6,447,509.97 | 591 | 4 |   |
| 12+70 | 1,721,670.71 | 6,447,539.90 | 589.7 | 4.1 |   |
| 13+00 | 1,721,670.52 | 6,447,569.89 | 589.5 | 3.4 |   |
| 13+30 | 1,721,669.55 | 6,447,599.95 | 587.3 | 3.6 |   |
| 13+60 | 1,721,668.88 | 6447630 | 587.2 | 3.5 |   |
| 13+90 | 1,721,667.91 | 6,447,659.74 | 586.2 | 3.8 | HDPE/RJDIP transition |
| 14+20 | 1,721,667.08 | 6,447,689.81 | 584.2 | 3.8 |   |
| 14+50 | 1,721,666.27 | 6,447,719.76 | 583.7 | 3.5 |   |
| 14+80 | 1,721,665.39 | 6,447,749.90 | 583.2 | 3.7 |   |
| 15+10 | 1,721,663.71 | 6,447,779.73 | 581.8 | 3.7 | enter vineyard easement |
| 15+40 | 1,721,661.92 | 6,447,809.68 | 582 | 4.2 |   |
| 15+70 | 1,721,660.27 | 6,447,839.79 | 578.5 | 3.3 |   |
| 16+00 | 1,721,658.82 | 6,447,869.86 | 579.6 | 4.2 |   |
| 16+30 | 1,721,657.09 | 6,447,899.43 | 576.9 | 3.4 | leave vineyard easement |
| 16+60 | 1,721,655.39 | 6,447,929.49 | 576.7 | 3.9 |   |
| 16+90 | 1,721,653.47 | 6,447,959.58 | 576.1 | 3.6 |   |
| 17+20 | 1721652 | 6,447,989.50 | 573.9 | 3.6 | 45 bend (2 x 22.5) |
| 17+50 | 1,721,671.17 | 6,448,012.62 | 575.4 | 3.9 |   |
| 17+80 | 1,721,690.47 | 6,448,035.58 | 577 | 4.2 | 45 bend (2 x 22.5) |
| 18+10 | 1,721,689.71 | 6,448,065.44 | 578 | 4.1 |   |
| 18+40 | 1,721,689.10 | 6,448,095.64 | 576.1 | 4.1 |   |
| 18+70 | 1,721,688.32 | 6,448,125.75 | 575.2 | 3.4 |   |
| 19+00 | 1,721,687.56 | 6,448,155.55 | 573.8 | 3.3 |   |
| 19+30 | 1,721,686.66 | 6,448,185.37 | 573.4 | 3.8 | RJDIP/HDPE transition |
| 19+60 | 1,721,675.39 | 6,448,213.42 | 571.6 | 3.3 |   |
| 19+90 | 1,721,662.75 | 6,448,240.47 | 568 | 3.6 |   |
| 20+20 | 1,721,648.63 | 6,448,267.01 | 566.1 | 4.4 | HDPE/WSP transition |
| 20+50 | 1,721,648.96 | 6,448,296.91 | 565.7 | 4.1 |   |
| 20+80 | 1,721,649.09 | 6,448,326.94 | 564.2 | 3.5 |   |
| 21+10 | 1,721,649.30 | 6,448,357.04 | 563 | 3.5 | ARV-31 |
| 21+40 | 1,721,649.57 | 6,448,386.78 | 563.2 | 3.4 |   |
| 21+70 | 1,721,649.94 | 6,448,417.04 | 561 | 4.6 |   |
| 22+00 | 1,721,650.11 | 6,448,446.81 | 561.9 | 3.6 | PRV-9 vault (fixed) |

**Sheet: Segments**

| segment | from\_sta | to\_sta | material | year\_laid | joint | note |
|---|---|---|---|---|---|---|
| S01 | 10+00 | 10+30 | WSP | 1961 | welded |   |
| S02 | 10+30 | 10+60 | WSP | 1961 | welded |   |
| S03 | 10+60 | 10+90 | WSP | 1961 | welded |   |
| S04 | 10+90 | 11+20 | WSP | 1961 | welded |   |
| S05 | 11+20 | 11+50 | WSP | 1961 | welded |   |
| S06 | 11+50 | 11+80 | WSP | 1961 | welded |   |
| S07 | 11+80 | 12+10 | WSP | 1961 | welded |   |
| S08 | 12+10 | 12+40 | HDPE | 2024 | butt fused DR11 |   |
| S09 | 12+40 | 12+70 | HDPE | 2024 | butt fused DR11 |   |
| S10 | 12+70 | 13+00 | HDPE | 2024 | butt fused DR11 | crosses west edge of slide |
| S11 | 13+00 | 13+30 | HDPE | 2024 | butt fused DR11 |   |
| S12 | 13+30 | 13+60 | HDPE | 2024 | butt fused DR11 |   |
| S13 | 13+60 | 13+90 | HDPE | 2024 | butt fused DR11 |   |
| S14 | 13+90 | 14+20 | RJDIP | 1998 | restrained push-on |   |
| S15 | 14+20 | 14+50 | RJDIP | 1998 | restrained push-on |   |
| S16 | 14+50 | 14+80 | RJDIP | 1998 | restrained push-on |   |
| S17 | 14+80 | 15+10 | RJDIP | 1998 | restrained push-on |   |
| S18 | 15+10 | 15+40 | RJDIP | 1998 | restrained push-on |   |
| S19 | 15+40 | 15+70 | RJDIP | 1998 | restrained push-on |   |
| S20 | 15+70 | 16+00 | RJDIP | 1998 | restrained push-on |   |
| S21 | 16+00 | 16+30 | RJDIP | 1998 | restrained push-on |   |
| S22 | 16+30 | 16+60 | RJDIP | 1998 | restrained push-on |   |
| S23 | 16+60 | 16+90 | RJDIP | 1998 | restrained push-on |   |
| S24 | 16+90 | 17+20 | RJDIP | 1998 | restrained push-on |   |
| S25 | 17+20 | 17+50 | RJDIP | 1998 | restrained push-on |   |
| S26 | 17+50 | 17+80 | RJDIP | 1998 | restrained push-on |   |
| S27 | 17+80 | 18+10 | RJDIP | 1998 | restrained push-on |   |
| S28 | 18+10 | 18+40 | RJDIP | 1998 | restrained push-on |   |
| S29 | 18+40 | 18+70 | RJDIP | 1998 | restrained push-on |   |
| S30 | 18+70 | 19+00 | RJDIP | 1998 | restrained push-on |   |
| S31 | 19+00 | 19+30 | RJDIP | 1998 | restrained push-on |   |
| S32 | 19+30 | 19+60 | HDPE | 2024 | butt fused DR11 |   |
| S33 | 19+60 | 19+90 | HDPE | 2024 | butt fused DR11 |   |
| S34 | 19+90 | 20+20 | HDPE | 2024 | butt fused DR11 |   |
| S35 | 20+20 | 20+50 | WSP | 1961 | welded |   |
| S36 | 20+50 | 20+80 | WSP | 1961 | welded |   |
| S37 | 20+80 | 21+10 | WSP | 1961 | welded |   |
| S38 | 21+10 | 21+40 | WSP | 1961 | welded |   |
| S39 | 21+40 | 21+70 | WSP | 1961 | welded |   |
| S40 | 21+70 | 22+00 | WSP | 1961 | welded |   |

## monuments\_gnss.csv

[Open the file](inputs/monuments_gnss.csv) · CSV table, 3 KB

| point | date | time\_local | northing\_ft | easting\_ft | elev\_ft | hrms\_ft | vrms\_ft | epochs | remarks |
|---|---|---|---|---|---|---|---|---|---|
| GM-1 | 2026-07-27 | 08:36 | 1721732.002 | 6447305.005 | 612.434 | 0.018 | 0.047 | 173 | PK nail in curb, W side |
| GM-2 | 2026-07-27 | 08:52 | 1721857.985 | 6447852.006 | 655.085 | 0.027 | 0.038 | 174 | rebar and cap above head scarp |
| GM-3 | 2026-07-27 | 09:17 | 1721576.736 | 6447686.034 | 571.644 | 0.026 | 0.048 | 198 | rebar and cap |
| GM-4 | 2026-07-27 | 09:40 | 1721732.790 | 6448016.063 | 588.401 | 0.017 | 0.041 | 185 | rebar and cap |
| GM-5 | 2026-07-27 | 10:06 | 1721585.644 | 6448112.032 | 549.148 | 0.024 | 0.045 | 176 | rebar and cap |
| GM-6 | 2026-07-27 | 10:25 | 1721780.137 | 6448376.008 | 583.852 | 0.019 | 0.034 | 178 | rebar and cap, set 2023 |
| GM-1 | 2026-08-17 | 08:33 | 1721732.007 | 6447305.004 | 612.424 | 0.027 | 0.037 | 199 |   |
| GM-2 | 2026-08-17 | 08:57 | 1721858.001 | 6447852.026 | 655.094 | 0.023 | 0.044 | 193 |   |
| GM-3 | 2026-08-17 | 09:19 | 1721574.806 | 6447685.949 | 571.563 | 0.024 | 0.038 | 178 |   |
| GM-4 | 2026-08-17 | 09:43 | 1721730.746 | 6448015.919 | 588.257 | 0.020 | 0.038 | 191 |   |
| GM-5 | 2026-08-17 | 10:06 | 1721583.985 | 6448111.942 | 549.003 | 0.019 | 0.045 | 191 |   |
| GM-6 | 2026-08-17 | 10:21 | 1721779.789 | 6448376.004 | 583.806 | 0.020 | 0.035 | 184 |   |
| GM-1 | 2026-09-08 | 08:33 | 1721731.994 | 6447304.988 | 612.407 | 0.025 | 0.044 | 188 |   |
| GM-2 | 2026-09-08 | 08:53 | 1721857.996 | 6447852.016 | 655.067 | 0.023 | 0.049 | 195 |   |
| GM-3 | 2026-09-08 | 09:21 | 1721572.866 | 6447685.890 | 571.123 | 0.022 | 0.044 | 176 |   |
| GM-4 | 2026-09-08 | 09:41 | 1721728.678 | 6448015.757 | 587.909 | 0.027 | 0.047 | 175 |   |
| GM-5 | 2026-09-08 | 10:04 | 1721582.267 | 6448111.814 | 548.668 | 0.019 | 0.045 | 178 |   |
| GM-6 | 2026-09-08 | 10:26 | 1721779.431 | 6448375.942 | 583.736 | 0.018 | 0.032 | 195 |   |
| GM-1 | 2026-09-28 | 08:38 | 1721732.031 | 6447304.988 | 612.438 | 0.026 | 0.038 | 172 |   |
| GM-2 | 2026-09-28 | 08:59 | 1721858.019 | 6447851.994 | 655.149 | 0.023 | 0.040 | 188 |   |
| GM-3 | 2026-09-28 | 09:18 | 1721571.157 | 6447685.854 | 570.709 | 0.027 | 0.048 | 173 |   |
| GM-4 | 2026-09-28 | 09:38 | 1721721.021 | 6448019.069 | 588.055 | 0.023 | 0.038 | 194 | lost in grading 9/23; new rebar and cap set 9/25 near old position |
| GM-5 | 2026-09-28 | 10:00 | 1721580.820 | 6448111.760 | 548.350 | 0.027 | 0.034 | 175 |   |
| GM-6 | 2026-09-28 | 10:26 | 1721779.147 | 6448375.958 | 583.765 | 0.019 | 0.047 | 199 |   |
| GM-1 | 2026-10-19 | 08:32 | 1721732.023 | 6447305.022 | 612.381 | 0.023 | 0.049 | 174 |   |
| GM-2 | 2026-10-19 | 08:53 | 1721857.979 | 6447851.983 | 655.066 | 0.024 | 0.045 | 181 |   |
| GM-3 | 2026-10-19 | 09:18 | 1721569.159 | 6447685.794 | 570.289 | 0.016 | 0.034 | 171 |   |
| GM-4 | 2026-10-19 | 09:36 | 1721718.857 | 6448018.925 | 587.582 | 0.016 | 0.041 | 183 |   |
| GM-5 | 2026-10-19 | 10:05 | 1721579.086 | 6448111.581 | 548.011 | 0.025 | 0.050 | 178 |   |
| GM-6 | 2026-10-19 | 10:28 | 1721778.741 | 6448375.958 | 583.633 | 0.016 | 0.034 | 186 |   |
| GM-1 | 2026-11-09 | 08:37 | 1721732.022 | 6447305.004 | 612.432 | 0.021 | 0.043 | 177 |   |
| GM-2 | 2026-11-09 | 08:59 | 1721858.000 | 6447851.961 | 655.073 | 0.018 | 0.043 | 195 |   |
| GM-3 | 2026-11-09 | 09:15 | 1721567.014 | 6447685.704 | 569.804 | 0.026 | 0.037 | 185 |   |
| GM-4 | 2026-11-09 | 09:40 | 1721716.611 | 6448018.765 | 587.075 | 0.026 | 0.041 | 184 |   |
| GM-5 | 2026-11-09 | 10:03 | 1721577.234 | 6448111.457 | 547.546 | 0.017 | 0.042 | 180 |   |
| GM-6 | 2026-11-09 | 10:26 | 1721778.362 | 6448375.885 | 583.542 | 0.017 | 0.044 | 192 | cap loose, tightened |

## offset\_v0.py

[Open the file](inputs/offset_v0.py) · Python code, 3 KB

```
"""
offset_v0.py - ground movement between two orthos at the pipe stations
P. Greene, Sept 2026

usage:  python offset_v0.py orthoA.tif orthoB.tif main_stationing.xlsx reference_areas.geojson out.csv

Needs numpy, Pillow, openpyxl.
"""
import csv
import json
import sys

import numpy as np
import openpyxl
from PIL import Image

WIN = 64        # correlation window, pixels
SEARCH = 16     # furthest shift looked for, pixels


def read_ortho(path):
    im = Image.open(path)
    sx, sy, _ = im.tag_v2[33550]
    tie = im.tag_v2[33922]
    return np.asarray(im.convert("L"), float), (tie[3], tie[4], sx, sy)


def to_pixel(gt, e, n):
    return (e - gt[0]) / gt[2], (gt[1] - n) / gt[3]


def shift_at(a, b, col, row):
    """Shift of b relative to a (cols, rows) in a window centred on col,row."""
    h = WIN // 2
    c, r = int(round(col)), int(round(row))
    if r < h or c < h or r + h > min(a.shape[0], b.shape[0]) or c + h > min(a.shape[1], b.shape[1]):
        return None
    w = np.outer(np.hanning(WIN), np.hanning(WIN))
    pa = a[r - h:r + h, c - h:c + h]
    pb = b[r - h:r + h, c - h:c + h]
    fa = np.fft.fft2((pa - pa.mean()) * w)
    fb = np.fft.fft2((pb - pb.mean()) * w)
    cc = np.fft.fftshift(np.real(np.fft.ifft2(fb * np.conj(fa))))
    cc /= np.sqrt((np.abs(fa) ** 2).mean() * (np.abs(fb) ** 2).mean()) + 1e-9
    box = cc[h - SEARCH:h + SEARCH + 1, h - SEARCH:h + SEARCH + 1]
    i, j = np.unravel_index(box.argmax(), box.shape)
    peak = box[i, j]
    di = dj = 0.0
    if 0 < i < 2 * SEARCH and 0 < j < 2 * SEARCH:
        di = 0.5 * (box[i - 1, j] - box[i + 1, j]) / (box[i - 1, j] - 2 * peak + box[i + 1, j])
        dj = 0.5 * (box[i, j - 1] - box[i, j + 1]) / (box[i, j - 1] - 2 * peak + box[i, j + 1])
    return j + dj - SEARCH, i + di - SEARCH, peak


def main(fa, fb, fsta, fref, fout):
    a, gt = read_ortho(fa)
    b, _ = read_ortho(fb)

    # take out the overall shift between the two orthos
    ref = []
    for f in json.load(open(fref))["features"]:
        ring = np.array(f["geometry"]["coordinates"][0][:-1])
        s = shift_at(a, b, *to_pixel(gt, *ring.mean(axis=0)))
        if s:
            ref.append(s[:2])
    c0, r0 = np.mean(ref, axis=0)

    rows = []
    ws = openpyxl.load_workbook(fsta)["Stations"]
    for sta, n, e, *_ in ws.iter_rows(min_row=5, values_only=True):
        if not sta:
            continue
        s = shift_at(a, b, *to_pixel(gt, e, n))
        if s is None:
            continue
        de = (s[0] - c0) * gt[2]
        dn = -(s[1] - r0) * gt[3]
        rows.append([sta, round(de, 2), round(dn, 2), round(float(np.hypot(de, dn)), 2), round(s[2], 2)])

    with open(fout, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["station", "dE_ft", "dN_ft", "mag_ft", "peak"])
        w.writerows(rows)


if __name__ == "__main__":
    main(*sys.argv[1:6])
```

## ortho\_2026-08-04.tif

[Open the file](inputs/ortho_2026-08-04.tif) · picture, 612 KB

Picture, 2600 x 800 pixels (612 KB).

## ortho\_2026-09-02.tif

[Open the file](inputs/ortho_2026-09-02.tif) · picture, 590 KB

Picture, 2600 x 800 pixels (590 KB).

## ortho\_2026-10-06.tif

[Open the file](inputs/ortho_2026-10-06.tif) · picture, 569 KB

Picture, 2590 x 794 pixels (569 KB).

## ortho\_2026-11-05.tif

[Open the file](inputs/ortho_2026-11-05.tif) · picture, 598 KB

Picture, 2648 x 816 pixels (598 KB).

## reference\_areas.geojson

[Open the file](inputs/reference_areas.geojson) · map data, 4 KB

```
{
 "type": "FeatureCollection",
 "name": "reference_areas",
 "crs": {
  "type": "name",
  "properties": {
   "name": "urn:ogc:def:crs:EPSG::2229"
  }
 },
 "features": [
  {
   "type": "Feature",
   "properties": {
    "area_id": "RA-1",
    "drawn": "2024-02-19",
    "drawn_by": "M. Simpson",
    "basis": "outside mapped slide limit, sheet G-3 (Feb 2024)",
    "surface": "open ground, no structures"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       6447237.0,
       1721795.4
      ],
      [
       6447301.9,
       1721795.3
      ],
      [
       6447302.4,
       1721835.8
      ],
      [
       6447238.0,
       1721835.7
      ],
      [
       6447237.0,
       1721795.4
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area_id": "RA-2",
    "drawn": "2024-02-19",
    "drawn_by": "M. Simpson",
    "basis": "outside mapped slide limit, sheet G-3 (Feb 2024)",
    "surface": "open ground, no structures"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       6447304.3,
       1721524.4
      ],
      [
       6447371.9,
       1721523.8
      ],
      [
       6447371.3,
       1721567.7
      ],
      [
       6447304.1,
       1721565.7
      ],
      [
       6447304.3,
       1721524.4
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area_id": "RA-3",
    "drawn": "2024-02-19",
    "drawn_by": "M. Simpson",
    "basis": "outside mapped slide limit, sheet G-3 (Feb 2024)",
    "surface": "open ground, no structures"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       6447771.8,
       1721826.2
      ],
      [
       6447839.9,
       1721827.2
      ],
      [
       6447837.8,
       1721868.8
      ],
      [
       6447772.9,
       1721868.0
      ],
      [
       6447771.8,
       1721826.2
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area_id": "RA-4",
    "drawn": "2024-02-19",
    "drawn_by": "M. Simpson",
    "basis": "outside mapped slide limit, sheet G-3 (Feb 2024)",
    "surface": "open ground, no structures"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       6448296.3,
       1721804.0
      ],
      [
       6448362.4,
       1721802.7
      ],
      [
       6448361.3,
       1721845.6
      ],
      [
       6448295.9,
       1721845.0
      ],
      [
       6448296.3,
       1721804.0
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area_id": "RA-5",
    "drawn": "2024-02-19",
    "drawn_by": "M. Simpson",
    "basis": "outside mapped slide limit, sheet G-3 (Feb 2024)",
    "surface": "open ground, no structures"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       6448413.9,
       1721499.9
      ],
      [
       6448479.0,
       1721498.4
      ],
      [
       6448477.7,
       1721540.7
      ],
      [
       6448412.7,
       1721539.6
      ],
      [
       6448413.9,
       1721499.9
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "area_id": "RA-6",
    "drawn": "2024-02-19",
    "drawn_by": "M. Simpson",
    "basis": "outside mapped slide limit, sheet G-3 (Feb 2024)",
    "surface": "open ground, no structures"
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       6448227.1,
       1721518.5
      ],
      [
       6448292.6,
       1721518.6
      ],
      [
       6448294.5,
       1721561.4
      ],
      [
       6448227.5,
       1721560.5
      ],
      [
       6448227.1,
       1721518.5
      ]
     ]
    ]
   }
  }
 ]
}
```

## work\_orders\_cordero.xlsx

[Open the file](inputs/work_orders_cordero.xlsx) · Excel workbook, 6 KB

**Sheet: WO list**

| wo\_no | opened | closed | crew | location | description | status |
|---|---|---|---|---|---|---|
| 26-0718 | 2026-07-29 | 2026-08-05 | Survey | Sta 10+00 to 22+00 | Locate and shoot main for new stationing, 41 points. No dig. | Closed |
| 26-0731 | 2026-08-10 | 2026-08-10 | B | BV-112 | Exercise valve, 22 turns, OK. | Closed |
| 26-0744 | 2026-08-18 | 2026-08-19 | A | Calle Cordero, Sta 12+85 to 12+95 | Cold patch pavement step across both lanes, about 2 in. Traffic plate left on site. | Closed |
| 26-0752 | 2026-08-27 | 2026-08-27 | B | ARV-31, Sta 21+10 | Replace air valve float. | Closed |
| 26-0769 | 2026-09-09 | 2026-09-11 | C | Vineyard easement | Locate and flag main for owner, replanting a few dead vines. No dig. | Closed |
| 26-0781 | 2026-09-21 | 2026-09-24 | A + C | Sta 17+20 to 17+80 | Main break near 17+62, joint pulled. Shut BV-112 to PRV-9, bypass on. Cut out from 17+20 to 17+80 and laid new 12-inch HDPE DR11, fused, on same line. Tested and back in service 9/24 15:00. | Closed |
| 26-0781A | 2026-09-23 | 2026-09-25 | Contractor | Sta 17+20 to 17+80 | Strip, import fill and grade working pad, approx 105 x 100 ft. Street section to be repaved later. GM-4 was in the way, survey to reset. | Closed |
| 26-0790 | 2026-09-30 | 2026-10-01 | B | Sta 14+00 | Clear eucalyptus litter from gutter. Trees staying, per county. | Closed |
| 26-0802 | 2026-10-12 | 2026-10-12 | B | 21340 Calle Cordero (near Sta 21+30) | Customer says driveway gate has started to bind. Not ours. Meter and service checked, no leak. | Closed |
| 26-0809 | 2026-10-20 |   | C | PRV-9 vault | Weep at west wall pipe seal, about a cup an hour. Reseal when parts arrive. | Open |
| 26-0815 | 2026-10-28 | 2026-10-28 | B | Sta 10+00 to 12+00 | Leak survey after rain, no finds. | Closed |
| 26-0823 | 2026-11-04 |   | Contractor | Sta 17+20 to 18+10 | Repave street section. Waiting on ground to settle. | Open |
