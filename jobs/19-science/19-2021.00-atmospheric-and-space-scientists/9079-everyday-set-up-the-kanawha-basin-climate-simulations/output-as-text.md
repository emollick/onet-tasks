# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Run\_Schedule.xlsx

[Open the file](output/26-0417_Run_Schedule.xlsx) · Excel workbook, 434 KB

**Sheet: Summary**

| Kanawha Basin downscaling: domains and run schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Project 26-0417, Task 3. Client: New–Kanawha Flood Resilience District. Prepared by Coalsmouth Consulting Engineers, Inc. |   |   |   |   |   |   |
| Basis: Simulation Plan SP-01 Rev 1 (approved 11 September 2026) and HPC Notice 2026-14. |   |   |   |   |   |   |
| Four chains of 22 three-month jobs run side by side from 28 September. All finish in mid-October, about two weeks before the 30 October date, within the core-hour and storage allocations. |   |   |   |   |   |   |
| Plan against limits |   |   |   |   |   |   |
| Item | Planned | Limit | Margin |   |   |   |
| First jobs start (local time) | 2026-09-28 06:00 | 2026-09-28 06:00 |   |   |   |   |
| Last job finishes (local time) | 2026-10-15 07:54 | 2026-10-30 | 15.6708 |   |   |   |
| Longest expected job | 16.8 | 19.2 | 2.4 |   |   |   |
| Jobs running at one time | 4 | 4 |   |   |   |   |
| Core-hours | 141235 | 180000 | 38764.8 |   |   |   |
| Storage, model output and restarts | 13.5485 | 20 | 6.4515 |   |   |   |
| D02 edge to basin extent, smallest | 203.787 | 200 | 3.787 |   |   |   |
| D01 edge to D02 edge, smallest | 600 | 600 | 0 |   |   |   |
| Chains |   |   |   |   |   |   |
| Chain | Model period (00 UTC) | Water years analyzed | Jobs | First job starts | Last job finishes | Run time, h |
| CTL-A, recent climate | 1 Apr 2010 to 1 Oct 2015 | 2011–2015 | 22 | 2026-09-28 06:00 | 2026-10-15 07:42 | 367.7 |
| CTL-B, recent climate | 1 Apr 2015 to 1 Oct 2020 | 2016–2020 | 22 | 2026-09-28 06:00 | 2026-10-15 07:54 | 367.9 |
| PGW-A, warmer climate | 1 Apr 2010 to 1 Oct 2015 | 2011–2015 | 22 | 2026-09-28 06:00 | 2026-10-15 07:42 | 367.7 |
| PGW-B, warmer climate | 1 Apr 2015 to 1 Oct 2020 | 2016–2020 | 22 | 2026-09-28 06:00 | 2026-10-15 07:54 | 367.9 |
| Assumptions |   |   |   |   |   |   |
| 1. Planned dates are local time in Charleston. They allow 2 hours in the queue between jobs of a chain and none before the first. |   |   |   |   |   |   |
| 2. All four chains start together. This needs the WPS output, the warmer-climate input files and the first real.exe runs to be ready before 06:00 on 28 September. The cluster is closed from 18:00 on 25 September. |   |   |   |   |   |   |
| 3. Run times come from one pilot day (23 June 2016), scaled to the production grid, plus 5 percent. Preparing input with real.exe was not timed in the pilot and is not included in the run times or core-hours. |   |   |   |   |   |   |
| 4. No reruns are included. The first two jobs of each chain are soil moisture spin-up. Their output is kept but not analyzed. |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |
| Segment schedule | One row per job, 88 jobs, with planned start and finish |   |   |   |   |   |
| Domains | Grid definition and clearances |   |   |   |   |   |
| Domain map | Both domains, the basin extent and the clearances |   |   |   |   |   |
| Run time | Scaling from the pilot, job length and core-hours |   |   |   |   |   |
| Storage | Output, restart and input volumes |   |   |   |   |   |
| Settings | Model settings changed from the pilot, with plan sections |   |   |   |   |   |

**Sheet: Segment schedule**

