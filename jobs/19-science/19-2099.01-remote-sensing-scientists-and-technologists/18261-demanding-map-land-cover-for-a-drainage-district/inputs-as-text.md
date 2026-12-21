# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_B\_Mapping\_Specification\_rev2.docx

[Open the file](inputs/Exhibit_B_Mapping_Specification_rev2.docx) · Word document, 38 KB

**MUSTANG SLOUGH DRAINAGE DISTRICT NO. 3**

**Exhibit B to Professional Services Agreement 26-014  
Land Cover Mapping Specification**

Prepared by David Hussain, P.E., District Engineer. Rev. 2, 9 June 2026. Replaces Rev. 1 of 21 April 2026 (legend definitions and Section 5 revised).

#### 1. Purpose

The map replaces the District’s 2021 land cover map. It will be used to set runoff coefficients in the District drainage model and to report developed area to the Board under Policy 6.3.

#### 2. Area and grid

The map covers all land inside the District boundary (MSDD_boundary.geojson). It is delivered on the grid of the supplied imagery: WGS 84 / UTM zone 15N (EPSG:32615), 20 m cells, upper left corner 236000 E, 3264000 N, 400 columns by 400 rows. A cell belongs to the District if its center falls inside the boundary. Cells outside the District are coded 0.

#### 3. Map date

The map shows land cover as it stood on 28 June 2026.

#### 4. Legend

Use the eight classes below and no others. The last column gives the code for the same class in the 2021 map.

| **Code** | **Class**                 | **Definition**                                                                                                                                                    | **Map color (RGB)** | **2021 code** |
|----------|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|---------------|
| 1        | Open Water                | Water present through the year: the slough, its tributary, the laterals, lakes, reservoirs, detention ponds, stock ponds.                                         | 62, 109, 181        | 11            |
| 2        | Developed, High Intensity | Impervious surface covers about 60 percent or more of the ground: stores, warehouses, industrial yards, the divided highway.                                      | 168, 0, 15          | 24            |
| 3        | Developed, Low Intensity  | Residential land with its yards, streets and small open spaces, including houses on large lots. A tract counts as developed once streets and houses are in place. | 240, 160, 160       | 22            |
| 4        | Barren / Transitional     | Ground stripped or graded for construction; borrow and fill sites. Farmland between crops does not belong here.                                                   | 179, 174, 163       | 31            |
| 5        | Cultivated Crops          | Land in the annual crop rotation at any stage: rice, crawfish, cotton, corn, milo, and ground idle within the rotation.                                           | 222, 170, 72        | 82            |
| 6        | Pasture / Grassland       | Improved pasture, hay meadow, rough pasture and prairie with scattered brush.                                                                                     | 228, 226, 138       | 81            |
| 7        | Woody Vegetation          | Trees or tall shrubs over most of the ground: creek bottoms, tallow, oak mottes, woodlots.                                                                        | 40, 105, 52         | 41            |
| 8        | Emergent Wetland          | Natural low ground with rooted marsh plants, wet for a good part of the growing season.                                                                           | 110, 190, 185       | 95            |

Two-lane roads, farm roads and driveways are not mapped. Give them the class of the land on either side.

#### 5. Smallest mapped area

Classes 2 to 8: 1.0 acre. Class 1: 0.25 acre. Anything smaller takes the class of the land around it. Cells touching at an edge or a corner count as one patch. Mustang Slough, its tributary and the laterals shall run unbroken across the map, except where the highway crosses them.

#### 6. Completeness

Every cell inside the District carries a class from 1 to 8. There is no “unclassified” or “cloud” class.

#### 7. Accuracy

Overall accuracy shall be at least 85 percent. User’s accuracy and producer’s accuracy shall each be at least 80 percent for every class. The figures shall describe the map as delivered, shall follow accepted good practice for land cover accuracy and area estimation, and shall be given with 95 percent confidence intervals. The area of each class shall be reported in acres on the same footing.

#### 8. Products

- MSDD_landcover_2026.tif: single-band 8-bit GeoTIFF, codes 0 to 8.

- MSDD_landcover_2026_map.pdf: one sheet, 11 by 17 inches, suitable for display at a Board meeting and for printing.

- MSDD_landcover_2026_tables.xlsx: area by class, error matrix, accuracy figures and their workings.

- MSDD_landcover_2026_memo (.docx or .pdf): three pages at most, addressed to the General Manager, for readers who are not mapping specialists.

#### 9. Policy 6.3 (extract)

