# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DCWJD117\_Survey\_Data\_Register\_26LS.xlsx

[Open the file](output/DCWJD117_Survey_Data_Register_26LS.xlsx) · Excel workbook, 40 KB

**Sheet: Key**

| Diamond Creek Watershed Joint District No. 117 |   |
|---|---|
| Survey Data Register - aerial imagery program |   |
| Contractor | Cowskin Aerial Survey LLC, Wichita, KS (job 2025-014) |
| Campaigns | LO = spring leaf-off, LS = late summer. 25LO = 2025 leaf-off, and so on. |
| Imagery | RGB + NIR camera pair, fired together, 50 mm lens, 3.76 micron pixel, 6 in nominal GSD, 60% forward / 30% side overlap |
| Datum | NAD83(2011), heights NAVD88 (GEOID18). All times UTC. |
| Contract limits (runs outside these are noted in Remarks) |   |
| Sun elevation | 30 deg or higher |
| PDOP | 3.0 or lower |
| Tilt | 5.0 deg or less, any exposure |
| Crab | 10.0 deg or less, any exposure |
| GSD | 6.30 in or less, run mean |
| Cloud / shadow / smoke | none on an accepted frame |
| Flight Lines tab - one row per run, in the order flown |   |
| Rec | running number, never reused |
| Run | 1 for the first try at a line in a campaign, 2 for the next, and so on. Aborted tries count. |
| Dir | direction flown, N S E W |
| Start / End | first and last exposure of the run, from the event file, nearest second |
| Frames | from the event file. Test frames are left out here and counted on Sorties. |
| Sta from / to | planned exposure stations in the order flown. Station 1 is the south end of N-S lines and the west end of E-W lines. |
| Mean ht | mean camera height for the run, ft above NAVD88, nearest 10 |
| GSD | inches, from the unrounded mean height less the line's mean terrain (Line Plan) |
| Sun el | sun elevation at the middle of the run, whole degrees, no refraction |
| Tilt | largest roll or pitch on any exposure, either sign, 0.1 deg |
| Crab | largest difference between camera heading and line course on any exposure, 0.1 deg. Courses are true 0/180 and 90/270. |
| PDOP | highest on any exposure |
| Sky | from the flight log: CLR clear, FEW, SCT, HAZE |
| Disp | ACC all frames accepted / PAR some stations rejected / REJ all rejected / ABT run broken off, nothing kept |
| Acc fr | frames accepted on that run. A station needs both the RGB and the NIR frame to count. |
| Remarks | abort reason, rejected stations and cause, reflight numbers |
| Line Status tab - one row per planned line |   |
| Status | C = every station has an accepted frame, from one run or several / P = some stations still missing / O = nothing accepted yet |
| Acc sta | stations with at least one accepted frame, counted once |
| Sorties | sorties that supplied the stations counted |
| Completed | date of the sortie that finished the line. Blank until C. |
| Reflights tab |   |
| Number | RF-yy-nn, in order of image review date, then line |
| When issued | for PAR and REJ runs, dated the day of image review. A run aborted and reflown on the same sortie gets none. A line not flown yet gets none, it just shows O on Line Status until it is. |
| Reflight limits | rejected stations plus two more each side, stopping at the end of the line |
| Lat / Lon | planned position of the first and last reflight station, worked out between the line ends on Line Plan (stations are evenly spaced) |
| Status | Open / Closed = reflown and accepted / Flown-part = reflown, some rejected again, new number issued for what is left |
| Archive tab |   |
| Volume | RGB and NIR raw files together, GB (1 GB = 1,000,000,000 bytes) |
| Verified | date the backup copy was checked against the MD5 manifest |
| Retain thru | Dec 31 of the seventh year after the flight |

**Sheet: Sorties**