| Chain | Job | Start (UTC) | End (UTC) | Restart | Expected wall-clock (h) | Planned start (local) | Planned finish (local) | Model days | Core-hours | Use |
|---|---|---|---|---|---|---|---|---|---|---|
| CTL-A | 1 | 2010-04-01 | 2010-07-01 | .false. | 16.7 | 2026-09-28 06:00 | 2026-09-28 22:42 | 91 | 1603.2 | Soil moisture spin-up |
| CTL-A | 2 | 2010-07-01 | 2010-10-01 | .true. | 16.8 | 2026-09-29 00:42 | 2026-09-29 17:30 | 92 | 1612.8 | Soil moisture spin-up |
| CTL-A | 3 | 2010-10-01 | 2011-01-01 | .true. | 16.8 | 2026-09-29 19:30 | 2026-09-30 12:18 | 92 | 1612.8 | Analysis, WY 2011 |
| CTL-A | 4 | 2011-01-01 | 2011-04-01 | .true. | 16.5 | 2026-09-30 14:18 | 2026-10-01 06:48 | 90 | 1584 | Analysis, WY 2011 |
| CTL-A | 5 | 2011-04-01 | 2011-07-01 | .true. | 16.7 | 2026-10-01 08:48 | 2026-10-02 01:30 | 91 | 1603.2 | Analysis, WY 2011 |
| CTL-A | 6 | 2011-07-01 | 2011-10-01 | .true. | 16.8 | 2026-10-02 03:30 | 2026-10-02 20:18 | 92 | 1612.8 | Analysis, WY 2011 |
| CTL-A | 7 | 2011-10-01 | 2012-01-01 | .true. | 16.8 | 2026-10-02 22:18 | 2026-10-03 15:06 | 92 | 1612.8 | Analysis, WY 2012 |
| CTL-A | 8 | 2012-01-01 | 2012-04-01 | .true. | 16.7 | 2026-10-03 17:06 | 2026-10-04 09:48 | 91 | 1603.2 | Analysis, WY 2012 |
| CTL-A | 9 | 2012-04-01 | 2012-07-01 | .true. | 16.7 | 2026-10-04 11:48 | 2026-10-05 04:30 | 91 | 1603.2 | Analysis, WY 2012 |
| CTL-A | 10 | 2012-07-01 | 2012-10-01 | .true. | 16.8 | 2026-10-05 06:30 | 2026-10-05 23:18 | 92 | 1612.8 | Analysis, WY 2012 |
| CTL-A | 11 | 2012-10-01 | 2013-01-01 | .true. | 16.8 | 2026-10-06 01:18 | 2026-10-06 18:06 | 92 | 1612.8 | Analysis, WY 2013 |
| CTL-A | 12 | 2013-01-01 | 2013-04-01 | .true. | 16.5 | 2026-10-06 20:06 | 2026-10-07 12:36 | 90 | 1584 | Analysis, WY 2013 |
| CTL-A | 13 | 2013-04-01 | 2013-07-01 | .true. | 16.7 | 2026-10-07 14:36 | 2026-10-08 07:18 | 91 | 1603.2 | Analysis, WY 2013 |
| CTL-A | 14 | 2013-07-01 | 2013-10-01 | .true. | 16.8 | 2026-10-08 09:18 | 2026-10-09 02:06 | 92 | 1612.8 | Analysis, WY 2013 |
| CTL-A | 15 | 2013-10-01 | 2014-01-01 | .true. | 16.8 | 2026-10-09 04:06 | 2026-10-09 20:54 | 92 | 1612.8 | Analysis, WY 2014 |
| CTL-A | 16 | 2014-01-01 | 2014-04-01 | .true. | 16.5 | 2026-10-09 22:54 | 2026-10-10 15:24 | 90 | 1584 | Analysis, WY 2014 |
| CTL-A | 17 | 2014-04-01 | 2014-07-01 | .true. | 16.7 | 2026-10-10 17:24 | 2026-10-11 10:06 | 91 | 1603.2 | Analysis, WY 2014 |
| CTL-A | 18 | 2014-07-01 | 2014-10-01 | .true. | 16.8 | 2026-10-11 12:06 | 2026-10-12 04:54 | 92 | 1612.8 | Analysis, WY 2014 |
| CTL-A | 19 | 2014-10-01 | 2015-01-01 | .true. | 16.8 | 2026-10-12 06:54 | 2026-10-12 23:42 | 92 | 1612.8 | Analysis, WY 2015 |
| CTL-A | 20 | 2015-01-01 | 2015-04-01 | .true. | 16.5 | 2026-10-13 01:42 | 2026-10-13 18:12 | 90 | 1584 | Analysis, WY 2015 |
| CTL-A | 21 | 2015-04-01 | 2015-07-01 | .true. | 16.7 | 2026-10-13 20:12 | 2026-10-14 12:54 | 91 | 1603.2 | Analysis, WY 2015 |
| CTL-A | 22 | 2015-07-01 | 2015-10-01 | .true. | 16.8 | 2026-10-14 14:54 | 2026-10-15 07:42 | 92 | 1612.8 | Analysis, WY 2015 |
| CTL-B | 1 | 2015-04-01 | 2015-07-01 | .false. | 16.7 | 2026-09-28 06:00 | 2026-09-28 22:42 | 91 | 1603.2 | Soil moisture spin-up |
| CTL-B | 2 | 2015-07-01 | 2015-10-01 | .true. | 16.8 | 2026-09-29 00:42 | 2026-09-29 17:30 | 92 | 1612.8 | Soil moisture spin-up |
| CTL-B | 3 | 2015-10-01 | 2016-01-01 | .true. | 16.8 | 2026-09-29 19:30 | 2026-09-30 12:18 | 92 | 1612.8 | Analysis, WY 2016 |
| CTL-B | 4 | 2016-01-01 | 2016-04-01 | .true. | 16.7 | 2026-09-30 14:18 | 2026-10-01 07:00 | 91 | 1603.2 | Analysis, WY 2016 |
| CTL-B | 5 | 2016-04-01 | 2016-07-01 | .true. | 16.7 | 2026-10-01 09:00 | 2026-10-02 01:42 | 91 | 1603.2 | Analysis, WY 2016 |
| CTL-B | 6 | 2016-07-01 | 2016-10-01 | .true. | 16.8 | 2026-10-02 03:42 | 2026-10-02 20:30 | 92 | 1612.8 | Analysis, WY 2016 |
| CTL-B | 7 | 2016-10-01 | 2017-01-01 | .true. | 16.8 | 2026-10-02 22:30 | 2026-10-03 15:18 | 92 | 1612.8 | Analysis, WY 2017 |
| CTL-B | 8 | 2017-01-01 | 2017-04-01 | .true. | 16.5 | 2026-10-03 17:18 | 2026-10-04 09:48 | 90 | 1584 | Analysis, WY 2017 |
| CTL-B | 9 | 2017-04-01 | 2017-07-01 | .true. | 16.7 | 2026-10-04 11:48 | 2026-10-05 04:30 | 91 | 1603.2 | Analysis, WY 2017 |
| CTL-B | 10 | 2017-07-01 | 2017-10-01 | .true. | 16.8 | 2026-10-05 06:30 | 2026-10-05 23:18 | 92 | 1612.8 | Analysis, WY 2017 |
| CTL-B | 11 | 2017-10-01 | 2018-01-01 | .true. | 16.8 | 2026-10-06 01:18 | 2026-10-06 18:06 | 92 | 1612.8 | Analysis, WY 2018 |
| CTL-B | 12 | 2018-01-01 | 2018-04-01 | .true. | 16.5 | 2026-10-06 20:06 | 2026-10-07 12:36 | 90 | 1584 | Analysis, WY 2018 |
| CTL-B | 13 | 2018-04-01 | 2018-07-01 | .true. | 16.7 | 2026-10-07 14:36 | 2026-10-08 07:18 | 91 | 1603.2 | Analysis, WY 2018 |
| CTL-B | 14 | 2018-07-01 | 2018-10-01 | .true. | 16.8 | 2026-10-08 09:18 | 2026-10-09 02:06 | 92 | 1612.8 | Analysis, WY 2018 |
| CTL-B | 15 | 2018-10-01 | 2019-01-01 | .true. | 16.8 | 2026-10-09 04:06 | 2026-10-09 20:54 | 92 | 1612.8 | Analysis, WY 2019 |
| CTL-B | 16 | 2019-01-01 | 2019-04-01 | .true. | 16.5 | 2026-10-09 22:54 | 2026-10-10 15:24 | 90 | 1584 | Analysis, WY 2019 |
| CTL-B | 17 | 2019-04-01 | 2019-07-01 | .true. | 16.7 | 2026-10-10 17:24 | 2026-10-11 10:06 | 91 | 1603.2 | Analysis, WY 2019 |
| CTL-B | 18 | 2019-07-01 | 2019-10-01 | .true. | 16.8 | 2026-10-11 12:06 | 2026-10-12 04:54 | 92 | 1612.8 | Analysis, WY 2019 |
| CTL-B | 19 | 2019-10-01 | 2020-01-01 | .true. | 16.8 | 2026-10-12 06:54 | 2026-10-12 23:42 | 92 | 1612.8 | Analysis, WY 2020 |
| CTL-B | 20 | 2020-01-01 | 2020-04-01 | .true. | 16.7 | 2026-10-13 01:42 | 2026-10-13 18:24 | 91 | 1603.2 | Analysis, WY 2020 |
| CTL-B | 21 | 2020-04-01 | 2020-07-01 | .true. | 16.7 | 2026-10-13 20:24 | 2026-10-14 13:06 | 91 | 1603.2 | Analysis, WY 2020 |
| CTL-B | 22 | 2020-07-01 | 2020-10-01 | .true. | 16.8 | 2026-10-14 15:06 | 2026-10-15 07:54 | 92 | 1612.8 | Analysis, WY 2020 |
| PGW-A | 1 | 2010-04-01 | 2010-07-01 | .false. | 16.7 | 2026-09-28 06:00 | 2026-09-28 22:42 | 91 | 1603.2 | Soil moisture spin-up |
| PGW-A | 2 | 2010-07-01 | 2010-10-01 | .true. | 16.8 | 2026-09-29 00:42 | 2026-09-29 17:30 | 92 | 1612.8 | Soil moisture spin-up |
| PGW-A | 3 | 2010-10-01 | 2011-01-01 | .true. | 16.8 | 2026-09-29 19:30 | 2026-09-30 12:18 | 92 | 1612.8 | Analysis, WY 2011 |
| PGW-A | 4 | 2011-01-01 | 2011-04-01 | .true. | 16.5 | 2026-09-30 14:18 | 2026-10-01 06:48 | 90 | 1584 | Analysis, WY 2011 |
| PGW-A | 5 | 2011-04-01 | 2011-07-01 | .true. | 16.7 | 2026-10-01 08:48 | 2026-10-02 01:30 | 91 | 1603.2 | Analysis, WY 2011 |
| PGW-A | 6 | 2011-07-01 | 2011-10-01 | .true. | 16.8 | 2026-10-02 03:30 | 2026-10-02 20:18 | 92 | 1612.8 | Analysis, WY 2011 |
| PGW-A | 7 | 2011-10-01 | 2012-01-01 | .true. | 16.8 | 2026-10-02 22:18 | 2026-10-03 15:06 | 92 | 1612.8 | Analysis, WY 2012 |
| PGW-A | 8 | 2012-01-01 | 2012-04-01 | .true. | 16.7 | 2026-10-03 17:06 | 2026-10-04 09:48 | 91 | 1603.2 | Analysis, WY 2012 |
| PGW-A | 9 | 2012-04-01 | 2012-07-01 | .true. | 16.7 | 2026-10-04 11:48 | 2026-10-05 04:30 | 91 | 1603.2 | Analysis, WY 2012 |
| PGW-A | 10 | 2012-07-01 | 2012-10-01 | .true. | 16.8 | 2026-10-05 06:30 | 2026-10-05 23:18 | 92 | 1612.8 | Analysis, WY 2012 |
| PGW-A | 11 | 2012-10-01 | 2013-01-01 | .true. | 16.8 | 2026-10-06 01:18 | 2026-10-06 18:06 | 92 | 1612.8 | Analysis, WY 2013 |
| PGW-A | 12 | 2013-01-01 | 2013-04-01 | .true. | 16.5 | 2026-10-06 20:06 | 2026-10-07 12:36 | 90 | 1584 | Analysis, WY 2013 |
| PGW-A | 13 | 2013-04-01 | 2013-07-01 | .true. | 16.7 | 2026-10-07 14:36 | 2026-10-08 07:18 | 91 | 1603.2 | Analysis, WY 2013 |
| PGW-A | 14 | 2013-07-01 | 2013-10-01 | .true. | 16.8 | 2026-10-08 09:18 | 2026-10-09 02:06 | 92 | 1612.8 | Analysis, WY 2013 |
| PGW-A | 15 | 2013-10-01 | 2014-01-01 | .true. | 16.8 | 2026-10-09 04:06 | 2026-10-09 20:54 | 92 | 1612.8 | Analysis, WY 2014 |

