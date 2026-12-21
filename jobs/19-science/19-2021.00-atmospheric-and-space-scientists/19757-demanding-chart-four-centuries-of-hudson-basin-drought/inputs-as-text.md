# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ERCA\_JJA-PDSI\_v4\_NE\_1895-2025.nc

[Open the file](inputs/ERCA_JJA-PDSI_v4_NE_1895-2025.nc) · machine code (G-code), 101 KB

NC file (101 KB).

## ES-14\_Exhibit-Drafting-Standard\_Rev6.docx

[Open the file](inputs/ES-14_Exhibit-Drafting-Standard_Rev6.docx) · Word document, 39 KB

#### ES-14 Exhibit Drafting Standard

Applies to every figure, map and plate placed in a license application, a compliance filing or a public meeting. Revision 6 replaces Revision 5 (June 2021).

##### 1 Sheet

| **Item**    | **Requirement**                                                                                                                        |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Size        | 17 x 11 in, landscape. One plate to a page. One PDF for the set, fonts embedded.                                                       |
| Margins     | 1.0 in on the left (binding edge); 0.5 in on the other three sides. Nothing prints outside the margins except page color.              |
| Typeface    | Arial or a metric equivalent. No type below 9 pt anywhere on a plate, axis labels and source notes included. Headline 24 pt or larger. |
| Line weight | 0.5 pt minimum for anything the reader is expected to see.                                                                             |
| Resolution  | Vector where the content allows. Raster layers at 300 dpi at print size.                                                               |

##### 2 Text on the plate

- Headline: one sentence, in plain English, stating the finding. No abbreviations.

- Caption: 120 words or fewer. It must stand alone; readers will see boards out of order and photographed singly.

- Units and index names are explained on each plate where they are used.

- Source line: dataset, version and years for every series shown.

- Plates make statements about climate and hydrology, not about the Company's operations or intentions.

##### 3 Color and reproduction

Volume III of a license application is reproduced by the Commission's contractor in black and white. The same PDF is printed in color for boards and posted on the project website. One file serves all three. A plate must carry its full meaning in each form.

The design must also serve readers with red-green color vision deficiency. Company brand colors are not required on technical plates.

##### 4 Maps

- Regional maps are drawn in NAD83 / UTM zone 18N (EPSG:26918). Unprojected latitude-longitude plots are not accepted.

- Show state lines, the international boundary, and the project basin outline. Use the Company reference layers; they are generalized for page-size mapping.

- Scale bar in miles and kilometers. A north arrow is not needed if meridians or state lines make orientation plain.

- Where maps are compared, they share one extent and one scale.

- Company stations may be shown if they help the reader; they are not required on climate plates.

##### 5 Title block

Bottom right, within the margins. Eight fields, in this order:

| **Field**   | **Entry for Appendix E-9**         |
|-------------|------------------------------------|
| Company     | Hudson Mohawk Energy Corporation   |
| Project     | Upper Hudson Hydroelectric Project |
| Docket      | P-19204                            |
| Exhibit     | Exhibit E, Appendix E-9            |
| Plate       | E-9-1, E-9-2, and so on            |
| Revision    | 0 for first issue                  |
| Date        | Date of issue                      |
| Prepared by | Name and department                |

##### 6 Plotted data

Each plate filed with the Commission is accompanied by a workbook holding the values drawn on it: one sheet to a panel or series, with column headings, units and a note of source. A third party should be able to redraw the plate from the workbook without asking for anything else. Agencies do this.

##### 7 Changes in Revision 6

| **Section** | **Change**                                                                                   |
|-------------|----------------------------------------------------------------------------------------------|
| 1           | Minimum type size raised from 8 pt to 9 pt after comments on the 2022 recreation plates.     |
| 3           | Single-file rule added. Separate grayscale sets are no longer accepted by Licensing Records. |
| 4           | Projection fixed at UTM zone 18N; previously State Plane or UTM.                             |
| 6           | Section added.                                                                               |

## EWDA\_v2-1\_JJA-PDSI\_NE-subset\_1400-2005.nc

[Open the file](inputs/EWDA_v2-1_JJA-PDSI_NE-subset_1400-2005.nc) · machine code (G-code), 469 KB

NC file (469 KB).

## EWDA\_v2-1\_README.txt

[Open the file](inputs/EWDA_v2-1_README.txt) · text, 3 KB

```
EASTERN WOODLANDS DROUGHT ATLAS (EWDA), VERSION 2.1
Release notes and file description                           19 August 2024
===========================================================================

1. CONTENTS
   Gridded June-August (JJA) Palmer Drought Severity Index, one value per
   cell per year, 0.5 x 0.5 degree. Coordinates are cell centres. Values are
   stored as 16-bit integers; multiply by 0.01. Water cells are -32768.
   NetCDF-3 (classic). The northeast subset has 26 columns, 15 rows and
   606 years, 1400 to 2005 CE.

2. SIGN CONVENTION
   Negative is dry. Customary classes: -2.0 to -2.9 moderate, -3.0 to -3.9
   severe, -4.0 and below extreme; positive classes mirror these.

3. INSTRUMENTAL TARGET
   ERCA gridded JJA PDSI (v3 at the time of calibration; v4 agrees with v3
   to within 0.01 over 1895-2005). Potential evapotranspiration is from the
   Thornthwaite (1948) method. Index calibration period 1931-1990.

4. METHOD
   Point-by-point principal-components regression. For each cell the
   candidate predictors are the standardized ring-width chronologies within
   450 km of the cell centre. If fewer than five are available for a given
   year the radius is widened in 50 km steps until five are found.
   Calibration 1928-1978. Verification 1900-1927.

   Regressions are re-estimated each time a chronology drops out going back
   in time, so that each cell is a sequence of nested models. Regression
   output is released as estimated; nests are joined without adjustment.

5. VERIFICATION STATISTICS
   rsq_cal, re_ver, ce_ver and rmse_ver in the data file are those of the
   1900 nest at each cell (the full network). Statistics for earlier nests
   were not archived in v2.1. The chronologies, with their start years and
   the number of series through time, are in the network workbook.

6. PERIOD OF RECORD
   1400-1978   regression estimates
   1979-2005   ERCA v3 instrumental JJA PDSI, appended so that users have a
               continuous file to the year of release of v2.0. Many sites
               were last cored in the late 1970s and 1980s and have not
               been updated.

7. CHANGES SINCE v2.0 (2015)
   - Added sites HMP, JEW, PKM and SCH.
   - Corrected the land mask at Long Island and Cape Cod.
   - Corrected the year label of the Que. site LDT, which was one year late
     before 1612. No change to values after 1612.
   - v2.0 was distributed from 1500; v2.1 is distributed from 1400.

8. CITATION
   EWDA Project (2024). Eastern Woodlands Drought Atlas, version 2.1.
   Dataset, release 19 August 2024.

9. CONTACT
   Data desk, EWDA Project. Please quote file name and version.
```