| Diamond Creek Watershed Joint District No. 117 - Sorties |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sortie | Campaign | Date | Aircraft | Pilot | Sensor operator | Takeoff (UTC) | Land (UTC) | Air time (h) | Base station | Antenna ht (m) | Runs | Line frames | Test frames | Sky | Vis (sm) |
| 25LO-1 | 25LO | 2025-03-11 | C206 | M. Davis | J. Wallace | 15:58 | 17:21 | 1.4 | DHB1 | 1.709 | 6 | 144 | 2 | CLR | 10+ |
| 25LO-2 | 25LO | 2025-03-13 | C206 | M. Davis | J. Wallace | 16:08 | 17:38 | 1.5 | DHB1 | 1.744 | 7 | 173 | 2 | HAZE | 7 |
| 25LO-3 | 25LO | 2025-03-20 | C206 | M. Davis | J. Wallace | 15:53 | 17:47 | 1.9 | DHB1 | 1.685 | 11 | 177 | 2 | CLR | 10+ |
| 25LS-1 | 25LS | 2025-08-19 | C206 | M. Davis | J. Wallace | 15:09 | 16:52 | 1.7 | DHB1 | 1.777 | 8 | 192 | 2 | FEW | 10+ |
| 25LS-2 | 25LS | 2025-08-26 | C206 | M. Davis | J. Wallace | 15:19 | 16:44 | 1.4 | DHB1 | 1.65 | 7 | 139 | 2 | FEW | 10+ |
| 25LS-3 | 25LS | 2025-09-04 | C206 | R. Padilla | J. Wallace | 15:28 | 17:09 | 1.7 | DHB1 | 1.664 | 10 | 171 | 2 | CLR | 10+ |
| 26LO-1 | 26LO | 2026-03-10 | C206 | R. Padilla | L. Evans | 15:57 | 17:45 | 1.8 | DHB1 | 1.638 | 9 | 216 | 2 | HAZE | 6 |
| 26LO-2 | 26LO | 2026-03-17 | C206 | R. Padilla | L. Evans | 15:46 | 17:56 | 2.2 | DHB1 | 1.612 | 12 | 245 | 2 | HAZE | 7 |
| 26LO-3 | 26LO | 2026-03-24 | C206 | R. Padilla | L. Evans | 16:16 | 17:17 | 1 | DHB1 | 1.733 | 3 | 52 | 2 | CLR | 10+ |
| 26LS-1 | 26LS | 2026-08-18 | C206 | R. Padilla | L. Evans | 15:11 | 16:46 | 1.6 | DHB1 | 1.555 | 8 | 174 | 2 | FEW | 10+ |
| 26LS-2 | 26LS | 2026-08-20 | C206 | R. Padilla | L. Evans | 15:32 | 16:53 | 1.4 | DHB1 | 1.795 | 5 | 125 | 2 | FEW | 10+ |
| 26LS-3 | 26LS | 2026-08-27 | C206 | R. Padilla | L. Evans | 15:22 | 16:58 | 1.6 | DHB1 | 1.612 | 9 | 164 | 2 | CLR | 9 |
| 26LS-4 | 26LS | 2026-09-09 | C206 | R. Padilla | L. Evans | 16:01 | 17:04 | 1.1 | DHB1 | 1.566 | 4 | 64 | 2 | FEW | 10+ |

… (more columns in the original file)

**Sheet: Flight Lines**