… (29 more rows in the original file)

**Sheet: Domains**

| Model domains and clearances |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Lambert conformal; distances measured on the model grid, spherical earth of radius 6,370 km as in WPS. |   |   |   |   |   |   |
| 1. Basin extent (kanawha\_subbasin\_extents.csv) |   |   |   |   |   |   |
| Subbasin | HUC8 | South, °N | North, °N | West, °E | East, °E |   |
| Upper New | 05050001 | 36.1 | 37.25 | -81.8 | -80.3 |   |
| Middle New | 05050002 | 36.85 | 37.75 | -81.6 | -80.15 |   |
| Greenbrier | 05050003 | 37.5 | 38.75 | -80.9 | -79.65 |   |
| Lower New | 05050004 | 37.5 | 38.25 | -81.35 | -80.75 |   |
| Gauley | 05050005 | 37.9 | 38.65 | -81.25 | -80.05 |   |
| Upper Kanawha | 05050006 | 37.9 | 38.45 | -81.7 | -81.1 |   |
| Elk | 05050007 | 38.25 | 38.9 | -81.7 | -80 |   |
| Lower Kanawha | 05050008 | 38.2 | 38.9 | -82.2 | -81.35 |   |
| Coal | 05050009 | 37.7 | 38.45 | -82 | -81.2 |   |
| Overall extent |   | 36.1 | 38.9 | -82.2 | -79.65 |   |
| Middle of the extent = projection center | latitude | 37.5 | longitude | -80.925 |   |   |
| 2. Grid definition |   |   |   |   |   |   |
| Item | D01 | D02 |   | Projection |   |   |
| Grid spacing, km | 12 | 4 |   | True latitude 1 |   | 33 |
| Ratio to parent | 1 | 3 |   | True latitude 2 |   | 42 |
| Grid points west–east (e\_we) | 154 | 160 |   | Standard longitude |   | -80.925 |
| Grid points south–north (e\_sn) | 161 | 181 |   | Cone constant n |   | 0.6094 |
| Start in parent, west–east (i\_parent\_start) | 1 | 51 |   | Radius at center latitude, km |   | 8267.42 |
| Start in parent, south–north (j\_parent\_start) | 1 | 51 |   |   |   |   |
| Time step, s | 60 | 20 |   |   |   |   |
| Cells west–east | 153 | 159 |   |   |   |   |
| Cells south–north | 160 | 180 |   |   |   |   |
| Width west–east, km | 1836 | 636 |   |   |   |   |
| Height south–north, km | 1920 | 720 |   |   |   |   |
| Vertical levels (top 50 hPa) | 50 | 50 |   |   |   |   |
| 3. Basin extent on the model grid (km from the domain center) |   |   |   |   |   |   |
| Point on the extent | Latitude, °N | Longitude, °E | x, km | y, km |   |   |
| Southwest corner | 36.1 | -82.2 | -114.213 | -154.411 |   |   |
| South side, middle | 36.1 | -80.925 | 0 | -155.185 |   |   |
| Southeast corner | 36.1 | -79.65 | 114.213 | -154.411 |   |   |
| Northwest corner | 38.9 | -82.2 | -110.004 | 155.928 |   |   |
| North side, middle | 38.9 | -80.925 | 0 | 155.183 |   |   |
| Northeast corner | 38.9 | -79.65 | 110.004 | 155.928 |   |   |
| 4. Clearances achieved |   |   |   |   |   |   |
| Clearance, km | West | East | South | North | Required | Met |
| D02 edge to the basin extent (smallest on that side) | 203.787 | 203.787 | 204.815 | 204.072 | 200 | yes |
| D01 edge to the D02 edge | 600 | 600 | 600 | 600 | 600 | yes |
| If D02 were one parent cell smaller in each direction | 197.787 | 197.787 | 198.815 | 198.072 | 200 | no |
| D02 to basin extent over the ground, along the center lines | 204.4 | 204.4 | 205.3 | 204.5 |   |   |
| D01 to D02 over the ground, along the center lines | 601.8 | 601.8 | 598.5 | 598.3 |   |   |
| D02 must cover whole parent cells, so its size changes in 12 km steps, and one step smaller would not meet 200 km. D02 is exactly centered in D01: 50 parent cells of 12 km lie outside it on every side. The projection stretches distances slightly away from its true latitudes, so 600 km on the grid … |   |   |   |   |   |   |