“When developed land, being the High and Low Intensity classes together, exceeds twenty-five percent (25%) of the District, the Board shall commission a restudy of the Master Drainage Plan within the same fiscal year.” Adopted 14 February 2017.

## MSDD\_2021\_Land\_Cover\_Report.pdf

[Open the file](inputs/MSDD_2021_Land_Cover_Report.pdf) · PDF, 125 KB

```
--- page 1 of 3 ---
Caney Bend Mapping Associates   |   Job 21-0388   |   Final, 17 December 2021
Page 1
Land Cover Map of Mustang Slough Drainage District No. 3,
2021
Final report to the Board. Jose Wagner, GISP, Caney Bend Mapping Associates, Angleton, Texas. 17 December 2021.
Summary
This report describes the first satellite land cover map of the District. The map was made from one
Sentinel-2 image taken on 24 April 2021. It covers 12,634.8 acres in eight classes. Developed land, high and
low intensity together, covers 2,074 acres, or 16.4 percent of the District.
Image and method
The image was resampled to 20 m cells in UTM zone 15N. A maximum likelihood classifier was trained on
64 sites chosen on the image. The result was smoothed with a 3 by 3 majority filter. Single houses and
scattered lots under trees are hard to separate from pasture at this cell size, and the analyst did not edit them
by hand.
Area by class
Table 1. Area of each class inside the District, from the cell count of the map.
Code
Class
Cells
Acres
Percent
11
Open Water
5,927
585.8
4.6
24
Developed, High Intensity
6,368
629.4
5.0
22
Developed, Low Intensity
14,618
1,444.9
11.4
31
Barren / Transitional
2,797
276.5
2.2
82
Cultivated Crops
28,219
2,789.2
22.1
81
Pasture / Grassland
53,001
5,238.7
41.5
41
Woody Vegetation
14,259
1,409.4
11.2
95
Emergent Wetland
2,640
260.9
2.1
Total
127,829
12,634.8
100.0

--- page 2 of 3 ---
Caney Bend Mapping Associates   |   Job 21-0388   |   Final, 17 December 2021
Page 2
Figure 1. Land cover, April 2021. Coordinates in meters, UTM zone 15N.

--- page 3 of 3 ---
Caney Bend Mapping Associates   |   Job 21-0388   |   Final, 17 December 2021
Page 3
Accuracy check
The map was checked against 520 points. Points were drawn at random within each class of the finished
map, inside the District, and labeled from 2021 aerial photography and site visits. Table 2 gives the counts.
Of the 520 points, 390 were mapped correctly, an overall accuracy of 75.0 percent.
Table 2. Error matrix in points. Rows are the class on the map. Columns are the class on the ground.
Map \ Ground
Water
Dev. high
Dev. low
Barren
Crops
Pasture
Woody
Wetland
Total
Water
22
0
0
0
25
1
2
0
50
Dev. high
0
49
0
0
0
0
1
0
50
Dev. low
0
0
73
0
1
1
0
0
75
Barren
0
0
0
11
28
1
0
0
40
Crops
0
0
1
0
71
18
0
0
90
Pasture
0
0
17
0
8
91
2
7
125
Woody
1
0
2
0
2
3
42
0
50
Wetland
0
2
0
0
4
2
1
31
40
Total
23
51
93
11
139
117
48
38
520
Most of the errors lie between crops and other open land. Wetland was also confused with pasture in places.
Files
The map was delivered as MSDD_landcover_2021.tif with codes 11, 22, 24, 31, 41, 81, 82 and 95. The
raster runs beyond the District to the edge of the image. Table 1 counts only cells whose center is inside the
boundary.
```

## MSDD\_boundary.geojson

[Open the file](inputs/MSDD_boundary.geojson) · map data, 2 KB