| Diamond Creek Watershed Joint District No. 117 - Flight Lines |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rec | Campaign | Sortie | Date | Line | Run | Dir | Start (UTC) | End (UTC) | First frame | Last frame | Frames | Sta from | Sta to | Mean ht (ft) | GSD (in) |
| 1 | 25LO | 25LO-1 | 2025-03-11 | A-01 | 1 | N | 16:22 | 16:26 | 3 | 26 | 24 | 1 | 24 | 7900 | 5.91 |
| 2 | 25LO | 25LO-1 | 2025-03-11 | A-02 | 1 | S | 16:30 | 16:34 | 27 | 50 | 24 | 24 | 1 | 7910 | 5.92 |
| 3 | 25LO | 25LO-1 | 2025-03-11 | A-03 | 1 | N | 16:38 | 16:42 | 51 | 74 | 24 | 1 | 24 | 7890 | 5.9 |
| 4 | 25LO | 25LO-1 | 2025-03-11 | A-04 | 1 | S | 16:46 | 16:50 | 75 | 98 | 24 | 24 | 1 | 7930 | 5.93 |
| 5 | 25LO | 25LO-1 | 2025-03-11 | A-05 | 1 | N | 16:54 | 16:57 | 99 | 122 | 24 | 1 | 24 | 7930 | 5.93 |
| 6 | 25LO | 25LO-1 | 2025-03-11 | A-06 | 1 | S | 17:02 | 17:06 | 123 | 146 | 24 | 24 | 1 | 7890 | 5.88 |
| 7 | 25LO | 25LO-2 | 2025-03-13 | A-07 | 1 | N | 16:31 | 16:35 | 3 | 26 | 24 | 1 | 24 | 7900 | 5.89 |
| 8 | 25LO | 25LO-2 | 2025-03-13 | A-08 | 1 | S | 16:38 | 16:43 | 27 | 50 | 24 | 24 | 1 | 7940 | 5.92 |
| 9 | 25LO | 25LO-2 | 2025-03-13 | A-09 | 1 | N | 16:47 | 16:50 | 51 | 74 | 24 | 1 | 24 | 7910 | 5.89 |
| 10 | 25LO | 25LO-2 | 2025-03-13 | A-10 | 1 | S | 16:54 | 16:59 | 75 | 98 | 24 | 24 | 1 | 7960 | 5.93 |
| 11 | 25LO | 25LO-2 | 2025-03-13 | A-11 | 1 | N | 17:03 | 17:06 | 99 | 122 | 24 | 1 | 24 | 7950 | 5.91 |
| 12 | 25LO | 25LO-2 | 2025-03-13 | A-12 | 1 | S | 17:10 | 17:15 | 123 | 146 | 24 | 24 | 1 | 7980 | 5.94 |
| 13 | 25LO | 25LO-2 | 2025-03-13 | X-01 | 1 | W | 17:18 | 17:23 | 147 | 175 | 29 | 29 | 1 | 7920 | 5.91 |
| 14 | 25LO | 25LO-3 | 2025-03-20 | B-01 | 1 | E | 16:15 | 16:18 | 3 | 20 | 18 | 1 | 18 | 7850 | 5.91 |
| 15 | 25LO | 25LO-3 | 2025-03-20 | B-02 | 1 | W | 16:22 | 16:23 | 21 | 24 | 4 | 18 | 15 | 7870 | 5.93 |
| 16 | 25LO | 25LO-3 | 2025-03-20 | B-02 | 2 | W | 16:28 | 16:32 | 25 | 42 | 18 | 18 | 1 | 7850 | 5.9 |
| 17 | 25LO | 25LO-3 | 2025-03-20 | B-03 | 1 | E | 16:35 | 16:38 | 43 | 60 | 18 | 1 | 18 | 7830 | 5.88 |
| 18 | 25LO | 25LO-3 | 2025-03-20 | B-04 | 1 | W | 16:43 | 16:46 | 61 | 78 | 18 | 18 | 1 | 7880 | 5.92 |
| 19 | 25LO | 25LO-3 | 2025-03-20 | B-05 | 1 | E | 16:50 | 16:52 | 79 | 96 | 18 | 1 | 18 | 7850 | 5.89 |
| 20 | 25LO | 25LO-3 | 2025-03-20 | B-06 | 1 | W | 16:56 | 17:00 | 97 | 114 | 18 | 18 | 1 | 7850 | 5.88 |
| 21 | 25LO | 25LO-3 | 2025-03-20 | B-07 | 1 | E | 17:04 | 17:07 | 115 | 132 | 18 | 1 | 18 | 7850 | 5.88 |
| 22 | 25LO | 25LO-3 | 2025-03-20 | B-08 | 1 | W | 17:11 | 17:14 | 133 | 150 | 18 | 18 | 1 | 7860 | 5.89 |
| 23 | 25LO | 25LO-3 | 2025-03-20 | X-02 | 1 | N | 17:19 | 17:22 | 151 | 170 | 20 | 1 | 20 | 7860 | 5.9 |
| 24 | 25LO | 25LO-3 | 2025-03-20 | A-10 | 2 | S | 17:27 | 17:28 | 171 | 179 | 9 | 14 | 6 | 7950 | 5.92 |
| 25 | 25LS | 25LS-1 | 2025-08-19 | A-01 | 1 | N | 15:36 | 15:39 | 3 | 26 | 24 | 1 | 24 | 7860 | 5.88 |
| 26 | 25LS | 25LS-1 | 2025-08-19 | A-02 | 1 | S | 15:43 | 15:47 | 27 | 50 | 24 | 24 | 1 | 7880 | 5.89 |
| 27 | 25LS | 25LS-1 | 2025-08-19 | A-03 | 1 | N | 15:51 | 15:55 | 51 | 74 | 24 | 1 | 24 | 7890 | 5.9 |
| 28 | 25LS | 25LS-1 | 2025-08-19 | A-04 | 1 | S | 15:58 | 16:03 | 75 | 98 | 24 | 24 | 1 | 7880 | 5.88 |
| 29 | 25LS | 25LS-1 | 2025-08-19 | A-05 | 1 | N | 16:07 | 16:11 | 99 | 122 | 24 | 1 | 24 | 7930 | 5.92 |
| 30 | 25LS | 25LS-1 | 2025-08-19 | A-06 | 1 | S | 16:14 | 16:18 | 123 | 146 | 24 | 24 | 1 | 7890 | 5.89 |
| 31 | 25LS | 25LS-1 | 2025-08-19 | A-07 | 1 | N | 16:22 | 16:26 | 147 | 170 | 24 | 1 | 24 | 7900 | 5.89 |
| 32 | 25LS | 25LS-1 | 2025-08-19 | A-08 | 1 | S | 16:30 | 16:34 | 171 | 194 | 24 | 24 | 1 | 7930 | 5.91 |
| 33 | 25LS | 25LS-2 | 2025-08-26 | A-09 | 1 | N | 15:41 | 15:44 | 3 | 26 | 24 | 1 | 24 | 7930 | 5.91 |
| 34 | 25LS | 25LS-2 | 2025-08-26 | A-10 | 1 | S | 15:48 | 15:52 | 27 | 50 | 24 | 24 | 1 | 7950 | 5.92 |
| 35 | 25LS | 25LS-2 | 2025-08-26 | A-11 | 1 | N | 15:56 | 16:00 | 51 | 74 | 24 | 1 | 24 | 7950 | 5.91 |
| 36 | 25LS | 25LS-2 | 2025-08-26 | A-12 | 1 | S | 16:04 | 16:04 | 75 | 79 | 5 | 24 | 20 | 7980 | 5.93 |
| 37 | 25LS | 25LS-2 | 2025-08-26 | A-12 | 2 | S | 16:10 | 16:14 | 80 | 103 | 24 | 24 | 1 | 7950 | 5.91 |
| 38 | 25LS | 25LS-2 | 2025-08-26 | X-01 | 1 | W | 16:18 | 16:23 | 104 | 132 | 29 | 29 | 1 | 7900 | 5.89 |
| 39 | 25LS | 25LS-2 | 2025-08-26 | A-03 | 2 | N | 16:27 | 16:28 | 133 | 141 | 9 | 13 | 21 | 7920 | 5.93 |
| 40 | 25LS | 25LS-3 | 2025-09-04 | B-01 | 1 | E | 15:52 | 15:55 | 3 | 20 | 18 | 1 | 18 | 7860 | 5.92 |
| 41 | 25LS | 25LS-3 | 2025-09-04 | B-02 | 1 | W | 15:58 | 16:01 | 21 | 38 | 18 | 18 | 1 | 7870 | 5.93 |
| 42 | 25LS | 25LS-3 | 2025-09-04 | B-03 | 1 | E | 16:04 | 16:07 | 39 | 56 | 18 | 1 | 18 | 7820 | 5.88 |
| 43 | 25LS | 25LS-3 | 2025-09-04 | B-04 | 1 | W | 16:11 | 16:14 | 57 | 74 | 18 | 18 | 1 | 7860 | 5.91 |
| 44 | 25LS | 25LS-3 | 2025-09-04 | B-05 | 1 | E | 16:17 | 16:20 | 75 | 92 | 18 | 1 | 18 | 7870 | 5.91 |
| 45 | 25LS | 25LS-3 | 2025-09-04 | B-06 | 1 | W | 16:24 | 16:27 | 93 | 110 | 18 | 18 | 1 | 7880 | 5.92 |
| 46 | 25LS | 25LS-3 | 2025-09-04 | B-07 | 1 | E | 16:31 | 16:34 | 111 | 128 | 18 | 1 | 18 | 7900 | 5.93 |
| 47 | 25LS | 25LS-3 | 2025-09-04 | B-08 | 1 | W | 16:38 | 16:41 | 129 | 146 | 18 | 18 | 1 | 7870 | 5.89 |
| 48 | 25LS | 25LS-3 | 2025-09-04 | X-02 | 1 | N | 16:44 | 16:48 | 147 | 166 | 20 | 1 | 20 | 7880 | 5.92 |
| 49 | 25LS | 25LS-3 | 2025-09-04 | A-03 | 3 | S | 16:52 | 16:53 | 167 | 173 | 7 | 23 | 17 | 7930 | 5.93 |
| 50 | 26LO | 26LO-1 | 2026-03-10 | A-01 | 1 | N | 16:20 | 16:24 | 3 | 26 | 24 | 1 | 24 | 7870 | 5.89 |
| 51 | 26LO | 26LO-1 | 2026-03-10 | A-02 | 1 | S | 16:28 | 16:32 | 27 | 50 | 24 | 24 | 1 | 7900 | 5.91 |
| 52 | 26LO | 26LO-1 | 2026-03-10 | A-03 | 1 | N | 16:36 | 16:40 | 51 | 74 | 24 | 1 | 24 | 7890 | 5.9 |
| 53 | 26LO | 26LO-1 | 2026-03-10 | A-04 | 1 | S | 16:44 | 16:49 | 75 | 98 | 24 | 24 | 1 | 7900 | 5.9 |
| 54 | 26LO | 26LO-1 | 2026-03-10 | A-05 | 1 | N | 16:53 | 16:57 | 99 | 122 | 24 | 1 | 24 | 7890 | 5.89 |
| 55 | 26LO | 26LO-1 | 2026-03-10 | A-06 | 1 | S | 17:01 | 17:05 | 123 | 146 | 24 | 24 | 1 | 7910 | 5.91 |
| 56 | 26LO | 26LO-1 | 2026-03-10 | A-07 | 1 | N | 17:09 | 17:13 | 147 | 170 | 24 | 1 | 24 | 7900 | 5.9 |
| 57 | 26LO | 26LO-1 | 2026-03-10 | A-08 | 1 | S | 17:16 | 17:21 | 171 | 194 | 24 | 24 | 1 | 7910 | 5.9 |
| 58 | 26LO | 26LO-1 | 2026-03-10 | A-09 | 1 | N | 17:24 | 17:28 | 195 | 218 | 24 | 1 | 24 | 7920 | 5.89 |