**Sheet: Domain map**

- Map of the model domains and the Kanawha basin

**Sheet: Run time**

| Run time and core-hours |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue figures are inputs from the pilot, the plan or the HPC notice. Everything else is calculated from them. |   |   |   |   |   |   |   |
| 1. Pilot timing, model day 23 June 2016 (job 118204, 2 nodes, 96 ranks) |   |   |   |   |   |   |   |
| Quantity | D01 | D02 | Whole model |   |   |   |   |
| Sum of "Timing for main" lines, s per model day | 274.823 | 240.635 |   |   |   |   |   |
| Time spent in the domain itself, s per model day | 34.1881 | 240.635 | 274.823 |   |   |   |   |
| Horizontal grid cells, pilot (west–east × south–north) | 9801 | 14400 |   |   |   |   |   |
| Model layers, pilot (levels less one) | 44 | 44 |   |   |   |   |   |
| Horizontal grid cells, production | 24480 | 28620 |   |   |   |   |   |
| Model layers, production | 49 | 49 |   |   |   |   |   |
| Scale factor, production / pilot | 2.7815 | 2.2134 |   |   |   |   |   |
| Production time before allowance, s per model day | 95.0955 | 532.61 | 627.705 |   |   |   |   |
| Allowance for spectral nudging and extra input/output |   |   | 0.05 |   |   |   |   |
| Production time, s per model day |   |   | 659.09 |   |   |   |   |
| Each D01 line in the WRF log already includes the three D02 steps inside it, so the D01 total is the whole run time. Time steps and rank count are the same as in the pilot. Cross-check: the pilot output files were written about 4.5 minutes per model day apart, against 4.6 minutes from the log. |   |   |   |   |   |   |   |
| 2. Choice of job length |   |   |   |   |   |   |   |
| Calendar months per job | Longest job, model days | Expected run time, h | Planning limit, h | Within limit | Divides 66-month chain | Jobs per chain | Result |
| 1 | 31 | 5.6755 | 19.2 | yes | yes | 66 | shorter than needed |
| 2 | 62 | 11.351 | 19.2 | yes | yes | 33 | shorter than needed |
| 3 | 92 | 16.8434 | 19.2 | yes | yes | 22 | selected |
| 4 | 122 | 22.3358 | 19.2 | no | no | n/a | not usable |
| 6 | 183 | 33.5038 | 19.2 | no | yes | 11 | not usable |
| 3. Allocation and planning inputs (HPC Notice 2026-14 and plan section 8) |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   |
| Calendar months per job | 3 |   |   |   |   |   |   |
| Nodes per job | 2 |   |   |   |   |   |   |
| Cores per node | 48 |   |   |   |   |   |   |
| Queue wait between jobs of a chain, h | 2 |   |   |   |   |   |   |
| Core-hour allocation | 180000 |   |   |   |   |   |   |
| Wall-clock limit per job, h | 24 |   |   |   |   |   |   |
| Planning share of the wall-clock limit | 0.8 |   |   |   |   |   |   |
| Planning limit per job, h | 19.2 |   |   |   |   |   |   |
| Partition opens to the project (local time) | 2026-09-28 06:00 |   |   |   |   |   |   |
| All runs to be finished by the end of | 2026-10-30 |   |   |   |   |   |   |
| 4. Core-hours by chain (sum of the jobs in the segment schedule) |   |   |   |   |   |   |   |
| Chain | Jobs | Model days | Run time, h | Core-hours | Share of allocation |   |   |
| CTL-A | 22 | 2009 | 367.7 | 35299.2 | 0.1961 |   |   |
| CTL-B | 22 | 2010 | 367.9 | 35318.4 | 0.1962 |   |   |
| PGW-A | 22 | 2009 | 367.7 | 35299.2 | 0.1961 |   |   |
| PGW-B | 22 | 2010 | 367.9 | 35318.4 | 0.1962 |   |   |
| All chains | 88 | 8038 | 1471.2 | 141235 | 0.7846 |   |   |
| Left in the allocation for reruns |   |   |   | 38764.8 | 0.2154 |   |   |
| 5. If jobs run slower than expected |   |   |   |   |   |   |   |
| Case | Longest job, h | Last finish | Core-hours |   |   |   |   |
| As planned | 16.8 | 2026-10-15 07:54 | 141235 |   |   |   |   |
| Every job at the planning limit | 19.2 | 2026-10-17 14:24 | 162202 |   |   |   |   |
| Every job at the wall-clock limit | 24 | 2026-10-22 | 202752 |   |   |   |   |
| Slowdown at which the core-hour allocation is used up | 0.2745 |   |   |   |   |   |   |
| Slowdown at which 92-day jobs exceed the planning limit | 0.1399 |   |   |   |   |   |   |
| The finish date is safe even at the wall-clock limit. Core-hours are not: the allocation would be used up before every job could run that long. |   |   |   |   |   |   |   |