```
{
 "type": "FeatureCollection",
 "name": "msdd_boundary",
 "features": [
  {
   "type": "Feature",
   "properties": {
    "NAME": "Mustang Slough Drainage District No. 3",
    "SOURCE": "Order of 1987-03-09 as amended 2014-10-20",
    "GIS_AC": 12634.6
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -95.7187998,
       29.4701609
      ],
      [
       -95.7130574,
       29.4729505
      ],
      [
       -95.7071216,
       29.4748958
      ],
      [
       -95.6992059,
       29.4739776
      ],
      [
       -95.6906761,
       29.4731744
      ],
      [
       -95.682246,
       29.4756075
      ],
      [
       -95.6741366,
       29.4764648
      ],
      [
       -95.6670604,
       29.4751087
      ],
      [
       -95.6595036,
       29.4754102
      ],
      [
       -95.6521269,
       29.473385
      ],
      [
       -95.6471169,
       29.4707931
      ],
      [
       -95.6441902,
       29.4658462
      ],
      [
       -95.642252,
       29.4602649
      ],
      [
       -95.6430313,
       29.4531939
      ],
      [
       -95.6434579,
       29.4466188
      ],
      [
       -95.6416042,
       29.4410492
      ],
      [
       -95.6403262,
       29.4350382
      ],
      [
       -95.6437635,
       29.4295399
      ],
      [
       -95.6465253,
       29.4231011
      ],
      [
       -95.6443141,
       29.4137564
      ],
      [
       -95.6496245,
       29.4108354
      ],
      [
       -95.6559282,
       29.4092584
      ],
      [
       -95.6630639,
       29.4104462
      ],
      [
       -95.6710059,
       29.4109401
      ],
      [
       -95.6794827,
       29.4094347
      ],
      [
       -95.6867771,
       29.4091509
      ],
      [
       -95.6938501,
       29.4106931
      ],
      [
       -95.7012768,
       29.4119862
      ],
      [
       -95.7073321,
       29.4110301
      ],
      [
       -95.713385,
       29.4101341
      ],
      [
       -95.7169658,
       29.4164605
      ],
      [
       -95.7186249,
       29.4226026
      ],
      [
       -95.7181655,
       29.4310619
      ],
      [
       -95.7164103,
       29.4388048
      ],
      [
       -95.719139,
       29.4471955
      ],
      [
       -95.7203138,
       29.4544096
      ],
      [
       -95.7191142,
       29.4626677
      ],
      [
       -95.7187998,
       29.4701609
      ]
     ]
    ]
   }
  }
 ]
}
```

## MSDD\_landcover\_2021.tif

[Open the file](inputs/MSDD_landcover_2021.tif) · picture, 15 KB

Picture, 400 x 400 pixels (15 KB).

## Memo\_reference\_sample\_2026-07-01.docx

[Open the file](inputs/Memo_reference_sample_2026-07-01.docx) · Word document, 37 KB

**MEMORANDUM**

To: David Hussain, P.E., District Engineer  
From: Danielle Moore, GIS Coordinator  
Date: 1 July 2026  
Re: Reference sample for the 2026 land cover map

The reference sample is complete and is in reference_sample_2026.csv (570 points). It is for testing the finished 2026 map. This note records how it was made.

#### Selection

Hector Ford drew the points in March. Each point is the center of one 20 m map cell. Points were drawn at random, without replacement, from the cells of each class of the 2021 map inside the District boundary. The District holds 127,829 cells in all.

| **2021 code** | **2021 class**            | **Points drawn** |
|---------------|---------------------------|------------------|
| 11            | Open Water                | 45               |
| 24            | Developed, High Intensity | 50               |
| 22            | Developed, Low Intensity  | 75               |
| 31            | Barren / Transitional     | 35               |
| 82            | Cultivated Crops          | 105              |
| 81            | Pasture / Grassland       | 165              |
| 41            | Woody Vegetation          | 55               |
| 95            | Emergent Wetland          | 40               |
|               | Total                     | 570              |

#### Photo labels

Hector and I labeled each point from the District’s 6-inch color aerial photography, flown 11 and 12 February 2026, using the Exhibit B legend. The label is the class covering most of the 20 m cell. PHOTO_CLASS is our agreed call. Where we could not settle on one class with confidence we marked the point L and put the runner-up in ALT_CLASS. M means the cell straddles two kinds of cover. Six points could not be called and are blank.

#### Field visits

Larry Hunt and Tyler Clark visited 66 of the points between 22 and 26 June. They recorded what was on the ground that day in FIELD_CLASS. Points were chosen for road access. Gates were locked at several others.

#### Coordinates

X_FTUS and Y_FTUS are Texas State Plane, South Central zone, NAD 83, US survey feet (EPSG:2278).

#### Training sites

The crew’s training sites (training_sites_2025-2026.geojson) are separate. They were collected from November 2025 to May 2026 for other District work, and the CLASS field is what the observer entered at the gate. CLASS uses the Exhibit B codes.

## S2A\_MSIL2A\_20260628\_T15RTN\_20m\_MSDD.tif

[Open the file](inputs/S2A_MSIL2A_20260628_T15RTN_20m_MSDD.tif) · picture, 1.3 MB

This file could not be turned into text (1,362 KB).

## S2C\_MSIL2A\_20260114\_T15RTN\_20m\_MSDD.tif