## EWDA\_v2-1\_chronology-network\_NE.xlsx

[Open the file](inputs/EWDA_v2-1_chronology-network_NE.xlsx) · Excel workbook, 12 KB

**Sheet: Sites**

| Site ID | Site name | Species code | Species | Latitude | Longitude | Elevation (m) | First year | Last year | Mean interseries correlation (rbar) | Contributor lab |
|---|---|---|---|---|---|---|---|---|---|---|
| AMB | Amber Ledge Escarpment | THOC | Thuja occidentalis | 44.02 | -73.36 | 95 | 1388 | 2003 | 0.38 | Hudson Highlands TRL |
| BEA | Bear Pond North | THOC | Thuja occidentalis | 45.55 | -74.6 | 210 | 1537 | 1999 | 0.36 | Hudson Highlands TRL |
| BLK | Blackwater Fork (Va.) | TADI | Taxodium distichum | 36.78 | -76.88 | 5 | 1032 | 2005 | 0.37 | Allegheny Dendro Group |
| BRK | Brakabeen Cliffs | TSCA | Tsuga canadensis | 42.52 | -74.4 | 420 | 1502 | 2005 | 0.4 | St. Lawrence TRL |
| CHM | Chimneys Cove (Va.) | TSCA | Tsuga canadensis | 37.95 | -79.35 | 880 | 1572 | 2001 | 0.42 | Hudson Highlands TRL |
| CHX | Choctaw Bend (N.C.) | TADI | Taxodium distichum | 34.32 | -78.29 | 8 | 1188 | 2003 | 0.4 | St. Lawrence TRL |
| CRH | Cranberry Hollow | TSCA | Tsuga canadensis | 42.1 | -74.62 | 610 | 1538 | 2004 | 0.41 | Hudson Highlands TRL |
| DOV | Dover Furnace Slope | QUMO | Quercus montana | 41.7 | -73.57 | 330 | 1588 | 2002 | 0.36 | Penobscot TRL |
| DRY | Dry Fork Knob (W.Va.) | JUVI | Juniperus virginiana | 38.66 | -79.43 | 960 | 1124 | 2004 | 0.44 | Hudson Highlands TRL |
| EGL | Eagle Nest Preserve | PIST | Pinus strobus | 43.85 | -74.05 | 540 | 1561 | 2001 | 0.34 | Hudson Highlands TRL |
| FLP | Flowerpot Escarpment (Ont.) | THOC | Thuja occidentalis | 45.28 | -81.6 | 190 | 1247 | 2004 | 0.39 | Penobscot TRL |
| FRZ | Fraser Gulf | TSCA | Tsuga canadensis | 43.62 | -75.58 | 360 | 1549 | 2004 | 0.4 | Allegheny Dendro Group |
| GLN | Glenora Ravine | TSCA | Tsuga canadensis | 42.48 | -76.91 | 250 | 1556 | 2003 | 0.42 | Hudson Highlands TRL |
| HMP | Hampshire Notch | PIRU | Picea rubens | 44.18 | -71.42 | 790 | 1571 | 2005 | 0.37 | Allegheny Dendro Group |
| IRO | Ironbound Ridge | PIRI | Pinus rigida | 41.74 | -74.27 | 560 | 1452 | 2002 | 0.38 | Allegheny Dendro Group |
| JEW | Jewett Mountain | PIRU | Picea rubens | 42.22 | -74.28 | 990 | 1634 | 2005 | 0.36 | St. Lawrence TRL |
| KNX | Knox Plateau | QUAL | Quercus alba | 42.66 | -74.11 | 385 | 1671 | 2005 | 0.39 | St. Lawrence TRL |
| LDT | Lac du Tertre (Que.) | THOC | Thuja occidentalis | 48.46 | -79.28 | 265 | 1186 | 2002 | 0.36 | Penobscot TRL |
| LEI | Leicester Gorge | TSCA | Tsuga canadensis | 43.88 | -73.09 | 290 | 1555 | 2001 | 0.45 | Penobscot TRL |
| MTM | Mount Tamar | TSCA | Tsuga canadensis | 42.6 | -73.2 | 520 | 1519 | 2005 | 0.42 | Hudson Highlands TRL |
| NFK | Norfolk Great Swamp | PIST | Pinus strobus | 41.98 | -73.19 | 390 | 1689 | 2000 | 0.33 | Penobscot TRL |
| NSC | North Shore Cape (N.S.) | TSCA | Tsuga canadensis | 44.62 | -65.1 | 120 | 1683 | 2003 | 0.38 | Allegheny Dendro Group |
| OTT | Ottauquechee Bluff | TSCA | Tsuga canadensis | 43.64 | -72.46 | 260 | 1583 | 2003 | 0.41 | Penobscot TRL |
| PKM | Peekamoose Talus | QURU | Quercus rubra | 41.93 | -74.38 | 760 | 1702 | 2005 | 0.37 | St. Lawrence TRL |
| QBN | Quabbin East | QUAL | Quercus alba | 42.4 | -72.25 | 230 | 1744 | 2004 | 0.4 | Hudson Highlands TRL |
| RCK | Rock Rift | TSCA | Tsuga canadensis | 42.07 | -75.22 | 460 | 1577 | 2003 | 0.43 | Hudson Highlands TRL |
| SCH | Schunemunk Bench | QUMO | Quercus montana | 41.39 | -74.11 | 370 | 1651 | 2005 | 0.37 | Penobscot TRL |
| SUS | Susquehannock Rim | TSCA | Tsuga canadensis | 41.6 | -76.45 | 450 | 1592 | 2001 | 0.38 | Penobscot TRL |
| TUG | Tug Hill Margin | THOC | Thuja occidentalis | 43.78 | -75.8 | 410 | 1431 | 2002 | 0.35 | St. Lawrence TRL |
| UND | Underhill Hollow | TSCA | Tsuga canadensis | 44.53 | -72.85 | 600 | 1614 | 2002 | 0.39 | Penobscot TRL |
| WIL | Willsboro Palisade | THOC | Thuja occidentalis | 44.4 | -73.38 | 60 | 1569 | 2004 | 0.4 | St. Lawrence TRL |
| WNN | Wanakena Islands | PIST | Pinus strobus | 44.13 | -74.92 | 455 | 1610 | 2001 | 0.35 | St. Lawrence TRL |
| YEL | Yellow Barn Woods | QUAL | Quercus alba | 42.45 | -76.35 | 480 | 1723 | 2003 | 0.41 | St. Lawrence TRL |