**Sheet: Storage**

| Storage on /project/26-0417 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pilot file sizes are for one model day. 1 TB = 10¹² bytes. |   |   |   |   |   |   |   |
| 1. Model output, all chains, spin-up included |   |   |   |   |   |   |   |
| Stream | Pilot bytes per model day | Times per day, pilot | Times per day, production | Grid factor | Production MB per model day | All chains, TB | Share of total |
| wrfout D01, 6-hourly | 174401672 | 4 | 4 | 2.7815 | 485.104 | 3.8993 | 0.2878 |
| wrfout D02, 3-hourly | 1536947864 | 24 | 8 | 2.2134 | 1133.94 | 9.1146 | 0.6727 |
| wrfhrly D02, hourly surface fields | 29046720 | 24 | 24 | 1.9875 | 57.7304 | 0.464 | 0.0343 |
| wrfxtrm D01, daily extremes | 1420444 | 1 | 1 | 2.4977 | 3.5478 | 0.0285 | 0.0021 |
| wrfxtrm D02, daily extremes | 2082700 | 1 | 1 | 1.9875 | 4.1394 | 0.0333 | 0.0025 |
| Model output |   |   |   |   | 1684.46 | 13.5397 | 0.9994 |
| Restart files | Pilot bytes D01 | Pilot bytes D02 | Sets kept per chain | Chains | Production MB per set | All chains, TB | Share of total |
| wrfrst D01 and D02, two newest sets | 182063376 | 267494400 | 2 | 4 | 1098.47 | 0.0088 | 0.0006 |
| Total |   |   |   |   |   | 13.5485 | 1 |
| Project storage allocation (HPC Notice 2026-14) |   |   |   |   |   | 20 |   |
| Share of the allocation used |   |   |   |   |   | 0.6774 |   |
| Room left, TB |   |   |   |   |   | 6.4515 |   |
| Three-dimensional files are scaled by cells and layers; surface-field files by cells only. The total depends on older restart sets being deleted as the runs proceed: restart files are written daily, and keeping all of them would add the amount below. |   |   |   |   |   |   |   |
| All restart sets, if none were deleted, TB |   |   |   |   |   | 8.8295 |   |
| 2. Model input (not in the total above) |   |   |   |   |   |   |   |
| Files | Fields × layers per cell | Times, all files | Copies | Cells |   | Approx. TB |   |
| met\_em, both domains (one CTL set, one PGW set) | 400 | 15345 | 2 | 53100 |   | 2.6074 |   |
| wrffdda D01 (nudging input) | 490 | 32152 | 1 | 24480 |   | 1.5427 |   |
| wrfbdy, wrflowinp, wrfinput (allowance) |   |   |   |   |   | 0.3 |   |
| Model input, approximate |   |   |   |   |   | 4.4501 |   |
| Output, restarts and input together, if all were charged, TB |   |   |   |   |   | 17.9986 |   |
| Model input is not charged to the project under the HPC notice. These figures are rough, worked from field counts and not from pilot files, and are shown because the notice places the met\_em files under /project/26-0417. Even if all input were charged, the total would stay within 20 TB. |   |   |   |   |   |   |   |