[Open the file](inputs/S2C_MSIL2A_20260114_T15RTN_20m_MSDD.tif) · picture, 1.3 MB

This file could not be turned into text (1,350 KB).

## S2C\_MSIL2A\_20260504\_T15RTN\_20m\_MSDD.tif

[Open the file](inputs/S2C_MSIL2A_20260504_T15RTN_20m_MSDD.tif) · picture, 1.3 MB

This file could not be turned into text (1,351 KB).

## SCL\_3dates\_T15RTN\_20m\_MSDD.tif

[Open the file](inputs/SCL_3dates_T15RTN_20m_MSDD.tif) · picture, 55 KB

This file could not be turned into text (55 KB).

## reference\_sample\_2026.csv

[Open the file](inputs/reference_sample_2026.csv) · CSV table, 24 KB

| PT\_ID | X\_FTUS | Y\_FTUS | PHOTO\_CLASS | ALT\_CLASS | CONF | INTERP | FIELD\_CLASS | FIELD\_DATE | NOTE |
|---|---|---|---|---|---|---|---|---|---|
| R0001 | 3030170.89 | 13713081.10 | 4 |   | H | DM |   |   |   |
| R0002 | 3024652.22 | 13727178.18 | 5 |   | H | HF |   |   |   |
| R0003 | 3012936.31 | 13723883.20 | 5 |   | H | HF |   |   |   |
| R0004 | 3015187.75 | 13715856.59 | 7 |   | H | DM |   |   |   |
| R0005 | 3029550.30 | 13730253.84 | 2 |   | M | HF |   |   |   |
| R0006 | 3017137.46 | 13726463.25 | 6 |   | H | HF |   |   |   |
| R0007 | 3028666.65 | 13732112.71 | 7 |   | H | HF |   |   |   |
| R0008 | 3022331.55 | 13726336.47 | 6 |   | H | HF |   |   |   |
| R0009 | 3027480.09 | 13716882.72 | 8 |   | H | DM | 8 | 2026-06-24 |   |
| R0010 | 3033542.16 | 13719033.13 | 2 |   | H | HF |   |   |   |
| R0011 | 3033428.02 | 13718698.93 | 2 |   | H | DM |   |   |   |
| R0012 | 3025063.07 | 13730679.63 | 8 |   | M | HF |   |   |   |
| R0013 | 3019198.03 | 13725978.27 | 6 | 5 | L | DM |   |   |   |
| R0014 | 3030521.54 | 13726692.13 | 6 |   | H | DM |   |   |   |
| R0015 | 3034378.08 | 13732143.91 | 3 |   | H | DM |   |   |   |
| R0016 | 3025884.15 | 13731312.87 | 6 |   | H | DM |   |   |   |
| R0017 | 3024066.58 | 13713029.89 | 6 |   | H | DM |   |   |   |
| R0018 | 3032641.30 | 13712288.78 | 3 |   | H | DM |   |   |   |
| R0019 | 3027688.17 | 13717944.08 | 6 |   | H | DM |   |   |   |
| R0020 | 3012916.27 | 13733206.54 | 5 |   | H | HF |   |   |   |
| R0021 | 3027526.87 | 13718526.78 | 5 |   | H | HF |   |   |   |
| R0022 | 3025861.41 | 13726649.39 | 7 |   | H | HF |   |   |   |
| R0023 | 3019455.94 | 13719687.67 | 5 |   | H | DM | 5 | 2026-06-24 |   |
| R0024 | 3016081.99 | 13731662.15 | 5 |   | H | DM |   |   |   |
| R0025 | 3025117.82 | 13724509.83 | 6 |   | H | HF |   |   |   |
| R0026 | 3019316.73 | 13718564.20 | 5 |   | H | HF | 5 | 2026-06-26 |   |
| R0027 | 3031262.56 | 13712283.56 | 8 |   | H | HF |   |   |   |
| R0028 | 3031259.87 | 13730210.46 | 2 |   | H | HF |   |   |   |
| R0029 | 3032576.05 | 13732707.86 | 1 |   | H | HF |   |   |   |
| R0030 | 3027370.27 | 13731783.33 | 6 |   | H | DM |   |   |   |
| R0031 | 3026978.16 | 13726641.18 | 7 |   | H | DM |   |   |   |
| R0032 | 3020294.96 | 13712310.64 | 6 |   | H | HF |   |   |   |
| R0033 | 3030166.69 | 13729760.22 | 5 |   | H | HF |   |   |   |
| R0034 | 3012552.19 | 13731349.19 | 5 |   | H | HF | 5 | 2026-06-25 |   |
| R0035 | 3020334.98 | 13725577.10 | 6 |   | H | DM |   |   |   |
| R0036 | 3030513.72 | 13723014.39 | 3 |   | H | HF | 3 | 2026-06-26 |   |
| R0037 | 3017889.75 | 13715667.21 | 5 |   | H | HF |   |   |   |
| R0038 | 3012463.11 | 13731804.26 | 5 |   | H | DM |   |   |   |
| R0039 | 3013941.17 | 13719666.69 | 6 |   | H | DM |   |   |   |
| R0040 | 3024395.19 | 13716855.41 | 6 |   | H | HF |   |   |   |
| R0041 | 3023417.11 | 13732039.59 | 5 |   | M | HF |   |   |   |
| R0042 | 3023928.50 | 13715715.09 | 6 |   | H | DM | 6 | 2026-06-25 |   |
| R0043 | 3016701.74 | 13731103.06 | 6 |   | H | DM |   |   |   |
| R0044 | 3024703.15 | 13712143.30 | 3 |   | H | HF |   |   |   |
| R0045 | 3026854.97 | 13730312.16 | 6 |   | H | DM | 6 | 2026-06-25 |   |
| R0046 | 3034601.67 | 13720138.30 | 3 |   | H | DM |   |   |   |
| R0047 | 3036288.37 | 13726923.13 | 3 |   | H | HF |   |   |   |
| R0048 | 3035073.97 | 13717338.90 | 6 |   | H | DM | 4 | 2026-06-22 | stripped and graded, equipment on site |
| R0049 | 3015117.32 | 13726162.33 | 1 |   | H | HF |   |   |   |
| R0050 | 3017942.50 | 13722302.10 | 5 |   | H | HF |   |   |   |
| R0051 | 3030039.08 | 13729687.98 | 5 |   | H | DM |   |   |   |
| R0052 | 3023824.81 | 13724114.98 | 7 |   | H | HF |   |   |   |
| R0053 | 3021920.27 | 13725395.99 | 6 |   | H | HF |   |   |   |
| R0054 | 3034231.71 | 13733712.40 | 3 |   | H | DM |   |   |   |
| R0055 | 3012734.57 | 13725251.77 | 5 |   | H | DM |   |   |   |
| R0056 | 3026569.55 | 13719265.54 | 5 |   | H | DM |   |   |   |
| R0057 | 3029952.70 | 13712216.21 | 3 |   | H | HF |   |   |   |
| R0058 | 3016976.59 | 13712993.66 | 5 |   | H | HF |   |   |   |
| R0059 | 3028333.36 | 13715613.27 | 8 |   | H | HF | 8 | 2026-06-25 |   |