**Sheet: Series by year**

| Site ID | 1400 | 1425 | 1450 | 1475 | 1500 | 1525 | 1550 | 1575 | 1600 | 1625 | 1650 | 1675 | 1700 | 1725 | 1750 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AMB | 1 | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 5 | 12 | 19 | 22 | 22 | 22 | 22 |
| BEA | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 8 | 12 | 16 | 20 | 20 | 20 | 20 | 20 |
| BLK | 36 | 38 | 39 | 41 | 43 | 44 | 44 | 44 | 44 | 44 | 44 | 44 | 44 | 44 | 44 |
| BRK | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 7 | 14 | 21 | 28 | 34 | 34 | 34 | 34 |
| CHM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 9 | 15 | 21 | 27 | 27 | 27 | 27 |
| CHX | 25 | 26 | 28 | 30 | 32 | 34 | 35 | 37 | 39 | 41 | 43 | 44 | 46 | 48 | 50 |
| CRH | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 12 | 19 | 26 | 31 | 31 | 31 | 31 |
| DOV | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 14 | 22 | 27 | 27 | 27 | 27 |
| DRY | 29 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| EGL | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 10 | 16 | 21 | 26 | 26 | 26 | 26 |
| FLP | 20 | 22 | 24 | 26 | 28 | 29 | 31 | 33 | 35 | 37 | 38 | 40 | 41 | 41 | 41 |
| FRZ | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 9 | 16 | 23 | 29 | 29 | 29 | 29 | 29 |
| GLN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 14 | 21 | 28 | 33 | 33 | 33 | 33 |
| HMP | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 11 | 20 | 28 | 36 | 36 | 36 | 36 |
| IRO | 0 | 0 | 0 | 1 | 2 | 2 | 3 | 3 | 5 | 12 | 19 | 26 | 30 | 30 | 30 |
| JEW | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 12 | 18 | 24 | 24 |
| KNX | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 9 | 15 | 21 |
| LDT | 25 | 27 | 28 | 30 | 32 | 34 | 36 | 37 | 38 | 38 | 38 | 38 | 38 | 38 | 38 |
| LEI | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| MTM | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 9 | 16 | 23 | 30 | 32 | 32 | 32 |
| NFK | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 9 | 14 |
| NSC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 11 | 16 |
| OTT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 16 | 24 | 27 | 27 | 27 | 27 |
| PKM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 14 |
| QBN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| RCK | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 19 | 28 | 29 | 29 | 29 | 29 |
| SCH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 16 | 23 | 30 |
| SUS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 10 | 16 | 22 | 28 | 28 | 28 |
| TUG | 0 | 0 | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 8 | 15 | 22 | 24 | 24 | 24 |
| UND | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 12 | 19 | 26 | 26 | 26 |
| WIL | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 9 | 16 | 22 | 25 | 25 | 25 | 25 |
| WNN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 12 | 18 | 24 | 30 | 30 |
| YEL | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 9 |

… (more columns in the original file)

**Sheet: Notes**

- EWDA v2.1 predictor network, northeast subset. Table issued with the August 2024 release.
- Series by year: number of measured series (cores) crossing the stated year in the standardized site chronology.
- rbar is the mean correlation between all pairs of detrended series at a site over their common interval, 1850-1950.
- Sites in Virginia, North Carolina, West Virginia, Nova Scotia, Ontario and northern Quebec are listed because they enter the candidate pool for one or more cells of the northeast subset.

## HMEC\_2016-open-house\_panel-4.pdf

[Open the file](inputs/HMEC_2016-open-house_panel-4.pdf) · PDF, 55 KB