**Sheet: Settings**

| Model settings changed from the pilot |   |   |   |   |
|---|---|---|---|---|
| Everything not listed is as in the pilot namelists. Pairs are D01, D02. Dates and the restart flag are rewritten for each job. |   |   |   |   |
| Setting | Pilot | Production | Plan section | Reason |
| Grid and projection |   |   |   |   |
| ref\_lat, ref\_lon, stand\_lon | 38.35, -81.63, -81.63 | 37.50, -80.925, -80.925 | 3 | Middle of the overall extent of the nine subbasins |
| truelat1, truelat2 | 30, 60 | 33, 42 | 3 | Plan value |
| e\_we | 100, 121 | 154, 160 | 3 | Smallest grid that meets the clearances |
| e\_sn | 100, 121 | 161, 181 | 3 | Smallest grid that meets the clearances |
| i\_parent\_start, j\_parent\_start (D02) | 31, 31 | 51, 51 | 3 | 50 parent cells (600 km) outside D02 on every side |
| e\_vert | 45, 45 | 50, 50 | 3 | Plan value |
| feedback | 1 | 0 | 3 | One-way nesting |
| WPS end\_date, D02 | same as start | 2020-10-01\_00 | 6 | D02 needs input at every time for the 6-hourly surface updates |
| Run control and output |   |   |   |   |
| run\_days | 30 | 0 | 8 | Run length then follows the end date, which the launcher rewrites |
| restart\_interval, min | 7200 | 1440 | 8 | Jobs last 90, 91 or 92 days; one day is the only whole-day interval that ends on all of them |
| history\_interval, min | 360, 60 | 360, 180 | 7 | D02 full fields every 3 hours |
| frames\_per\_outfile | 4, 24 | 4, 8 | 7 | One file per day |
| Surface forcing |   |   |   |   |
| sst\_update; auxinput4 (wrflowinp) | 0; none | 1; every 360 min, both domains | 6 | Sea surface temperature, sea ice, albedo and vegetation fraction |
| tmn\_update, lagday | not set | 1, 150 | 6 | Deep soil temperature with a 150-day lag |
| bucket\_mm, bucket\_J | not set | 100, 1.0E+09 | 6 | Precision of long accumulations |
| Large-scale constraint |   |   |   |   |
| grid\_fdda | none | 2, 0 | 5 | Spectral nudging on D01 only |
| guv, gt, gph (D01), 1/s | none | 0.0003 each | 5 | Wind, temperature and geopotential |
| gq | none | 0, 0 | 5 | No nudging of water vapor |
| xwavenum, ywavenum | none | 2, 2 | 5 | D01 is 1,836 by 1,920 km, so wavenumber 2 is 918 and 960 km; wavenumber 3 would reach 612 and 640 km |
| if\_no\_pbl\_nudging\_uv, \_t, \_q, \_ph (D01) | none | 1 each | 5 | Nudging only above the boundary layer |
| gfdda\_interval\_m (D01) | none | 360 | 5 | 6-hourly analyses |
| gfdda\_end\_h (D01) | none | 50000 | 5, 8 | Counted from the start of the chain, not of the job. The longest chain is 48,240 h |
| spec\_bdy\_width, spec\_zone, relax\_zone | 5, not set, not set | 10, 1, 9 | 5 | Wider boundary zone |
| spec\_exp | not set | 0.33 | 5 | Exponential decay factor |