… (511 more rows in the original file)

## scene\_information.txt

[Open the file](inputs/scene_information.txt) · text, 2 KB

```
SCENE INFORMATION - MSDD 2026 LAND COVER
Subsets cut from Sentinel-2 Level-2A tile T15RTN. Prepared by D. Moore, 2 July 2026.

File:                 S2C_MSIL2A_20260114_T15RTN_20m_MSDD.tif
  Acquired:           2026-01-14 17:06 UTC
  Platform:           Sentinel-2C MSI, processing baseline 05.12
  Sun elevation:      35.1 deg
  Sun azimuth:        155.5 deg
  Cloudy pixels:      0.4 % (whole tile, from product metadata)

File:                 S2C_MSIL2A_20260504_T15RTN_20m_MSDD.tif
  Acquired:           2026-05-04 17:03 UTC
  Platform:           Sentinel-2C MSI, processing baseline 05.12
  Sun elevation:      67.8 deg
  Sun azimuth:        123.7 deg
  Cloudy pixels:      3.1 % (whole tile, from product metadata)

File:                 S2A_MSIL2A_20260628_T15RTN_20m_MSDD.tif
  Acquired:           2026-06-28 17:03 UTC
  Platform:           Sentinel-2A MSI, processing baseline 05.12
  Sun elevation:      70.5 deg
  Sun azimuth:        103.6 deg
  Cloudy pixels:      8.7 % (whole tile, from product metadata)

Common to the three image files
  Size:               400 columns x 400 rows x 6 bands, unsigned 16-bit
  Grid:               EPSG:32615, 20 m cells, upper left corner (236000, 3264000)
  Layout:             GeoTIFF, pixel interleaved, 20-row strips, deflate (Adobe), horizontal predictor (2)
  Band 1:             B02 blue, 492 nm (10 m band averaged to 20 m)
  Band 2:             B03 green, 560 nm (10 m band averaged to 20 m)
  Band 3:             B04 red, 665 nm (10 m band averaged to 20 m)
  Band 4:             B8A narrow near infrared, 865 nm
  Band 5:             B11 shortwave infrared, 1610 nm
  Band 6:             B12 shortwave infrared, 2190 nm
  No data:            0
  BOA_ADD_OFFSET:     -1000 (all bands)
  BOA_QUANTIFICATION: 10000
  Surface reflectance = (DN - 1000) / 10000

File:                 SCL_3dates_T15RTN_20m_MSDD.tif
  Scene classification layer issued with each Level-2A product, 8-bit, same grid and layout.
  Band 1 = 14 January, band 2 = 4 May, band 3 = 28 June
  Codes: 0 no data; 1 saturated or defective; 2 dark area; 3 cloud shadow; 4 vegetation; 5 not vegetated;
         6 water; 7 unclassified; 8 cloud, medium probability; 9 cloud, high probability; 10 thin cirrus; 11 snow or ice

File:                 MSDD_landcover_2021.tif
  2021 map, 8-bit, same grid, 2021 codes (see Exhibit B, Section 4). Covers the full image extent, including land outside the District.
```