… (41 more rows and more columns in the original file)

**Sheet: Line Status**

| Diamond Creek Watershed Joint District No. 117 - Line Status |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   | 25LO |   |   |   | 25LS |   |   |   | 26LO |   |   |   |
| Line | Block | Stations planned | Length (km) | Status | Acc sta | Sorties | Completed | Status | Acc sta | Sorties | Completed | Status | Acc sta | Sorties | Completed |
| A-01 | A | 24 | 14.7 | C | 24 | 25LO-1 | 2025-03-11 | C | 24 | 25LS-1 | 2025-08-19 | C | 24 | 26LO-1 | 2026-03-10 |
| A-02 | A | 24 | 14.7 | C | 24 | 25LO-1 | 2025-03-11 | C | 24 | 25LS-1 | 2025-08-19 | C | 24 | 26LO-1 | 2026-03-10 |
| A-03 | A | 24 | 14.7 | C | 24 | 25LO-1 | 2025-03-11 | C | 24 | 25LS-1, 25LS-2, 25LS-3 | 2025-09-04 | C | 24 | 26LO-1 | 2026-03-10 |
| A-04 | A | 24 | 14.7 | C | 24 | 25LO-1 | 2025-03-11 | C | 24 | 25LS-1 | 2025-08-19 | C | 24 | 26LO-1 | 2026-03-10 |
| A-05 | A | 24 | 14.7 | C | 24 | 25LO-1 | 2025-03-11 | C | 24 | 25LS-1 | 2025-08-19 | C | 24 | 26LO-1 | 2026-03-10 |
| A-06 | A | 24 | 14.7 | C | 24 | 25LO-1 | 2025-03-11 | C | 24 | 25LS-1 | 2025-08-19 | C | 24 | 26LO-3 | 2026-03-24 |
| A-07 | A | 24 | 14.7 | C | 24 | 25LO-2 | 2025-03-13 | C | 24 | 25LS-1 | 2025-08-19 | C | 24 | 26LO-1 | 2026-03-10 |
| A-08 | A | 24 | 14.7 | C | 24 | 25LO-2 | 2025-03-13 | C | 24 | 25LS-1 | 2025-08-19 | C | 24 | 26LO-1 | 2026-03-10 |
| A-09 | A | 24 | 14.7 | C | 24 | 25LO-2 | 2025-03-13 | C | 24 | 25LS-2 | 2025-08-26 | C | 24 | 26LO-1 | 2026-03-10 |
| A-10 | A | 24 | 14.7 | C | 24 | 25LO-2, 25LO-3 | 2025-03-20 | C | 24 | 25LS-2 | 2025-08-26 | C | 24 | 26LO-2 | 2026-03-17 |
| A-11 | A | 24 | 14.7 | C | 24 | 25LO-2 | 2025-03-13 | C | 24 | 25LS-2 | 2025-08-26 | C | 24 | 26LO-2 | 2026-03-17 |
| A-12 | A | 24 | 14.7 | C | 24 | 25LO-2 | 2025-03-13 | C | 24 | 25LS-2 | 2025-08-26 | C | 24 | 26LO-2 | 2026-03-17 |
| B-01 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2 | 2026-03-17 |
| B-02 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2 | 2026-03-17 |
| B-03 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2 | 2026-03-17 |
| B-04 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2 | 2026-03-17 |
| B-05 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2 | 2026-03-17 |
| B-06 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2 | 2026-03-17 |
| B-07 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2, 26LO-3 | 2026-03-24 |
| B-08 | B | 18 | 10.9 | C | 18 | 25LO-3 | 2025-03-20 | C | 18 | 25LS-3 | 2025-09-04 | C | 18 | 26LO-2 | 2026-03-17 |
| X-01 | X | 29 | 17.9 | C | 29 | 25LO-2 | 2025-03-13 | C | 29 | 25LS-2 | 2025-08-26 | C | 29 | 26LO-2 | 2026-03-17 |
| X-02 | X | 20 | 12.1 | C | 20 | 25LO-3 | 2025-03-20 | C | 20 | 25LS-3 | 2025-09-04 | C | 20 | 26LO-3 | 2026-03-24 |
| Total stations |   | 481 | 293.6 |   | 481 |   |   |   | 481 |   |   |   | 481 |   |   |
| % of stations |   |   |   |   | 1 |   |   |   | 1 |   |   |   | 1 |   |   |
| Lines complete |   |   |   |   | 22 |   |   |   | 22 |   |   |   | 22 |   |   |