## namelist.input

[Open the file](output/namelist.input) · INPUT file, 7 KB

```
 &time_control
 run_days                            = 0,
 run_hours                           = 0,
 run_minutes                         = 0,
 run_seconds                         = 0,
 start_year                          = 2010, 2010,
 start_month                         = 04,   04,
 start_day                           = 01,   01,
 start_hour                          = 00,   00,
 end_year                            = 2010, 2010,
 end_month                           = 07,   07,
 end_day                             = 01,   01,
 end_hour                            = 00,   00,
 interval_seconds                    = 21600,
 input_from_file                     = .true., .true.,
 history_interval                    = 360,  180,
 frames_per_outfile                  = 4,    8,
 restart                             = .false.,
 restart_interval                    = 1440,
 io_form_history                     = 2,
 io_form_restart                     = 2,
 io_form_input                       = 2,
 io_form_boundary                    = 2,
 auxhist23_outname                   = "wrfhrly_d<domain>_<date>",
 auxhist23_interval                  = 0,    60,
 frames_per_auxhist23                = 24,   24,
 io_form_auxhist23                   = 2,
 iofields_filename                   = "NONE_SPECIFIED", "iofields_hourly.txt",
 ignore_iofields_warning             = .true.,
 output_diagnostics                  = 1,
 auxhist3_outname                    = "wrfxtrm_d<domain>_<date>",
 auxhist3_interval                   = 1440, 1440,
 frames_per_auxhist3                 = 1,    1,
 io_form_auxhist3                    = 2,
 auxinput4_inname                    = "wrflowinp_d<domain>",
 auxinput4_interval                  = 360,  360,
 io_form_auxinput4                   = 2,
 debug_level                         = 0,
 /

 &domains
 time_step                           = 60,
 time_step_fract_num                 = 0,
 time_step_fract_den                 = 1,
 max_dom                             = 2,
 e_we                                = 154,  160,
 e_sn                                = 161,  181,
 e_vert                              = 50,   50,
 p_top_requested                     = 5000,
 auto_levels_opt                     = 2,
 dzbot                               = 50.,
 dzstretch_s                         = 1.3,
 dzstretch_u                         = 1.1,
 max_dz                              = 1000.,
 num_metgrid_levels                  = 38,
 num_metgrid_soil_levels             = 4,
 dx                                  = 12000,
 dy                                  = 12000,
 grid_id                             = 1,    2,
 parent_id                           = 0,    1,
 i_parent_start                      = 1,    51,
 j_parent_start                      = 1,    51,
 parent_grid_ratio                   = 1,    3,
 parent_time_step_ratio              = 1,    3,
 feedback                            = 0,
 smooth_option                       = 0,
 /

 &physics
 mp_physics                          = 8,    8,
 cu_physics                          = 1,    0,
 cudt                                = 0,    0,
 ra_lw_physics                       = 4,    4,
 ra_sw_physics                       = 4,    4,
 radt                                = 12,   12,
 ghg_input                           = 1,
 bl_pbl_physics                      = 1,    1,
 bldt                                = 0,    0,
 sf_sfclay_physics                   = 1,    1,
 sf_surface_physics                  = 4,    4,
 num_soil_layers                     = 4,
 num_land_cat                        = 21,
 sf_urban_physics                    = 0,    0,
 slope_rad                           = 0,    1,
 topo_shading                        = 0,    1,
 icloud                              = 1,
 isfflx                              = 1,
 ifsnow                              = 1,
 usemonalb                           = .true.,
 fractional_seaice                   = 0,
 sst_update                          = 1,
 tmn_update                          = 1,
 lagday                              = 150,
 bucket_mm                           = 100.,
 bucket_J                            = 1.e9,
 prec_acc_dt                         = 0.,   60.,
 /

 &noah_mp
 dveg                                = 4,
 opt_crs                             = 1,
 opt_btr                             = 1,
 opt_run                             = 3,
 opt_sfc                             = 1,
 opt_frz                             = 1,
 opt_inf                             = 1,
 opt_rad                             = 3,
 opt_alb                             = 1,
 opt_snf                             = 1,
 opt_tbot                            = 2,
 opt_stc                             = 1,
 /

 &fdda
 grid_fdda                           = 2,    0,
 gfdda_inname                        = "wrffdda_d<domain>",
 gfdda_interval_m                    = 360,  0,
 gfdda_end_h                         = 50000, 0,
 io_form_gfdda                       = 2,
 fgdt                                = 0,    0,
 if_no_pbl_nudging_uv                = 1,    0,
 if_no_pbl_nudging_t                 = 1,    0,
 if_no_pbl_nudging_q                 = 1,    0,
 if_no_pbl_nudging_ph                = 1,    0,
 guv                                 = 0.0003, 0.,
 gt                                  = 0.0003, 0.,
 gq                                  = 0.,   0.,
 gph                                 = 0.0003, 0.,
 xwavenum                            = 2,
 ywavenum                            = 2,
 if_ramping                          = 0,
 /

 &dynamics
 hybrid_opt                          = 2,
 etac                                = 0.2,
 w_damping                           = 1,
 diff_opt                            = 2,    2,
 km_opt                              = 4,    4,
 diff_6th_opt                        = 0,    0,
 diff_6th_factor                     = 0.12, 0.12,
 base_temp                           = 290.,
 damp_opt                            = 3,
 zdamp                               = 5000., 5000.,
 dampcoef                            = 0.2,  0.2,
 khdif                               = 0,    0,
 kvdif                               = 0,    0,
 epssm                               = 0.2,  0.2,
 non_hydrostatic                     = .true., .true.,
 moist_adv_opt                       = 1,    1,
 scalar_adv_opt                      = 1,    1,
 gwd_opt                             = 1,    0,
 /

 &bdy_control
 spec_bdy_width                      = 10,
 spec_zone                           = 1,
 relax_zone                          = 9,
 spec_exp                            = 0.33,
 specified                           = .true., .false.,
 nested                              = .false., .true.,
 /

 &grib2
 /

 &namelist_quilt
 nio_tasks_per_group                 = 0,
 nio_groups                          = 1,
 /
```