```
1500
1550
1600
1650
1700
1750
1800
1850
1900
1950
2000
−6
−4
−2
0
2
4
6
Summer PDSI (June-August)
1960s drought
WETTER
DRIER
The 1960s: the worst drought in 500 years
Summer drought index, Hudson River basin above Green Island, 1500-2015
Palmer Drought Severity Index, June-August, basin mean. Tree-ring estimates (EWDA v2.0) 1500-1894; instrumental (ERCA v3) 1895-2015.
Black line: smoothed values. The index is zero in a normal summer, negative in a dry one.
Hudson Mohawk Energy Corporation
Safe Waters Open House 2016  |  Panel 4 of 9  |  Rev. B  |  12 April 2016
```

## HMEC\_hydro\_stations.csv

[Open the file](inputs/HMEC_hydro_stations.csv) · CSV table, 1 KB

| station\_id | station\_name | river | lat\_nad83 | lon\_nad83 | capacity\_mw | in\_service |
|---|---|---|---|---|---|---|
| E-01 | Harrow Falls | Sacandaga River | 43.316 | -73.842 | 31.5 | 1930 |
| E-02 | Corbin Mills | Hudson River | 43.224 | -73.835 | 11.2 | 1922 |
| E-03 | Palmerton | Hudson River | 43.262 | -73.7 | 48.0 | 1954 |
| E-04 | Baker Eddy | Hudson River | 43.292 | -73.592 | 3.6 | 1913 |
| E-05 | Stillwater Bend | Hudson River | 42.94 | -73.655 | 6.8 | 1911 |
| E-06 | Schaghticote Gorge | Hoosic River | 42.905 | -73.6 | 16.4 | 1908 |
| M-01 | Trenton Cascades | West Canada Creek | 43.272 | -75.155 | 28.6 | 1901 |
| M-02 | Canajo Dam | Mohawk River | 42.915 | -74.57 | 4.1 | 1917 |
| M-03 | Crescent Reach | Mohawk River | 42.806 | -73.73 | 11.8 | 1925 |
| M-04 | Burtonsville | Schoharie Creek | 42.805 | -74.26 | 2.3 | 1928 |

## HMEC\_reference\_layers.geojson

[Open the file](inputs/HMEC_reference_layers.geojson) · map data, 8 KB