… (more columns in the original file)

**Sheet: Reflights**

| Diamond Creek Watershed Joint District No. 117 - Reflights |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Number | Campaign | Line | From sortie | Rejected sta | Reason | Reflight from sta | Reflight to sta | Exposures | From lat | From lon | To lat | To lon | Issued | Status | Reflown on |
| RF-25-01 | 25LO | A-10 | 25LO-2 | 08-12 | burn smoke | 6 | 14 | 9 | 37.9108 | -97.0112 | 37.9568 | -97.0112 | 2025-03-18 | Closed | 25LO-3 |
| RF-25-02 | 25LS | A-03 | 25LS-1 | 15-19 | cloud shadow | 13 | 21 | 9 | 37.9511 | -97.13 | 37.9971 | -97.13 | 2025-08-22 | Flown-part | 25LS-2 |
| RF-25-03 | 25LS | A-03 | 25LS-2 | 19-21 | cloud shadow | 17 | 23 | 7 | 37.9741 | -97.13 | 38.0087 | -97.13 | 2025-08-29 | Closed | 25LS-3 |
| RF-26-01 | 26LO | A-06 | 26LO-1 | 01-24 | burn smoke, whole line | 1 | 24 | 24 | 37.882 | -97.0791 | 38.0144 | -97.0791 | 2026-03-13 | Closed | 26LO-3 |
| RF-26-02 | 26LO | B-07 | 26LO-2 | 10-13 | burn smoke | 8 | 15 | 8 | 37.8495 | -97.0511 | 37.8495 | -97.0003 | 2026-03-20 | Closed | 26LO-3 |
| RF-26-03 | 26LS | A-04 | 26LS-1 | 18-22 | cloud shadow | 16 | 24 | 9 | 37.9684 | -97.1131 | 38.0144 | -97.1131 | 2026-08-21 | Closed | 26LS-4 |
| RF-26-04 | 26LS | A-09 | 26LS-2 | 01-24 | cloud shadow, whole line | 1 | 24 | 24 | 37.882 | -97.0282 | 38.0144 | -97.0282 | 2026-08-24 | Closed | 26LS-4 |
| RF-26-05 | 26LS | B-03 | 26LS-3 | 09-11 | NIR frames not written | 7 | 13 | 7 | 37.7959 | -97.0584 | 37.7959 | -97.0148 | 2026-08-31 | Open |   |
| RF-26-06 | 26LS | B-06 | 26LS-3 | 01-05 | dust/haze | 1 | 7 | 7 | 37.8361 | -97.102 | 37.8361 | -97.0584 | 2026-08-31 | Flown-part | 26LS-4 |
| RF-26-07 | 26LS | B-06 | 26LS-4 | 04-05 | cloud shadow | 2 | 7 | 6 | 37.8361 | -97.0947 | 37.8361 | -97.0584 | 2026-09-11 | Open |   |