## namelist.wps

[Open the file](output/namelist.wps) · WPS file, 1 KB

```
&share
 wrf_core = 'ARW',
 max_dom = 2,
 start_date = '2010-04-01_00:00:00','2010-04-01_00:00:00',
 end_date   = '2020-10-01_00:00:00','2020-10-01_00:00:00',
 interval_seconds = 21600,
 io_form_geogrid = 2,
 opt_output_from_geogrid_path = '/project/26-0417/prod/geo/',
/

&geogrid
 parent_id         =   1,   1,
 parent_grid_ratio =   1,   3,
 i_parent_start    =   1,  51,
 j_parent_start    =   1,  51,
 e_we              = 154, 160,
 e_sn              = 161, 181,
 geog_data_res = 'default','default',
 dx = 12000,
 dy = 12000,
 map_proj = 'lambert',
 ref_lat   =  37.50,
 ref_lon   = -80.925,
 truelat1  =  33.0,
 truelat2  =  42.0,
 stand_lon = -80.925,
 geog_data_path = '/project/shared/WPS_GEOG/',
/

&ungrib
 out_format = 'WPS',
 prefix = 'ERA5',
/

&metgrid
 fg_name = '/project/cce-atm/era5/int/ERA5',
 io_form_metgrid = 2,
 opt_output_from_metgrid_path = '/project/26-0417/prod/met/',
/
```
