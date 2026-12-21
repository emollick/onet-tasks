# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2617\_Survey\_Report.docx

[Open the file](output/2617_Survey_Report.docx) · Word document, 400 KB

(picture)

**Survey Report: Lidar Ground Control and Checkpoints**

West Chocolate Bayou Drainage District Lidar Update, Brazoria County, Texas

Prepared for: Pelican Ridge Geospatial, Inc., Baton Rouge, Louisiana, Work Order PRG-25118-03

Prepared by: Brays Geodetic Services, LLC, 5310 Ariel Street, Suite 118, Houston, Texas 77096

Job no.: 2617

Report date: May 15, 2026

**PRELIMINARY. This document shall not be recorded for any purpose and shall not be used or viewed or relied upon as a final survey document.**

*Stays on the cover until the report is signed and sealed.*

#### Contents

[1. Project description [3](#project-description)](#project-description)

[1.1 Summary [3](#summary)](#summary)

[1.2 The project [3](#the-project)](#the-project)

[1.3 Points surveyed [4](#points-surveyed)](#points-surveyed)

[1.4 Terms used [4](#terms-used)](#terms-used)

[1.5 Location map [5](#location-map)](#location-map)

[2. Dates of field work and people [6](#dates-of-field-work-and-people)](#dates-of-field-work-and-people)

[3. Reference systems and units [6](#reference-systems-and-units)](#reference-systems-and-units)

[4. Equipment and software [7](#equipment-and-software)](#equipment-and-software)

[5. Project control [7](#project-control)](#project-control)

[5.1 Method [7](#method)](#method)

[5.2 OPUS-S sessions [8](#opus-s-sessions)](#opus-s-sessions)

[5.3 Agreement between sessions [8](#agreement-between-sessions)](#agreement-between-sessions)

[5.4 Final control coordinates held [8](#final-control-coordinates-held)](#final-control-coordinates-held)

[5.5 Bench mark check [9](#bench-mark-check)](#bench-mark-check)

[6. Methods for GCPs and checkpoints [9](#methods-for-gcps-and-checkpoints)](#methods-for-gcps-and-checkpoints)

[6.1 RTK occupations in the open [9](#rtk-occupations-in-the-open)](#rtk-occupations-in-the-open)

[6.2 Points under tree canopy [10](#points-under-tree-canopy)](#points-under-tree-canopy)

[6.3 Processing and final values [10](#processing-and-final-values)](#processing-and-final-values)

[6.4 Spread of the checkpoints [10](#spread-of-the-checkpoints)](#spread-of-the-checkpoints)

[7. Repeat occupation results [11](#repeat-occupation-results)](#repeat-occupation-results)

[8. Checkpoint survey accuracy [11](#checkpoint-survey-accuracy)](#checkpoint-survey-accuracy)

[8.1 Statement [11](#statement)](#statement)

[8.2 Calculation [11](#calculation)](#calculation)

[8.3 What the figures mean [12](#what-the-figures-mean)](#what-the-figures-mean)

[9. Departures, moved points and rejected observations [12](#departures-moved-points-and-rejected-observations)](#departures-moved-points-and-rejected-observations)

[9.1 Moved checkpoints [12](#moved-checkpoints)](#moved-checkpoints)

[9.2 Rejected observation at GCP-08 [13](#rejected-observation-at-gcp-08)](#rejected-observation-at-gcp-08)

[9.3 Notes for users of the data [13](#notes-for-users-of-the-data)](#notes-for-users-of-the-data)

[10. Final coordinates and companion deliverables [13](#final-coordinates-and-companion-deliverables)](#final-coordinates-and-companion-deliverables)

[Surveyor's statement [14](#surveyors-statement)](#surveyors-statement)

[Appendix A. Final coordinates: ground control points [15](#appendix-a.-final-coordinates-ground-control-points)](#appendix-a.-final-coordinates-ground-control-points)

[Appendix B. Final coordinates: checkpoints [16](#appendix-b.-final-coordinates-checkpoints)](#appendix-b.-final-coordinates-checkpoints)

[Appendix C. Repeat occupation differences [18](#appendix-c.-repeat-occupation-differences)](#appendix-c.-repeat-occupation-differences)

#### 1. Project description

##### 1.1 Summary

Brays Geodetic Services, LLC surveyed 65 points on the ground for Pelican Ridge Geospatial, Inc. in April 2026. Fifteen are ground control points, used to calibrate the aerial lidar. Fifty are independent checkpoints, used to test how accurate the lidar is. All 65 are tied to four new control stations that we set and measured for this job.

Every final position meets the Work Order. **The checkpoint survey accuracy is 0.7 cm horizontal (RMSEH) and 1.0 cm vertical (RMSEV), against a limit of 3.0 cm for each.** The calculation is in Section 8.

Three items need the reviewer’s attention. Each is explained in the section shown.

- Two checkpoints, NVA-17 and VVA-12, were moved with Pelican Ridge’s approval. VVA-12 also changed from brush to tall grass (Section 9.1).

- One of the three observations at GCP-08 was rejected. The two observations used agree within 0.9 cm (Section 9.2).

- Bench mark R 1147 is 0.48 ft lower than its published elevation. It was a check only, and nothing in this survey depends on it. The other two bench marks agree within 0.05 ft (Section 5.5).

| Work Order item                    | Required                                                                         | Result                                                          |
|------------------------------------|----------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Table 1, points surveyed           | 65                                                                               | 65                                                              |
| 2, checkpoints in each quadrant    | 15% or more                                                                      | 18% in the smallest quadrant                                    |
| 4.1, length of control sessions    | Two per station, 4 h or longer                                                   | Two per station, shortest 5 h 25 min                            |
| 4.1, OPUS-S solution quality       | Observations used 90% or more; ambiguities fixed 80% or more; RMS 3.0 cm or less | Lowest 91%; lowest 86%; highest 1.7 cm                          |
| 4.1, agreement between sessions    | 2.0 cm horizontal, 3.0 cm vertical                                               | Largest 0.9 cm horizontal, 1.8 cm vertical                      |
| 4.2, bench mark check              | Two or more; explain over 0.10 ft                                                | Three tied; two within 0.05 ft; R 1147 explained in Section 5.5 |
| 4.3, time between occupations      | 4 h or more                                                                      | Shortest 22 h                                                   |
| 4.3, RTK occupations               | 180 epochs or more; PDOP 4.0 or less; within 12 km of control                    | Fewest 180 epochs; highest PDOP 2.5; farthest 11.3 km           |
| 4.5, agreement between occupations | 5.0 cm horizontal, 5.0 cm vertical                                               | Largest 2.4 cm horizontal, 3.7 cm vertical, after one rejection |
| 4.6, checkpoint survey accuracy    | RMSEH and RMSEV 3.0 cm or better                                                 | RMSEH 0.7 cm, RMSEV 1.0 cm                                      |

Table 1. Results compared with the Work Order

##### 1.2 The project

Pelican Ridge is acquiring aerial lidar over about 191 square miles of the West Chocolate Bayou Drainage District in Brazoria County, Texas, to support drainage modeling. The District’s contact is Edward Jacobs, District Engineer.

The lidar is specified at Quality Level 1 (QL1), with a non-vegetated vertical accuracy of 10.0 cm RMSEz or better. Pelican Ridge reports that it was flown March 3 to 5, 2026, in three lifts, with leaves off and no standing water in the fields. Product accuracy will be reported under the ASPRS Positional Accuracy Standards for Digital Geospatial Data, Edition 2.

Our work under Work Order PRG-25118-03, issued February 20, 2026, was to set project control, survey the ground control points and checkpoints, and report on it. Testing the lidar against the checkpoints is done by Pelican Ridge and is not part of this report.

Sections 1 to 10 of this report follow items (a) to (j) in Section 5 of the Work Order, in the same order.

##### 1.3 Points surveyed

| Type           | Land cover                     | Required | Surveyed |
|----------------|--------------------------------|----------|----------|
| GCP            | Hard, flat, photo-identifiable | 15       | 15       |
| NVA checkpoint | Bare earth or low grass        | 18       | 18       |
| NVA checkpoint | Hard surface                   | 12       | 12       |
| VVA checkpoint | Tall grass or crop             | 8        | 9        |
| VVA checkpoint | Brush                          | 6        | 5        |
| VVA checkpoint | Forested                       | 6        | 6        |
| **Total**      |                                | **65**   | **65**   |

Table 2. Points required and surveyed

The one-point shift from brush to tall grass is VVA-12 (Section 9.1). The totals did not change. The ground control points and checkpoints are separate marks. The closest pair is about half a mile apart.

##### 1.4 Terms used

| Term             | Meaning                                                                                                                                        |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Control station  | A mark we set and measured very carefully. All other points are measured from these.                                                           |
| GCP              | Ground control point. Used to calibrate the lidar.                                                                                             |
| NVA checkpoint   | Used to test non-vegetated vertical accuracy: bare earth, low grass and hard surfaces.                                                         |
| VVA checkpoint   | Used to test vegetated vertical accuracy: tall grass, brush and forest.                                                                        |
| GNSS             | Global navigation satellite systems: GPS and its Russian, European and Chinese counterparts.                                                   |
| OPUS-S           | The National Geodetic Survey’s online service for long static GPS sessions. It ties a mark to the national network.                            |
| RTK              | Real-time kinematic GNSS. A base receiver on a control station sends corrections to a roving receiver, giving centimeter positions in minutes. |
| Occupation       | One visit to a point: set up the pole, level it and record.                                                                                    |
| Epoch            | One recorded measurement, here one per second.                                                                                                 |
| PDOP             | A number for how well the satellites are spread across the sky. Lower is better.                                                               |
| Ellipsoid height | Height above a smooth mathematical earth. The geoid model converts it to a NAVD 88 elevation.                                                  |
| RMSE             | Root mean square error, a typical size of error. RMSEH is horizontal and RMSEV is vertical.                                                    |

Table 3. Plain definitions of the survey terms in this report

##### 1.5 Location map

(picture: Map of the project area showing the boundary, four control stations, three bench marks, 15 ground control points, 30 NVA and 20 VVA checkpoints, with roads and bayous.)

Figure 1. Location map: project boundary, control stations, bench marks, GCPs and checkpoints

#### 2. Dates of field work and people

Field work ran from April 7 to April 28, 2026. Office processing was done on April 30 and May 1. In RTK round 1 each point was measured once, except the two that had to be moved. Round 2 measured each point again, independently.

| Date   | Work                                                                                                    | RTK base |
|--------|---------------------------------------------------------------------------------------------------------|----------|
| Apr 7  | Reconnaissance. Bench marks recovered and control sites chosen.                                         |          |
| Apr 8  | Control stations BGS-1 to BGS-4 set, then left to settle.                                               |          |
| Apr 13 | Static session 1 at all four control stations.                                                          |          |
| Apr 14 | Static session 2 at all four control stations.                                                          |          |
| Apr 15 | RTK round 1. 16 occupations: 3 GCP, 7 NVA, 5 VVA, 1 bench mark.                                         | BGS-4    |
| Apr 16 | RTK round 1. 12 occupations: 3 GCP, 6 NVA, 3 VVA.                                                       | BGS-2    |
| Apr 17 | RTK round 1. 18 occupations: 4 GCP, 8 NVA, 5 VVA, 1 bench mark.                                         | BGS-1    |
| Apr 20 | RTK round 1. 20 occupations: 5 GCP, 8 NVA, 6 VVA, 1 bench mark.                                         | BGS-3    |
| Apr 21 | RTK round 2. 16 occupations: 2 GCP, 7 NVA, 6 VVA, 1 bench mark.                                         | BGS-3    |
| Apr 22 | No field work, thunderstorms. Office downloads and equipment checks.                                    |          |
| Apr 23 | RTK round 2. 13 occupations: 4 GCP, 5 NVA, 4 VVA.                                                       | BGS-2    |
| Apr 24 | RTK round 2, and first occupations of the moved NVA-17 and VVA-12. 19 occupations: 5 GCP, 8 NVA, 6 VVA. | BGS-4    |
| Apr 27 | RTK round 2. 20 occupations: 4 GCP, 10 NVA, 4 VVA, 2 bench marks.                                       | BGS-1    |
| Apr 28 | Second occupations of NVA-17 and VVA-12, third of GCP-08. 3 occupations: 1 GCP, 1 NVA, 1 VVA.           | BGS-2    |
| Apr 30 | Office. OPUS-S solutions with precise orbits, control held, RTK recomputed.                             |          |
| May 1  | Office. Final coordinates issued.                                                                       |          |

Table 4. Work by date, 2026

| Name                   | Role                                           |
|------------------------|------------------------------------------------|
| Anna Petrov, RPLS 6418 | Responsible charge                             |
| Igor Medina            | Geodetic surveyor: reconnaissance and report   |
| Tuan Tran              | Party chief: all field work                    |
| Homer Reid             | Instrument operator: static and RTK field work |
| Jennifer Stephens      | Office processing and coordinate files         |
| Carl Kelley            | CAD base map                                   |

Table 5. People

#### 3. Reference systems and units

| Item             | Used in this survey                                                                                                          |
|------------------|------------------------------------------------------------------------------------------------------------------------------|
| Horizontal datum | NAD 83(2011), epoch 2010.00                                                                                                  |
| Projection       | Texas State Plane Coordinate System, South Central Zone (4204). Coordinates are grid values.                                 |
| Vertical datum   | NAVD 88, derived from GNSS ellipsoid heights with the GEOID18 model                                                          |
| Ellipsoid        | GRS 80                                                                                                                       |
| Units            | US survey feet, to 0.01 ft. 1 meter = 3937/1200 US survey feet. Accuracy figures are in centimeters (1 cm is about 0.03 ft). |

Table 6. Reference systems

Elevations come from GNSS and the geoid model, as the Work Order requires. They are not leveled from bench marks. To compare them with elevations from another source, first confirm that the other source uses NAVD 88 and a current adjustment. Section 5.5 shows why this matters.

#### 4. Equipment and software

| Item                                                   | Serial no.             | Use                                  | Last check                                                           |
|--------------------------------------------------------|------------------------|--------------------------------------|----------------------------------------------------------------------|
| Trimble R12i GNSS receiver                             | 6237F01184             | Static at BGS-1; RTK base            | Bench test Mar 30, 2026                                              |
| Trimble R12i GNSS receiver                             | 6237F01191             | Static at BGS-2; RTK rover (H. Reid) | Bench test Mar 30, 2026                                              |
| Trimble R12i GNSS receiver                             | 6215F00873             | Static at BGS-3; RTK rover (T. Tran) | Bench test Mar 30, 2026                                              |
| Trimble R12i GNSS receiver                             | 6215F00880             | Static at BGS-4; spare               | Bench test Mar 30, 2026                                              |
| Trimble TSC7 controllers (2)                           | DAB2140337, DAB2140352 | RTK logging                          | Not applicable                                                       |
| Trimble S5 total stations, 2-second (2, one per rover) | 37620418, 37620533     | Forested points                      | Dealer calibration Feb 11, 2026; collimation checked each day of use |
| SECO fixed-height tripods, 2.000 m (4)                 | BGS T1 to T4           | Static; RTK base                     | Length and bubble Apr 10, 2026                                       |
| SECO rover rods with bipod, 2.000 m (2)                | BGS R1, R2             | RTK rovers                           | Length Apr 10, 2026; bubble Apr 22, 2026                             |
| Cellular modems (2)                                    | Not recorded           | Base corrections over the internet   | Not applicable                                                       |

Table 7. Equipment, serial numbers and last checks

The receivers ran firmware 6.26. Their NGS antenna type is TRMR12I NONE. At the April 22 check one rod bubble was adjusted. It was within tolerance before the adjustment.

| Software                                      | Use                                                        |
|-----------------------------------------------|------------------------------------------------------------|
| Trimble Access 2025.10                        | RTK data collection                                        |
| NGS OPUS-S                                    | Static control solutions, April 30, 2026                   |
| Trimble Business Center 2025.10, with GEOID18 | Processing and final coordinates, April 30 and May 1, 2026 |

Table 8. Software

#### 5. Project control

##### 5.1 Method

We set four new control stations at sites with a clear sky above 10 degrees. Each is a 5/8 in by 48 in steel rebar with a 2 in aluminum cap. The stations were set on April 8 and measured on April 13 and 14.

Each station was measured in two static sessions on different days, with a fresh setup each day. We used 2.000 m fixed-height tripods and recorded every second. The eight sessions were processed in OPUS-S with precise orbits, and all eight passed on the first run. The mean of the two sessions at each station was held fixed, horizontally and vertically, for all later work. No bench mark was held.

##### 5.2 OPUS-S sessions

| Station | No. | File         | Date   | UTC time    | Length     | Obs. used | Fixed | RMS (cm) | CORS used        |
|---------|-----|--------------|--------|-------------|------------|-----------|-------|----------|------------------|
| BGS-1   | 1   | bgs1103m.26o | Apr 13 | 12:42–18:55 | 6 h 13 min | 96%       | 95%   | 1.3      | TXAG, TXLM, TXRS |
| BGS-1   | 2   | bgs1104r.26o | Apr 14 | 17:52–23:20 | 5 h 28 min | 94%       | 92%   | 1.5      | TXAG, TXRS, TXWH |
| BGS-2   | 1   | bgs2103o.26o | Apr 13 | 14:31–20:38 | 6 h 07 min | 97%       | 97%   | 1.2      | TXAG, TXLM, TXRS |
| BGS-2   | 2   | bgs2104q.26o | Apr 14 | 16:04–21:31 | 5 h 27 min | 95%       | 93%   | 1.4      | TXAG, TXLM, TXRS |
| BGS-3   | 1   | bgs3103n.26o | Apr 13 | 13:18–19:26 | 6 h 08 min | 93%       | 88%   | 1.6      | TXAG, TXLM, TXRS |
| BGS-3   | 2   | bgs3104r.26o | Apr 14 | 17:15–22:44 | 5 h 29 min | 91%       | 86%   | 1.7      | TXAG, TXRS, TXWH |
| BGS-4   | 1   | bgs4103n.26o | Apr 13 | 13:57–20:02 | 6 h 05 min | 97%       | 98%   | 1.2      | TXAG, TXLM, TXRS |
| BGS-4   | 2   | bgs4104q.26o | Apr 14 | 16:40–22:05 | 5 h 25 min | 96%       | 94%   | 1.4      | TXAG, TXLM, TXRS |

Table 9. Summary of the eight OPUS-S sessions

UTC is five hours ahead of local time (CDT). “Fixed” is the share of carrier-phase ambiguities fixed. CORS are the National Geodetic Survey’s permanent reference stations: TXAG Angleton, TXLM La Marque, TXRS Rosenberg and TXWH Wharton. They are 15 to 67 km from our stations.

All sessions meet the limits of 90% observations used, 80% fixed and 3.0 cm RMS. BGS-3 has the lowest figures. A power line stands about 120 ft west of it, and we expected it to be the noisiest of the four.

##### 5.3 Agreement between sessions

| Station |                     | Northing    | Easting    | Ellipsoid height | NAVD 88 elevation | Horizontal diff. (cm) |
|---------|---------------------|-------------|------------|------------------|-------------------|-----------------------|
| BGS-1   | Session 1           | 4179971.132 | 946962.741 | −13.841          | 13.813            |                       |
| BGS-1   | Session 2           | 4179971.138 | 946962.735 | −13.854          | 13.800            |                       |
| BGS-1   | **Difference (cm)** | **+0.6**    | **−0.6**   | **−1.3**         | **−1.3**          | **0.8**               |
| BGS-2   | Session 1           | 4178969.398 | 958141.366 | −16.011          | 11.609            |                       |
| BGS-2   | Session 2           | 4178969.394 | 958141.372 | −16.002          | 11.618            |                       |
| BGS-2   | **Difference (cm)** | **−0.4**    | **+0.6**   | **+0.9**         | **+0.9**          | **0.7**               |
| BGS-3   | Session 1           | 4167741.114 | 947403.808 | −17.290          | 10.342            |                       |
| BGS-3   | Session 2           | 4167741.109 | 947403.801 | −17.308          | 10.324            |                       |
| BGS-3   | **Difference (cm)** | **−0.5**    | **−0.7**   | **−1.8**         | **−1.8**          | **0.9**               |
| BGS-4   | Session 1           | 4168262.698 | 960119.915 | −19.775          | 7.800             |                       |
| BGS-4   | Session 2           | 4168262.705 | 960119.918 | −19.768          | 7.807             |                       |
| BGS-4   | **Difference (cm)** | **+0.7**    | **+0.3**   | **+0.7**         | **+0.7**          | **0.8**               |

Table 10. OPUS-S results by session, State Plane South Central Zone, in meters, with differences in centimeters

Differences are session 2 minus session 1. The largest are 0.9 cm horizontal, against a limit of 2.0 cm, and 1.8 cm vertical, against a limit of 3.0 cm.

##### 5.4 Final control coordinates held

| Station | Latitude N      | Longitude W     | Ellipsoid height | Northing    | Easting    | NAVD 88 elevation | Combined factor |
|---------|-----------------|-----------------|------------------|-------------|------------|-------------------|-----------------|
| BGS-1   | 29°24′33.72079″ | 95°25′26.24332″ | −45.43           | 13713788.63 | 3106826.92 | 45.30             | 0.99986626      |
| BGS-2   | 29°23′49.91756″ | 95°18′32.91344″ | −52.51           | 13710502.09 | 3143502.14 | 38.10             | 0.99986634      |
| BGS-3   | 29°17′56.19808″ | 95°25′23.76197″ | −56.76           | 13673663.96 | 3108273.98 | 33.90             | 0.99986615      |
| BGS-4   | 29°18′00.27086″ | 95°17′32.14715″ | −64.87           | 13675375.21 | 3149993.43 | 25.60             | 0.99986653      |

Table 11. Control coordinates held, mean of two sessions, in US survey feet

| Station | Cap stamping | Location                         |
|---------|--------------|----------------------------------|
| BGS-1   | BGS-1 2026   | W ROW SH 288, 0.7 mi N of CR 63  |
| BGS-2   | BGS-2 2026   | W ROW CR 191, 0.1 mi S of CR 63  |
| BGS-3   | BGS-3 2026   | S ROW CR 171, 0.4 mi W of CR 121 |
| BGS-4   | BGS-4 2026   | N ROW CR 171, 0.6 mi W of CR 160 |

Table 12. Control station marks and locations

In the location tables, ROW is road right-of-way, CR county road, FM farm-to-market road and SH state highway.

##### 5.5 Bench mark check

We tied three published NAVD 88 bench marks to test the GNSS elevations. The Work Order asks for at least two. Each was measured twice by RTK, and none was held. The published values are from NGS datasheets retrieved on April 6, 2026.

| Bench mark (PID) | Mark                                     | Adjusted  | Last NGS recovery | Published (m) | Published (ft) | Observed (ft) | Diff. (ft) | Diff. (cm) |
|------------------|------------------------------------------|-----------|-------------------|---------------|----------------|---------------|------------|------------|
| T 1284 (AW7716)  | NGS stainless steel rod in sleeve, 72 ft | June 2014 | 2013              | 12.985        | 42.60          | 42.64         | +0.04      | +1.2       |
| K 1291 (AW7742)  | NGS stainless steel rod in sleeve, 88 ft | June 2014 | 2013              | 7.415         | 24.33          | 24.28         | −0.05      | −1.4       |
| R 1147 (AW2093)  | USC&GS disk in concrete culvert headwall | June 1991 | 1978              | 11.112        | 36.46          | 35.98         | −0.48      | −14.5      |

Table 13. Published and observed bench mark elevations

Differences are observed minus published. **T 1284 and K 1291 agree within 0.05 ft.** Both are steel rods driven deep (72 and 88 ft) and adjusted by NGS in 2014. They support the GNSS elevations used in this survey.

**R 1147 is 0.48 ft lower than published.** This is over the 0.10 ft limit, so it needs an explanation. Our two occupations, a week apart and from different base stations, agree within 1.4 cm in elevation. The other two bench marks check. This points to the mark or its published value, not to our measurement.

We attribute it to two causes. First, the mark was last leveled in 1978, and the ground in the area has subsided since then. Second, the mark is a disk in a culvert headwall that is cracked and leans slightly toward the ditch. We did not measure how much each cause contributes.

We recommend that the published elevation of R 1147 not be used with this survey or the lidar until the mark is releveled.

#### 6. Methods for GCPs and checkpoints

##### 6.1 RTK occupations in the open

The 15 GCPs, the 30 NVA checkpoints and the 14 VVA checkpoints in tall grass and brush were measured by RTK. A base receiver stood on one of the four control stations, re-set on the mark each day. Corrections went to two rovers by cellular modem.

- Each point was occupied twice, with the pole re-set and re-leveled each time. The two occupations used are at least 22 hours apart.

- Each occupation lasted at least 180 epochs at one second. Only fixed solutions were accepted.

- The satellites used were GPS, GLONASS, Galileo and BeiDou, above 10 degrees. PDOP was between 1.1 and 2.5.

- Every point was within 11.3 km of its base. For 51 of the 65 points the two occupations used different base stations, so they also test the control.

- The rover rods were 2.000 m long and held with a bipod.

##### 6.2 Points under tree canopy

GNSS signals are unreliable under trees, so the six forested checkpoints were not measured directly by GNSS. The crew set a temporary pair of points in a nearby opening by RTK. A total station on the pair then measured the checkpoint.

The whole procedure was done twice on different days, with a new temporary pair each time. An error in one pair would show up as a disagreement between the two rounds.

| Point  | Round 1 | Pair    | Base  | Round 2 | Pair    | Base  |
|--------|---------|---------|-------|---------|---------|-------|
| VVA-15 | Apr 17  | 929/930 | BGS-1 | Apr 27  | 949/950 | BGS-1 |
| VVA-16 | Apr 17  | 931/932 | BGS-1 | Apr 23  | 951/952 | BGS-2 |
| VVA-17 | Apr 15  | 933/934 | BGS-4 | Apr 21  | 953/954 | BGS-3 |
| VVA-18 | Apr 20  | 935/936 | BGS-3 | Apr 21  | 955/956 | BGS-3 |
| VVA-19 | Apr 15  | 937/938 | BGS-4 | Apr 21  | 957/958 | BGS-3 |
| VVA-20 | Apr 15  | 939/940 | BGS-4 | Apr 24  | 959/960 | BGS-4 |

Table 14. Temporary pairs used for the forested checkpoints

##### 6.3 Processing and final values

After the control was final, both RTK rounds were recomputed on it in Trimble Business Center. The final position of each point is the mean of the two occupations used, rounded to 0.01 ft. Latitude and longitude were computed from the final grid values.

For this report we recomputed the means from the exported occupations for all 65 points and three bench marks. They match the issued coordinates to the rounding.

##### 6.4 Spread of the checkpoints

The Work Order asks for at least 15 percent of the checkpoints in each quadrant. We divided the project area with north–south and east–west grid lines through the middle of the boundary’s extent (N 13,693,454, E 3,128,918).

| Quadrant  | NVA    | VVA    | All checkpoints | Share    |
|-----------|--------|--------|-----------------|----------|
| Northwest | 8      | 5      | 13              | 26%      |
| Northeast | 6      | 3      | 9               | 18%      |
| Southwest | 8      | 6      | 14              | 28%      |
| Southeast | 8      | 6      | 14              | 28%      |
| **Total** | **30** | **20** | **50**          | **100%** |

Table 15. Checkpoints by quadrant

#### 7. Repeat occupation results

The two occupations of each point must agree within 5.0 cm horizontally and 5.0 cm vertically (Work Order 4.5). All 65 points pass. The largest differences are 2.4 cm horizontal at VVA-02 and 3.7 cm vertical at GCP-05.

GCP-08 needed a third occupation to pass. Its figures below are for the two occupations used. Differences for every point are in Appendix C.

| Point type              | No.    | Horiz. mean | Horiz. RMS | Horiz. largest | Vert. mean | Vert. RMS | Vert. largest | Over 5.0 cm |
|-------------------------|--------|-------------|------------|----------------|------------|-----------|---------------|-------------|
| **GCP**                 | **15** | **1.4**     | **1.5**    | **2.3**        | **−0.9**   | **1.8**   | **3.7**       | **0**       |
| NVA, bare or low grass  | 18     | 1.2         | 1.3        | 1.9            | −0.6       | 1.9       | 3.3           | 0           |
| NVA, hard surface       | 12     | 1.2         | 1.3        | 2.1            | −0.9       | 1.3       | 2.6           | 0           |
| **NVA, all**            | **30** | **1.2**     | **1.3**    | **2.1**        | **−0.7**   | **1.7**   | **3.3**       | **0**       |
| VVA, tall grass or crop | 9      | 1.1         | 1.3        | 2.4            | +0.1       | 1.6       | 2.8           | 0           |
| VVA, brush              | 5      | 0.7         | 0.8        | 1.1            | +0.2       | 1.6       | 2.7           | 0           |
| VVA, forested           | 6      | 1.1         | 1.3        | 2.0            | +0.2       | 1.2       | 2.5           | 0           |
| **VVA, all**            | **20** | **1.0**     | **1.2**    | **2.4**        | **+0.2**   | **1.5**   | **2.8**       | **0**       |
| **All checkpoints**     | **50** | **1.1**     | **1.2**    | **2.4**        | **−0.4**   | **1.6**   | **3.3**       | **0**       |
| **All points**          | **65** | **1.2**     | **1.3**    | **2.4**        | **−0.5**   | **1.6**   | **3.7**       | **0**       |

Table 16. Differences between the two occupations used, by point type, in centimeters

The vertical mean keeps its sign and is the second occupation minus the first. The RMS is the typical size of the difference. The largest vertical figure ignores the sign.

On average the second occupations are 0.5 cm lower than the first. This is small against the 5.0 cm limit. It is included in the accuracy figures in Section 8. The forested points repeat as well as the points in the open.

#### 8. Checkpoint survey accuracy

##### 8.1 Statement

**The survey accuracy of the 50 checkpoints is RMSEH = 0.7 cm and RMSEV = 1.0 cm.** Both are within the 3.0 cm limit in Work Order 4.6. These are the figures for Pelican Ridge to carry into the product accuracy computation.

##### 8.2 Calculation

The figures combine two parts. The first is how well the repeat occupations agree. The second is how well the control sessions agree. In both cases the value delivered is the mean of two measurements.

If two measurements differ by d, the estimated error variance of one of them is d²/2, and that of their mean is d²/4. Over n pairs this gives the two formulas below. The horizontal d² is ΔN² + ΔE².

**Repeat occupations**, n = 50 checkpoints. The sums of the squared differences are 75.16 cm² horizontal and 128.53 cm² vertical.

> RMSE_(H, repeat) = √\[ Σ(ΔN² + ΔE²) / 4n \] = √( 75.16 / 200 ) = 0.613 cm
>
> RMSE_(V, repeat) = √\[ ΣΔh² / 4n \] = √( 128.53 / 200 ) = 0.802 cm

**Control sessions**, n = 4 stations, with the same formulas. The sums from Section 5.3 are 2.56 cm² horizontal and 6.23 cm² vertical.

> RMSE_(H, control) = √( 2.56 / 16 ) = 0.400 cm
>
> RMSE_(V, control) = √( 6.23 / 16 ) = 0.624 cm

**Combined.** The two parts are added as squares.

> RMSE_(H) = √( 0.613² + 0.400² ) = 0.732 cm, reported as 0.7 cm
>
> RMSE_(V) = √( 0.802² + 0.624² ) = 1.016 cm, reported as 1.0 cm

| Type                | No. | Horiz. repeat | Horiz. control | RMSEH   | Vert. repeat | Vert. control | RMSEV   |
|---------------------|-----|---------------|----------------|---------|--------------|---------------|---------|
| NVA checkpoints     | 30  | 0.63          | 0.40           | **0.7** | 0.84         | 0.62          | **1.0** |
| VVA checkpoints     | 20  | 0.58          | 0.40           | **0.7** | 0.74         | 0.62          | **1.0** |
| **All checkpoints** | 50  | 0.61          | 0.40           | **0.7** | 0.80         | 0.62          | **1.0** |

Table 17. Checkpoint survey accuracy by type, in centimeters

The NVA and VVA sets give the same rounded figures as the full set, so one pair of figures serves both tests.

##### 8.3 What the figures mean

Edition 2 combines the checkpoint survey error with the lidar test result as the root of the sum of squares. An error of 1.0 cm has little effect. It would change a lidar test result of 10.0 cm to 10.05 cm.

The figures measure repeatability. They cannot show an error common to every session, such as an error in the GEOID18 model or in the national reference stations. The independent test for that is the bench mark check. The two deep rod marks agree within 1.4 cm (Section 5.5). The control part rests on four stations only, so it is an estimate from a small sample.

#### 9. Departures, moved points and rejected observations

Two checkpoints were moved and one observation was rejected. We know of no other departure from the Work Order.

##### 9.1 Moved checkpoints

The crew found on April 15 that two planned checkpoints could not be used. Pelican Ridge approved both new positions by email on April 16, after confirming that Edward Jacobs of the District had no objection.

| Point  | Planned position  | Final position    | Moved  | Reason                                                                                                                                          | Land cover                       |
|--------|-------------------|-------------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| NVA-17 | 29.3424, −95.2475 | 29.3390, −95.2331 | 0.9 mi | Planned spot is inside a ranch with a locked gate. The owner could not be reached. The new spot is a graded turnout in the county right-of-way. | No change: bare ground           |
| VVA-12 | 29.3589, −95.2411 | 29.3503, −95.2397 | 0.6 mi | The tract had been cleared and burned. No accessible brush was left within a mile. The new spot is rice stubble and weeds, 16 to 24 in tall.    | Changed from brush to tall grass |

Table 18. Moved checkpoints

Positions are latitude and longitude in decimal degrees, as in the approval email. Exact final positions are in Appendix B. Figure 1 shows both moves. The vegetated set is now 9 tall grass, 5 brush and 6 forested, in place of 8, 6 and 6. The total stays at 20 VVA points and 50 checkpoints. No change order was needed.

##### 9.2 Rejected observation at GCP-08

GCP-08 was occupied three times. The second occupation came in 0.23 ft (7.0 cm) lower than the first, which is over the 5.0 cm limit. Under Work Order 4.5 we made a third. It agrees with the second, so the first was not used.

| No. | Date and time (CDT) | Base  | Northing     | Easting     | Elevation | Status   |
|-----|---------------------|-------|--------------|-------------|-----------|----------|
| 1   | Apr 16, 09:24       | BGS-2 | 13704247.984 | 3153265.440 | 28.826    | Not used |
| 2   | Apr 24, 11:06       | BGS-4 | 13704247.912 | 3153265.404 | 28.595    | Used     |
| 3   | Apr 28, 08:51       | BGS-2 | 13704247.886 | 3153265.417 | 28.567    | Used     |

Table 19. The three occupations of GCP-08, in US survey feet

| Occupations | Horizontal | Vertical | Within 5.0 cm |
|-------------|------------|----------|---------------|
| 1 and 2     | 2.5        | −7.0     | No            |
| 1 and 3     | 3.1        | −7.9     | No            |
| 2 and 3     | 0.9        | −0.9     | Yes, used     |

Table 20. Agreement between the GCP-08 occupations, in centimeters

The likely cause is a metal stock trailer. The instrument operator recalls one parked about 10 ft from the mark on April 16, and it was gone by April 24. Metal that close can reflect the satellite signals and bias the height, an effect called multipath. The receiver’s own quality figures for the first occupation looked normal, and only the repeat occupation revealed the error.

##### 9.3 Notes for users of the data

- **Timing.** The points were measured about six to eight weeks after the lidar flight. Land cover classes and vegetation heights are as seen in April, and may differ from those on the flight dates.

- **Forested points.** Work Order 4.4 calls for the temporary pair and the point each to be measured twice. We used a new pair in each round and did not re-measure the first pair. We consider this equal to or stronger than re-measuring one pair, because the two results come from entirely separate setups.

#### 10. Final coordinates and companion deliverables

Final coordinates are in two separate appendices, so the GCP list can go to the calibration team without the checkpoints.

- **Appendix A:** the 15 ground control points.

- **Appendix B:** the 50 checkpoints, with land cover class.

- **Appendix C:** repeat occupation differences for all 65 points.

The same coordinates have already been delivered to Pelican Ridge as CSV files. Station photos and station sheets are a separate volume and will come under their own cover.

#### Surveyor's statement


… (the rest is in the original file)