… (more columns in the original file)

**Sheet: Archive**

| Diamond Creek Watershed Joint District No. 117 - Archive |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sortie | Raw folder | RGB files | NIR files | Volume (GB) | Event file | Trajectory file | Base RINEX | MD5 manifest | Primary drive | Backup drive | Verified | Retain thru |
| 25LO-1 | \\25LO\\25LO-1\\RAW | 146 | 146 | 43.8 | 25LO-1\_events.txt | 25LO-1\_sbet.out | DHB10700.25o | 25LO-1.md5 | CAS-03 | CAS-04 | 2025-03-12 | 2032-12-31 |
| 25LO-2 | \\25LO\\25LO-2\\RAW | 175 | 175 | 52.5 | 25LO-2\_events.txt | 25LO-2\_sbet.out | DHB10720.25o | 25LO-2.md5 | CAS-03 | CAS-04 | 2025-03-14 | 2032-12-31 |
| 25LO-3 | \\25LO\\25LO-3\\RAW | 179 | 179 | 53.7 | 25LO-3\_events.txt | 25LO-3\_sbet.out | DHB10790.25o | 25LO-3.md5 | CAS-03 | CAS-04 | 2025-03-21 | 2032-12-31 |
| 25LS-1 | \\25LS\\25LS-1\\RAW | 194 | 194 | 58.2 | 25LS-1\_events.txt | 25LS-1\_sbet.out | DHB12310.25o | 25LS-1.md5 | CAS-03 | CAS-04 | 2025-08-20 | 2032-12-31 |
| 25LS-2 | \\25LS\\25LS-2\\RAW | 141 | 141 | 42.4 | 25LS-2\_events.txt | 25LS-2\_sbet.out | DHB12380.25o | 25LS-2.md5 | CAS-03 | CAS-04 | 2025-08-27 | 2032-12-31 |
| 25LS-3 | \\25LS\\25LS-3\\RAW | 173 | 173 | 51.9 | 25LS-3\_events.txt | 25LS-3\_sbet.out | DHB12470.25o | 25LS-3.md5 | CAS-03 | CAS-04 | 2025-09-05 | 2032-12-31 |
| 26LO-1 | \\26LO\\26LO-1\\RAW | 218 | 218 | 65.5 | 26LO-1\_events.txt | 26LO-1\_sbet.out | DHB10690.26o | 26LO-1.md5 | CAS-05 | CAS-06 | 2026-03-11 | 2033-12-31 |
| 26LO-2 | \\26LO\\26LO-2\\RAW | 247 | 247 | 74.1 | 26LO-2\_events.txt | 26LO-2\_sbet.out | DHB10760.26o | 26LO-2.md5 | CAS-05 | CAS-06 | 2026-03-18 | 2033-12-31 |
| 26LO-3 | \\26LO\\26LO-3\\RAW | 54 | 54 | 16.2 | 26LO-3\_events.txt | 26LO-3\_sbet.out | DHB10830.26o | 26LO-3.md5 | CAS-05 | CAS-06 | 2026-03-25 | 2033-12-31 |
| 26LS-1 | \\26LS\\26LS-1\\RAW | 176 | 176 | 52.9 | 26LS-1\_events.txt | 26LS-1\_sbet.out | DHB12300.26o | 26LS-1.md5 | CAS-07 | CAS-08 | 2026-08-19 | 2033-12-31 |
| 26LS-2 | \\26LS\\26LS-2\\RAW | 127 | 127 | 38.1 | 26LS-2\_events.txt | 26LS-2\_sbet.out | DHB12320.26o | 26LS-2.md5 | CAS-07 | CAS-08 | 2026-08-21 | 2033-12-31 |
| 26LS-3 | \\26LS\\26LS-3\\RAW | 166 | 163 | 49.4 | 26LS-3\_events.txt | 26LS-3\_sbet.out | DHB12390.26o | 26LS-3.md5 | CAS-07 | CAS-08 | 2026-08-28 | 2033-12-31 |
| 26LS-4 | \\26LS\\26LS-4\\RAW | 66 | 66 | 19.8 | 26LS-4\_events.txt | 26LS-4\_sbet.out | DHB12520.26o | 26LS-4.md5 | CAS-07 | CAS-08 | 2026-09-10 | 2033-12-31 |