```
{"type": "FeatureCollection", "name": "HMEC_reference_layers_generalized", "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}}, "features": [{"type": "Feature", "properties": {"layer": "state", "name": "New York"}, "geometry": {"type": "MultiPolygon", "coordinates": [[[[-79.762, 42.27], [-79.762, 42.0], [-78.0, 42.0], [-76.5, 42.0], [-75.35, 42.0], [-75.28, 41.95], [-75.17, 41.87], [-75.07, 41.81], [-75.05, 41.75], [-75.05, 41.61], [-74.98, 41.49], [-74.89, 41.45], [-74.75, 41.42], [-74.695, 41.357], [-74.3, 41.17], [-73.9, 40.998], [-73.94, 40.87], [-74.02, 40.7], [-73.93, 40.79], [-73.79, 40.86], [-73.66, 40.99], [-73.73, 41.1], [-73.48, 41.21], [-73.55, 41.3], [-73.49, 42.05], [-73.508, 42.086], [-73.265, 42.746], [-73.29, 42.8], [-73.28, 42.94], [-73.25, 43.53], [-73.3, 43.6], [-73.43, 43.58], [-73.35, 43.77], [-73.39, 43.82], [-73.41, 44.02], [-73.31, 44.26], [-73.33, 44.55], [-73.37, 44.85], [-73.343, 45.011], [-74.72, 44.999], [-75.0, 44.96], [-75.3, 44.84], [-75.76, 44.52], [-76.0, 44.35], [-76.16, 44.28], [-76.31, 44.2], [-76.36, 44.1], [-76.13, 44.02], [-76.21, 43.92], [-76.23, 43.8], [-76.2, 43.55], [-76.51, 43.47], [-76.72, 43.34], [-77.0, 43.28], [-77.5, 43.26], [-77.73, 43.34], [-78.0, 43.37], [-78.5, 43.37], [-79.06, 43.26], [-79.05, 43.14], [-79.02, 43.07], [-78.91, 42.95], [-78.9, 42.88], [-78.87, 42.8], [-79.05, 42.69], [-79.14, 42.56], [-79.33, 42.49], [-79.762, 42.27]]], [[[-74.03, 40.62], [-73.95, 40.75], [-73.75, 40.83], [-73.6, 40.9], [-73.1, 40.96], [-72.6, 40.98], [-72.29, 41.15], [-72.45, 41.03], [-72.58, 40.92], [-72.3, 41.0], [-71.87, 41.07], [-72.4, 40.86], [-73.0, 40.67], [-73.6, 40.58], [-74.0, 40.57], [-74.03, 40.62]]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "Connecticut"}, "geometry": {"type": "Polygon", "coordinates": [[[-73.66, 40.99], [-73.73, 41.1], [-73.48, 41.21], [-73.55, 41.3], [-73.49, 42.05], [-72.8, 42.035], [-71.8, 42.02], [-71.79, 41.6], [-71.86, 41.32], [-72.3, 41.28], [-72.9, 41.25], [-73.2, 41.15], [-73.4, 41.06], [-73.66, 40.99]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "Rhode Island"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8, 42.02], [-71.79, 41.6], [-71.86, 41.32], [-71.48, 41.37], [-71.42, 41.48], [-71.36, 41.72], [-71.33, 41.46], [-71.12, 41.5], [-71.2, 41.68], [-71.34, 41.8], [-71.38, 42.02], [-71.8, 42.02]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "Massachusetts"}, "geometry": {"type": "Polygon", "coordinates": [[[-73.49, 42.05], [-73.508, 42.086], [-73.265, 42.746], [-72.46, 42.727], [-71.29, 42.7], [-71.19, 42.79], [-71.05, 42.86], [-70.82, 42.87], [-70.6, 42.66], [-70.88, 42.5], [-71.02, 42.32], [-70.75, 42.22], [-70.65, 41.97], [-70.5, 41.78], [-70.25, 41.72], [-70.02, 41.8], [-70.07, 41.92], [-70.2, 42.08], [-70.02, 42.02], [-69.93, 41.8], [-69.97, 41.66], [-70.2, 41.64], [-70.66, 41.53], [-70.9, 41.6], [-71.12, 41.5], [-71.2, 41.68], [-71.34, 41.8], [-71.38, 42.02], [-71.8, 42.02], [-72.8, 42.035], [-73.49, 42.05]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "Vermont"}, "geometry": {"type": "Polygon", "coordinates": [[[-73.265, 42.746], [-73.29, 42.8], [-73.28, 42.94], [-73.25, 43.53], [-73.3, 43.6], [-73.43, 43.58], [-73.35, 43.77], [-73.39, 43.82], [-73.41, 44.02], [-73.31, 44.26], [-73.33, 44.55], [-73.37, 44.85], [-73.343, 45.011], [-71.5, 45.013], [-71.5, 44.7], [-71.6, 44.48], [-72.05, 44.28], [-72.06, 44.05], [-72.2, 43.77], [-72.39, 43.5], [-72.45, 43.15], [-72.55, 42.87], [-72.46, 42.727], [-73.265, 42.746]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "New Hampshire"}, "geometry": {"type": "Polygon", "coordinates": [[[-72.46, 42.727], [-72.55, 42.87], [-72.45, 43.15], [-72.39, 43.5], [-72.2, 43.77], [-72.06, 44.05], [-72.05, 44.28], [-71.6, 44.48], [-71.5, 44.7], [-71.5, 45.013], [-71.41, 45.22], [-71.28, 45.3], [-71.084, 45.305], [-70.98, 43.57], [-70.97, 43.37], [-70.82, 43.24], [-70.7, 43.07], [-70.82, 42.87], [-71.05, 42.86], [-71.19, 42.79], [-71.29, 42.7], [-72.46, 42.727]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "Maine"}, "geometry": {"type": "Polygon", "coordinates": [[[-70.7, 43.07], [-70.82, 43.24], [-70.97, 43.37], [-70.98, 43.57], [-71.084, 45.305], [-70.83, 45.4], [-70.4, 45.73], [-70.25, 45.95], [-70.3, 46.19], [-70.05, 46.41], [-69.997, 46.69], [-69.23, 47.46], [-69.05, 47.43], [-69.05, 47.3], [-68.9, 47.18], [-68.3, 47.36], [-67.95, 47.2], [-67.79, 47.07], [-67.78, 45.94], [-67.8, 45.7], [-67.45, 45.6], [-67.43, 45.3], [-67.3, 45.13], [-66.98, 44.81], [-67.6, 44.53], [-68.2, 44.33], [-68.8, 44.45], [-69.06, 44.07], [-69.5, 43.85], [-70.0, 43.75], [-70.22, 43.6], [-70.4, 43.38], [-70.56, 43.3], [-70.7, 43.07]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "Pennsylvania"}, "geometry": {"type": "Polygon", "coordinates": [[[-79.762, 42.27], [-79.762, 42.0], [-78.0, 42.0], [-76.5, 42.0], [-75.35, 42.0], [-75.28, 41.95], [-75.17, 41.87], [-75.07, 41.81], [-75.05, 41.75], [-75.05, 41.61], [-74.98, 41.49], [-74.89, 41.45], [-74.75, 41.42], [-74.695, 41.357], [-74.87, 41.22], [-75.12, 41.0], [-75.08, 40.87], [-75.2, 40.73], [-75.2, 40.62], [-75.06, 40.42], [-74.75, 40.18], [-75.14, 39.9], [-75.42, 39.8], [-75.6, 39.84], [-75.788, 39.722], [-80.519, 39.721], [-80.519, 41.977], [-80.1, 42.16], [-79.762, 42.27]]]}}, {"type": "Feature", "properties": {"layer": "state", "name": "New Jersey"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.42, 39.8], [-75.14, 39.9], [-74.75, 40.18], [-75.06, 40.42], [-75.2, 40.62], [-75.2, 40.73], [-75.08, 40.87], [-75.12, 41.0], [-74.87, 41.22], [-74.695, 41.357], [-74.3, 41.17], [-73.9, 40.998], [-73.94, 40.87], [-74.02, 40.7], [-74.05, 40.65], [-74.2, 40.63], [-74.25, 40.48], [-73.98, 40.45], [-74.0, 40.1], [-74.1, 39.75], [-74.6, 39.25], [-74.95, 38.93], [-74.93, 39.17], [-75.3, 39.3], [-75.55, 39.6], [-75.42, 39.8]]]}}, {"type": "Feature", "properties": {"layer": "country", "name": "Canada (part)"}, "geometry": {"type": "Polygon", "coordinates": [[[-73.343, 45.011], [-74.72, 44.999], [-75.0, 44.96], [-75.3, 44.84], [-75.76, 44.52], [-76.0, 44.35], [-76.16, 44.28], [-76.31, 44.2], [-76.55, 44.2], [-77.0, 44.02], [-77.5, 43.97], [-78.2, 43.93], [-79.0, 43.82], [-79.4, 43.63], [-79.8, 43.3], [-79.06, 43.26], [-79.05, 43.14], [-79.02, 43.07], [-78.91, 42.95], [-78.9, 42.88], [-79.5, 42.87], [-80.2, 42.78], [-80.5, 42.62], [-81.0, 42.66], [-81.0, 44.75], [-80.6, 44.5], [-80.0, 44.5], [-80.05, 44.9], [-80.6, 45.6], [-81.0, 45.95], [-81.0, 48.0], [-66.0, 48.0], [-66.0, 45.2], [-66.98, 45.05], [-66.98, 44.81], [-67.3, 45.13], [-67.43, 45.3], [-67.45, 45.6], [-67.8, 45.7], [-67.78, 45.94], [-67.79, 47.07], [-67.95, 47.2], [-68.3, 47.36], [-68.9, 47.18], [-69.05, 47.3], [-69.05, 47.43], [-69.23, 47.46], [-69.997, 46.69], [-70.05, 46.41], [-70.3, 46.19], [-70.25, 45.95], [-70.4, 45.73], [-70.83, 45.4], [-71.084, 45.305], [-71.28, 45.3], [-71.41, 45.22], [-71.5, 45.013], [-73.343, 45.011]]]}}, {"type": "Feature", "properties": {"layer": "basin", "name": "Hudson River basin above Green Island", "area_sqmi": 8100}, "geometry": {"type": "Polygon", "coordinates": [[[-73.69, 42.73], [-73.803, 42.682], [-73.96, 42.634], [-74.064, 42.461], [-73.995, 42.298], [-74.047, 42.144], [-74.203, 42.125], [-74.351, 42.221], [-74.412, 42.432], [-74.612, 42.624], [-74.83, 42.797], [-75.091, 42.864], [-75.265, 42.97], [-75.352, 43.104], [-75.334, 43.258], [-75.213, 43.392], [-75.021, 43.44], [-74.873, 43.546], [-74.725, 43.623], [-74.621, 43.7], [-74.525, 43.853], [-74.351, 43.949], [-74.134, 44.045], [-73.934, 44.084], [-73.786, 43.93], [-73.699, 43.69], [-73.629, 43.44], [-73.455, 43.373], [-73.264, 43.306], [-73.107, 43.239], [-73.055, 43.037], [-73.09, 42.797], [-73.159, 42.528], [-73.281, 42.509], [-73.42, 42.663], [-73.542, 42.711], [-73.69, 42.73]]]}}]}
```