## training\_sites\_2025-2026.geojson

[Open the file](inputs/training_sites_2025-2026.geojson) · map data, 38 KB

```
{
"type": "FeatureCollection",
"name": "training_sites_2025_2026",
"features": [
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-001",
"CLASS": 1,
"CLASS_NAME": "Open Water",
"OBS_DATE": "2025-11-18",
"OBSERVER": "T. Clark",
"REMARKS": "pond"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6651523,
29.4589794
],
[
-95.6652861,
29.4593206
],
[
-95.6657539,
29.4591801
],
[
-95.6656201,
29.4588389
],
[
-95.6651523,
29.4589794
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-002",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2025-12-10",
"OBSERVER": "L. Hunt",
"REMARKS": "large lots"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6975135,
29.4440925
],
[
-95.6978029,
29.4449733
],
[
-95.6993487,
29.4445842
],
[
-95.6990593,
29.4437034
],
[
-95.6975135,
29.4440925
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-003",
"CLASS": 5,
"CLASS_NAME": "Cultivated Crops",
"OBS_DATE": "2026-05-04",
"OBSERVER": "L. Hunt",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6810137,
29.4737254
],
[
-95.681312,
29.4745026
],
[
-95.682599,
29.4741244
],
[
-95.6823006,
29.4733472
],
[
-95.6810137,
29.4737254
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-004",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2026-01-19",
"OBSERVER": "T. Clark",
"REMARKS": "houses on acreage"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6799683,
29.4504415
],
[
-95.6803148,
29.451368
],
[
-95.681825,
29.4509352
],
[
-95.6814784,
29.4500088
],
[
-95.6799683,
29.4504415
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-005",
"CLASS": 1,
"CLASS_NAME": "Open Water",
"OBS_DATE": "2026-01-19",
"OBSERVER": "L. Hunt",
"REMARKS": "pond"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6438365,
29.4389972
],
[
-95.643948,
29.4393445
],
[
-95.6444241,
29.4392274
],
[
-95.6443126,
29.4388801
],
[
-95.6438365,
29.4389972
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-006",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2026-05-07",
"OBSERVER": "T. Clark",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6463362,
29.4694009
],
[
-95.6466792,
29.4703871
],
[
-95.6481073,
29.4700067
],
[
-95.6477643,
29.4690205
],
[
-95.6463362,
29.4694009
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-007",
"CLASS": 5,
"CLASS_NAME": "Cultivated Crops",
"OBS_DATE": "2025-12-06",
"OBSERVER": "L. Hunt",
"REMARKS": "row crop"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6835367,
29.4608839
],
[
-95.6838601,
29.4618674
],
[
-95.6847535,
29.4616424
],
[
-95.6844301,
29.4606589
],
[
-95.6835367,
29.4608839
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-008",
"CLASS": 1,
"CLASS_NAME": "Open Water",
"OBS_DATE": "2025-12-09",
"OBSERVER": "L. Hunt",
"REMARKS": "irrigation reservoir"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6955926,
29.4405531
],
[
-95.6960178,
29.4414726
],
[
-95.6973547,
29.4409989
],
[
-95.6969295,
29.4400794
],
[
-95.6955926,
29.4405531
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-009",
"CLASS": 1,
"CLASS_NAME": "Open Water",
"OBS_DATE": "2025-11-05",
"OBSERVER": "L. Hunt",
"REMARKS": "pond"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6449504,
29.4581528
],
[
-95.6450894,
29.4584924
],
[
-95.645555,
29.4583464
],
[
-95.645416,
29.4580068
],
[
-95.6449504,
29.4581528
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-010",
"CLASS": 1,
"CLASS_NAME": "Open Water",
"OBS_DATE": "2026-05-06",
"OBSERVER": "T. Clark",
"REMARKS": "reservoir"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6932479,
29.441696
],
[
-95.6935191,
29.4424721
],
[
-95.6945043,
29.4422083
],
[
-95.6942331,
29.4414322
],
[
-95.6932479,
29.441696
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-011",
"CLASS": 6,
"CLASS_NAME": "Pasture / Grassland",
"OBS_DATE": "2025-11-19",
"OBSERVER": "L. Hunt",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6833969,
29.4217694
],
[
-95.6837719,
29.422773
],
[
-95.6851852,
29.4223683
],
[
-95.6848102,
29.4213647
],
[
-95.6833969,
29.4217694
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-012",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2026-01-22",
"OBSERVER": "T. Clark",
"REMARKS": "subdivision"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6686188,
29.4568634
],
[
-95.6689833,
29.4579588
],
[
-95.6706128,
29.4575435
],
[
-95.6702484,
29.4564481
],
[
-95.6686188,
29.4568634
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-013",
"CLASS": 6,
"CLASS_NAME": "Pasture / Grassland",
"OBS_DATE": "2026-01-18",
"OBSERVER": "T. Clark",
"REMARKS": "rough pasture, scattered brush"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6512192,
29.4586134
],
[
-95.6515486,
29.4594827
],
[
-95.6529966,
29.4590623
],
[
-95.6526672,
29.4581931
],
[
-95.6512192,
29.4586134
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-014",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2025-11-07",
"OBSERVER": "T. Clark",
"REMARKS": "houses on acreage"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.7101758,
29.4292502
],
[
-95.7106396,
29.430446
],
[
-95.7119577,
29.4300542
],
[
-95.711494,
29.4288584
],
[
-95.7101758,
29.4292502
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-015",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2026-01-19",
"OBSERVER": "L. Hunt",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6408356,
29.4396199
],
[
-95.641325,
29.4407593
],
[
-95.6428257,
29.4402654
],
[
-95.6423362,
29.439126
],
[
-95.6408356,
29.4396199
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-016",
"CLASS": 6,
"CLASS_NAME": "Pasture / Grassland",
"OBS_DATE": "2026-05-07",
"OBSERVER": "L. Hunt",
"REMARKS": "cattle"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6768937,
29.4209089
],
[
-95.6772529,
29.4219705
],
[
-95.6785158,
29.421643
],
[
-95.6781567,
29.4205814
],
[
-95.6768937,
29.4209089
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-017",
"CLASS": 2,
"CLASS_NAME": "Developed, High Intensity",
"OBS_DATE": "2026-01-19",
"OBSERVER": "L. Hunt",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6545097,
29.434635
],
[
-95.6547181,
29.4351444
],
[
-95.655397,
29.4349316
],
[
-95.6551886,
29.4344222
],
[
-95.6545097,
29.434635
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-018",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2026-01-19",
"OBSERVER": "T. Clark",
"REMARKS": "large lots"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6654057,
29.4461413
],
[
-95.6658302,
29.4472556
],
[
-95.6673653,
29.4468076
],
[
-95.6669408,
29.4456933
],
[
-95.6654057,
29.4461413
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-019",
"CLASS": 6,
"CLASS_NAME": "Pasture / Grassland",
"OBS_DATE": "2025-11-05",
"OBSERVER": "L. Hunt",
"REMARKS": "cattle"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6709064,
29.4692441
],
[
-95.6712157,
29.4699866
],
[
-95.6721745,
29.4696807
],
[
-95.6718652,
29.4689383
],
[
-95.6709064,
29.4692441
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-020",
"CLASS": 6,
"CLASS_NAME": "Pasture / Grassland",
"OBS_DATE": "2025-11-12",
"OBSERVER": "T. Clark",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.7109068,
29.4323213
],
[
-95.7112672,
29.433329
],
[
-95.7121853,
29.4330773
],
[
-95.7118249,
29.4320696
],
[
-95.7109068,
29.4323213
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-021",
"CLASS": 2,
"CLASS_NAME": "Developed, High Intensity",
"OBS_DATE": "2025-12-15",
"OBSERVER": "T. Clark",
"REMARKS": "warehouse roof"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6518424,
29.4436603
],
[
-95.6520112,
29.4441808
],
[
-95.652705,
29.4440084
],
[
-95.6525362,
29.4434879
],
[
-95.6518424,
29.4436603
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-022",
"CLASS": 3,
"CLASS_NAME": "Developed, Low Intensity",
"OBS_DATE": "2025-11-17",
"OBSERVER": "L. Hunt",
"REMARKS": "subdivision"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6480706,
29.4653933
],
[
-95.6484402,
29.4662618
],
[
-95.6497195,
29.465845
],
[
-95.64935,
29.4649764
],
[
-95.6480706,
29.4653933
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-023",
"CLASS": 1,
"CLASS_NAME": "Open Water",
"OBS_DATE": "2026-01-15",
"OBSERVER": "L. Hunt",
"REMARKS": "shallow water, levees, pump running"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.7042734,
29.4427174
],
[
-95.7045406,
29.4434945
],
[
-95.7058231,
29.4431568
],
[
-95.705556,
29.4423796
],
[
-95.7042734,
29.4427174
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-024",
"CLASS": 2,
"CLASS_NAME": "Developed, High Intensity",
"OBS_DATE": "2025-11-20",
"OBSERVER": "L. Hunt",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6486582,
29.417384
],
[
-95.6488482,
29.4178989
],
[
-95.6495343,
29.4177049
],
[
-95.6493443,
29.41719
],
[
-95.6486582,
29.417384
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-025",
"CLASS": 6,
"CLASS_NAME": "Pasture / Grassland",
"OBS_DATE": "2026-05-07",
"OBSERVER": "T. Clark",
"REMARKS": "bluestem, some baccharis"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6645097,
29.4299267
],
[
-95.6648772,
29.4309242
],
[
-95.666123,
29.4305725
],
[
-95.6657556,
29.429575
],
[
-95.6645097,
29.4299267
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-026",
"CLASS": 5,
"CLASS_NAME": "Cultivated Crops",
"OBS_DATE": "2026-05-07",
"OBSERVER": "T. Clark",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.7141495,
29.4444755
],
[
-95.7144564,
29.4452491
],
[
-95.7153816,
29.4449679
],
[
-95.7150747,
29.4441942
],
[
-95.7141495,
29.4444755
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-027",
"CLASS": 5,
"CLASS_NAME": "Cultivated Crops",
"OBS_DATE": "2026-05-04",
"OBSERVER": "L. Hunt",
"REMARKS": "cotton"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.7069641,
29.4632407
],
[
-95.7073888,
29.4641524
],
[
-95.7087508,
29.4636665
],
[
-95.7083261,
29.4627548
],
[
-95.7069641,
29.4632407
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-028",
"CLASS": 8,
"CLASS_NAME": "Emergent Wetland",
"OBS_DATE": "2025-11-18",
"OBSERVER": "L. Hunt",
"REMARKS": "wet swale"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6449351,
29.4179638
],
[
-95.6451786,
29.4185677
],
[
-95.6458074,
29.4183734
],
[
-95.6455638,
29.4177695
],
[
-95.6449351,
29.4179638
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-029",
"CLASS": 5,
"CLASS_NAME": "Cultivated Crops",
"OBS_DATE": "2026-05-07",
"OBSERVER": "T. Clark",
"REMARKS": "idle ground in rotation"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6730649,
29.4298051
],
[
-95.673313,
29.4305204
],
[
-95.674396,
29.4302325
],
[
-95.6741479,
29.4295172
],
[
-95.6730649,
29.4298051
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-030",
"CLASS": 5,
"CLASS_NAME": "Cultivated Crops",
"OBS_DATE": "2026-05-05",
"OBSERVER": "T. Clark",
"REMARKS": "row crop"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6886536,
29.4595064
],
[
-95.6889737,
29.4603077
],
[
-95.6901396,
29.459951
],
[
-95.6898194,
29.4591496
],
[
-95.6886536,
29.4595064
]
]
]
}
},
{
"type": "Feature",
"properties": {
"SITE_ID": "TS-031",
"CLASS": 6,
"CLASS_NAME": "Pasture / Grassland",
"OBS_DATE": "2025-11-11",
"OBSERVER": "L. Hunt",
"REMARKS": ""
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
-95.6834121,
29.4522639
],
[
-95.6836924,
29.4530059
],
[
-95.6851126,
29.4525949
],
[
-95.6848322,

… (the rest is in the original file)
```