**Sheet: Line Plan**

| Diamond Creek Watershed Joint District No. 117 - Line Plan |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Line | Block | Stations | Sta 1 lat | Sta 1 lon | Last sta lat | Last sta lon | Length (km) | Mean terrain (ft) | Planned ht (ft) |
| A-01 | A | 24 | 37.882 | -97.164 | 38.0144 | -97.164 | 14.7 | 1345 | 7890 |
| A-02 | A | 24 | 37.882 | -97.147 | 38.0144 | -97.147 | 14.7 | 1348 | 7890 |
| A-03 | A | 24 | 37.882 | -97.13 | 38.0144 | -97.13 | 14.7 | 1352 | 7900 |
| A-04 | A | 24 | 37.882 | -97.1131 | 38.0144 | -97.1131 | 14.7 | 1357 | 7900 |
| A-05 | A | 24 | 37.882 | -97.0961 | 38.0144 | -97.0961 | 14.7 | 1361 | 7910 |
| A-06 | A | 24 | 37.882 | -97.0791 | 38.0144 | -97.0791 | 14.7 | 1366 | 7910 |
| A-07 | A | 24 | 37.882 | -97.0622 | 38.0144 | -97.0622 | 14.7 | 1372 | 7920 |
| A-08 | A | 24 | 37.882 | -97.0452 | 38.0144 | -97.0452 | 14.7 | 1378 | 7920 |
| A-09 | A | 24 | 37.882 | -97.0282 | 38.0144 | -97.0282 | 14.7 | 1385 | 7930 |
| A-10 | A | 24 | 37.882 | -97.0112 | 38.0144 | -97.0112 | 14.7 | 1391 | 7940 |
| A-11 | A | 24 | 37.882 | -96.9943 | 38.0144 | -96.9943 | 14.7 | 1398 | 7940 |
| A-12 | A | 24 | 37.882 | -96.9773 | 38.0144 | -96.9773 | 14.7 | 1404 | 7950 |
| B-01 | B | 18 | 37.769 | -97.102 | 37.769 | -96.9785 | 10.9 | 1298 | 7840 |
| B-02 | B | 18 | 37.7824 | -97.102 | 37.7824 | -96.9785 | 10.9 | 1303 | 7850 |
| B-03 | B | 18 | 37.7959 | -97.102 | 37.7959 | -96.9785 | 10.9 | 1309 | 7850 |
| B-04 | B | 18 | 37.8093 | -97.102 | 37.8093 | -96.9785 | 10.9 | 1314 | 7860 |
| B-05 | B | 18 | 37.8227 | -97.102 | 37.8227 | -96.9785 | 10.9 | 1320 | 7870 |
| B-06 | B | 18 | 37.8361 | -97.102 | 37.8361 | -96.9785 | 10.9 | 1326 | 7870 |
| B-07 | B | 18 | 37.8495 | -97.102 | 37.8495 | -96.9785 | 10.9 | 1331 | 7880 |
| B-08 | B | 18 | 37.863 | -97.102 | 37.863 | -96.9785 | 10.9 | 1337 | 7880 |
| X-01 | X | 29 | 37.9482 | -97.168 | 37.9482 | -96.9642 | 17.9 | 1372 | 7920 |
| X-02 | X | 20 | 37.766 | -97.0402 | 37.8754 | -97.0402 | 12.1 | 1318 | 7860 |

**Sheet: Revisions**

| Diamond Creek Watershed Joint District No. 117 - Revisions |   |   |   |
|---|---|---|---|
| Rev | Date | By | What was added |
| 1 | 2025-04-02 | C. Brooks | Register set up. 25LO, sorties 1-3, Rec 1-24 |
| 2 | 2025-09-16 | C. Brooks | 25LS, sorties 1-3, Rec 25-49 |
| 3 | 2026-04-06 | C. Brooks | 26LO, sorties 1-3, Rec 50-73 |
| 4 | 2026-09-15 |   | 26LS, sorties 1-4, Rec 74-99 |