## NEDA\_r3\_JJA-PDSI\_30yr-means\_by-run.nc

[Open the file](inputs/NEDA_r3_JJA-PDSI_30yr-means_by-run.nc) · machine code (G-code), 216 KB

NC file (216 KB).

## NEDA\_r3\_catalogue.xlsx

[Open the file](inputs/NEDA_r3_catalogue.xlsx) · Excel workbook, 8 KB

**Sheet: Models**

| Model | Modelling centre | Runs in r3 | Members | Equilibrium climate sensitivity (K) | Transient climate response (K) | Nominal atmosphere resolution | Scenarios | Added to archive |
|---|---|---|---|---|---|---|---|---|
| ARGO-CM6 | Argo Climate Consortium | 1 | r1i1p1f1 | 3.1 | 1.8 | 100 km | historical, ssp245, ssp585 | 2024-03-04 |
| BOREAL-ESM2 | Boreal Earth System Centre | 1 | r1i1p1f1 | 2.7 | 1.6 | 125 km | historical, ssp245, ssp585 | 2024-04-05 |
| CALDERA-LR | Caldera Modelling Institute | 1 | r1i1p1f1 | 3 | 1.7 | 200 km | historical, ssp245, ssp585 | 2024-05-06 |
| CORVUS-ESM3 | Corvus National Laboratory | 12 | r1i1p1f1 to r12i1p1f1 | 5.4 | 2.7 | 100 km | historical, ssp245, ssp585 | 2024-06-07 |
| DELTA-CM5 | Delta Ocean-Atmosphere Group | 1 | r1i1p1f1 | 2.5 | 1.5 | 100 km | historical, ssp245, ssp585 | 2024-07-08 |
| FJORD-ESM2 | Fjord Climate Centre | 1 | r1i1p1f1 | 2.6 | 1.5 | 100 km | historical, ssp245, ssp585 | 2024-08-09 |
| HALDANE-GC4 | Haldane Met Centre | 1 | r1i1p1f1 | 5.5 | 2.6 | 60 km | historical, ssp245, ssp585 | 2024-09-10 |
| IBIS-CM6A | Institut Ibis | 5 | r1i1p1f1 to r5i1p1f1 | 4.5 | 2.3 | 150 km | historical, ssp245, ssp585 | 2024-10-11 |
| KESTREL-ESM | Kestrel Research Partnership | 1 | r1i1p1f1 | 3.8 | 2 | 100 km | historical, ssp245, ssp585 | 2024-11-12 |
| MERIDIAN-CM3 | Meridian Centre | 1 | r1i1p1f1 | 3.2 | 1.8 | 150 km | historical, ssp245, ssp585 | 2024-03-13 |
| ORION-E2 | Orion Space Studies Division | 1 | r1i1p1f1 | 2.9 | 1.7 | 200 km | historical, ssp245, ssp585 | 2024-04-14 |
| PELICAN-ESM1 | Pelican Coastal Science Centre | 1 | r1i1p1f1 | 3.6 | 1.9 | 100 km | historical, ssp245, ssp585 | 2024-05-15 |
| TASMAN-CM2 | Tasman Institute | 1 | r1i1p1f1 | 3.9 | 2.1 | 125 km | historical, ssp245, ssp585 | 2024-06-16 |

**Sheet: Variables**

| Name | File | Units | Definition |
|---|---|---|---|
| gsat\_anom\_K | annual csv | K | Global mean surface air temperature, annual, relative to the model's own 1850-1900 mean. |
| tas\_jja\_C | annual csv | deg C | June-August mean 2 m temperature, basin mean. |
| pr\_jja\_mm | annual csv | mm | June-August total precipitation, basin mean. |
| pr\_ann\_mm | annual csv | mm | January-December total precipitation, basin mean. |
| pdsi\_tho | annual csv; 30-yr means nc | 1 | June-August PDSI. Potential evapotranspiration from monthly mean temperature and day length (Thornthwaite 1948). Same formulation as the ERCA v4 and EWDA v2.1 grids. |
| pdsi\_pmn | annual csv; 30-yr means nc | 1 | June-August PDSI. Potential evapotranspiration from FAO-56 Penman-Monteith reference equation using model temperature, humidity, wind and net radiation. |

**Sheet: Processing notes**

- Northeast Downscaled Ensemble Archive, release 3. Catalogue revised 30 June 2025.
- 1. All runs are bias-corrected to ERCA v4 station-based temperature and precipitation over 1950-2014 and statistically downscaled to the 0.5 degree ERCA/EWDA grid.
- 2. PDSI is calibrated for each model on that model's bias-corrected 1931-1990 climate. Index values are on the same scale as ERCA v4.
- 3. Centres contributed whatever members they had available at the time of release. Nothing has been averaged or screened.
- 4. "historical" covers 1950-2014. Scenario segments begin in 2015 and continue the historical run with the same member label.
- 5. Basin means in the annual file use cell areas clipped to the Hudson River basin above Green Island (layer "basin" in the reference layers file).
- 6. The vegetation response to CO2 is not represented in either evapotranspiration formulation.
- 7. The 30-year windows are 1971-2000 (historical), 2040-2069 and 2070-2099. Each window value in the gridded file is the simple mean of thirty June-August values from the annual series at that cell.

## NEDA\_r3\_upper-Hudson\_annual\_1950-2099.csv

[Open the file](inputs/NEDA_r3_upper-Hudson_annual_1950-2099.csv) · CSV table, 445 KB

| model | member | scenario | year | gsat\_anom\_K | tas\_jja\_C | pr\_jja\_mm | pr\_ann\_mm | pdsi\_tho | pdsi\_pmn |
|---|---|---|---|---|---|---|---|---|---|
| ARGO-CM6 | r1i1p1f1 | historical | 1950 | 0.322 | 20.1 | 279.7 | 1029.9 | -1.91 | -2.39 |
| ARGO-CM6 | r1i1p1f1 | historical | 1951 | 0.307 | 19.44 | 267.4 | 1141.0 | -2.03 | -2.23 |
| ARGO-CM6 | r1i1p1f1 | historical | 1952 | 0.015 | 18.87 | 270.4 | 868.0 | -0.26 | -0.21 |
| ARGO-CM6 | r1i1p1f1 | historical | 1953 | 0.26 | 19.53 | 350.0 | 1119.2 | 2.86 | 2.63 |
| ARGO-CM6 | r1i1p1f1 | historical | 1954 | 0.352 | 18.36 | 342.4 | 1265.7 | 2.34 | 2.61 |
| ARGO-CM6 | r1i1p1f1 | historical | 1955 | 0.3 | 18.93 | 291.1 | 1114.0 | -1.32 | -1.29 |
| ARGO-CM6 | r1i1p1f1 | historical | 1956 | 0.175 | 19.51 | 271.8 | 1129.4 | -3.73 | -3.94 |
| ARGO-CM6 | r1i1p1f1 | historical | 1957 | 0.22 | 18.66 | 347.2 | 923.6 | -0.16 | -0.01 |
| ARGO-CM6 | r1i1p1f1 | historical | 1958 | 0.169 | 18.81 | 284.5 | 1110.6 | -0.47 | -0.37 |
| ARGO-CM6 | r1i1p1f1 | historical | 1959 | 0.014 | 18.67 | 369.2 | 1135.7 | -0.8 | -0.65 |
| ARGO-CM6 | r1i1p1f1 | historical | 1960 | 0.036 | 18.34 | 315.7 | 1065.3 | 0.63 | 0.93 |
| ARGO-CM6 | r1i1p1f1 | historical | 1961 | 0.221 | 19.07 | 280.1 | 1056.0 | -2.11 | -2.12 |
| ARGO-CM6 | r1i1p1f1 | historical | 1962 | 0.352 | 18.94 | 262.0 | 1210.4 | -2.17 | -2.12 |
| ARGO-CM6 | r1i1p1f1 | historical | 1963 | 0.342 | 20.29 | 220.2 | 1140.0 | -1.77 | -2.3 |
| ARGO-CM6 | r1i1p1f1 | historical | 1964 | 0.193 | 19.19 | 270.2 | 1012.5 | -0.98 | -1.04 |
| ARGO-CM6 | r1i1p1f1 | historical | 1965 | 0.309 | 20.4 | 262.4 | 955.0 | -0.48 | -1.06 |
| ARGO-CM6 | r1i1p1f1 | historical | 1966 | 0.169 | 19.95 | 262.4 | 804.2 | -1.03 | -1.41 |
| ARGO-CM6 | r1i1p1f1 | historical | 1967 | 0.222 | 19.03 | 227.1 | 1079.0 | -3.03 | -3.01 |
| ARGO-CM6 | r1i1p1f1 | historical | 1968 | 0.288 | 19.75 | 225.9 | 971.1 | -2.77 | -3.06 |
| ARGO-CM6 | r1i1p1f1 | historical | 1969 | 0.346 | 19.42 | 169.8 | 986.7 | -3.16 | -3.3 |
| ARGO-CM6 | r1i1p1f1 | historical | 1970 | 0.362 | 19.61 | 219.5 | 1077.7 | -3.56 | -3.78 |
| ARGO-CM6 | r1i1p1f1 | historical | 1971 | 0.246 | 18.08 | 235.3 | 1120.5 | -2.47 | -2.03 |
| ARGO-CM6 | r1i1p1f1 | historical | 1972 | 0.155 | 19.41 | 282.6 | 916.4 | -3.13 | -3.26 |
| ARGO-CM6 | r1i1p1f1 | historical | 1973 | 0.27 | 17.71 | 299.1 | 1080.9 | 1.83 | 2.43 |
| ARGO-CM6 | r1i1p1f1 | historical | 1974 | 0.234 | 19.59 | 272.2 | 1226.1 | 1.11 | 0.9 |
| ARGO-CM6 | r1i1p1f1 | historical | 1975 | 0.444 | 20.2 | 282.5 | 996.4 | -0.35 | -0.81 |
| ARGO-CM6 | r1i1p1f1 | historical | 1976 | 0.46 | 19.67 | 275.6 | 960.0 | -1.17 | -1.39 |
| ARGO-CM6 | r1i1p1f1 | historical | 1977 | 0.395 | 18.84 | 352.1 | 1178.8 | -0.41 | -0.27 |
| ARGO-CM6 | r1i1p1f1 | historical | 1978 | 0.539 | 17.43 | 306.8 | 969.6 | -1.51 | -0.75 |
| ARGO-CM6 | r1i1p1f1 | historical | 1979 | 0.51 | 18.47 | 341.8 | 1026.4 | 2.52 | 2.84 |
| ARGO-CM6 | r1i1p1f1 | historical | 1980 | 0.594 | 19.81 | 264.0 | 1139.5 | -0.94 | -1.18 |
| ARGO-CM6 | r1i1p1f1 | historical | 1981 | 0.771 | 19.6 | 307.8 | 1155.1 | -1.0 | -1.14 |
| ARGO-CM6 | r1i1p1f1 | historical | 1982 | 0.714 | 20.08 | 290.7 | 1113.2 | -0.98 | -1.32 |
| ARGO-CM6 | r1i1p1f1 | historical | 1983 | 0.619 | 20.22 | 288.5 | 1012.6 | -1.85 | -2.24 |
| ARGO-CM6 | r1i1p1f1 | historical | 1984 | 0.563 | 20.19 | 340.1 | 1154.7 | -0.1 | -0.47 |
| ARGO-CM6 | r1i1p1f1 | historical | 1985 | 0.627 | 20.38 | 281.4 | 1026.4 | -1.88 | -2.32 |
| ARGO-CM6 | r1i1p1f1 | historical | 1986 | 0.441 | 19.5 | 303.1 | 1032.2 | -2.04 | -2.09 |
| ARGO-CM6 | r1i1p1f1 | historical | 1987 | 0.457 | 18.64 | 350.2 | 1132.5 | 0.59 | 0.92 |
| ARGO-CM6 | r1i1p1f1 | historical | 1988 | 0.738 | 18.37 | 297.6 | 1241.2 | 0.75 | 1.2 |
| ARGO-CM6 | r1i1p1f1 | historical | 1989 | 0.582 | 20.13 | 344.0 | 1143.7 | 2.27 | 1.97 |
| ARGO-CM6 | r1i1p1f1 | historical | 1990 | 0.682 | 19.43 | 318.3 | 1167.6 | 2.27 | 2.28 |
| ARGO-CM6 | r1i1p1f1 | historical | 1991 | 0.505 | 19.08 | 382.6 | 1337.6 | 4.71 | 4.9 |
| ARGO-CM6 | r1i1p1f1 | historical | 1992 | 0.559 | 18.1 | 337.2 | 1153.4 | 4.44 | 5.08 |
| ARGO-CM6 | r1i1p1f1 | historical | 1993 | 0.663 | 18.82 | 313.4 | 1112.5 | 0.51 | 0.88 |
| ARGO-CM6 | r1i1p1f1 | historical | 1994 | 0.64 | 19.57 | 294.2 | 896.5 | 0.2 | 0.27 |
| ARGO-CM6 | r1i1p1f1 | historical | 1995 | 0.725 | 19.2 | 321.4 | 1116.1 | 0.48 | 0.74 |
| ARGO-CM6 | r1i1p1f1 | historical | 1996 | 0.616 | 19.22 | 327.5 | 1051.1 | 2.07 | 2.35 |
| ARGO-CM6 | r1i1p1f1 | historical | 1997 | 0.68 | 20.34 | 287.6 | 1234.3 | 0.52 | 0.35 |
| ARGO-CM6 | r1i1p1f1 | historical | 1998 | 0.848 | 21.08 | 322.5 | 1059.0 | 0.07 | -0.39 |
| ARGO-CM6 | r1i1p1f1 | historical | 1999 | 0.87 | 21.07 | 317.2 | 1223.1 | 3.46 | 3.03 |
| ARGO-CM6 | r1i1p1f1 | historical | 2000 | 0.793 | 20.24 | 266.8 | 1197.2 | -0.46 | -0.5 |
| ARGO-CM6 | r1i1p1f1 | historical | 2001 | 0.863 | 19.37 | 257.2 | 1150.4 | -1.78 | -1.41 |
| ARGO-CM6 | r1i1p1f1 | historical | 2002 | 0.863 | 19.66 | 264.0 | 1137.0 | -0.91 | -0.63 |
| ARGO-CM6 | r1i1p1f1 | historical | 2003 | 0.842 | 19.68 | 300.3 | 1034.0 | -0.22 | 0.08 |
| ARGO-CM6 | r1i1p1f1 | historical | 2004 | 0.857 | 20.6 | 304.9 | 1060.4 | -1.03 | -1.09 |
| ARGO-CM6 | r1i1p1f1 | historical | 2005 | 0.836 | 19.21 | 286.4 | 1316.9 | -0.11 | 0.46 |
| ARGO-CM6 | r1i1p1f1 | historical | 2006 | 0.951 | 20.26 | 313.8 | 1075.2 | -0.5 | -0.35 |
| ARGO-CM6 | r1i1p1f1 | historical | 2007 | 1.042 | 18.46 | 384.3 | 1094.5 | 0.61 | 1.56 |
| ARGO-CM6 | r1i1p1f1 | historical | 2008 | 0.88 | 18.93 | 287.9 | 957.1 | -1.14 | -0.35 |

… (6,521 more rows in the original file)
