# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Joint\_Imagery\_Protocol\_GDR-2026-0417.docx

[Open the file](inputs/Joint_Imagery_Protocol_GDR-2026-0417.docx) · Word document, 41 KB

**GOLDBERG DISPUTE RESOLUTION, P.A.**

Greenville, South Carolina

**JOINT IMAGERY PROTOCOL**

As agreed 4 September 2026 and amended 18 September 2026

Fallow Branch Farm, LLC (“Claimant”) and Reedy Crossing Logistics Partners, LLC (“Respondent”) have agreed that one neutral set of satellite imagery will be used in this mediation. The set will be prepared by Blue Wall Forensic Group, LLC (“the Preparer”), retained jointly, on the terms below.

**1. Purpose**

1.1 The parties dispute when, and how far, ground was disturbed at and around the Reedy Crossing Logistics Park, Fork Shoals Road, Greenville County (“the Site”). The imagery set is common ground on which each side will build its own case.

1.2 The compiled files (Part 3) go to both parties’ experts. They will open them in different software and take measurements from them, one date against another, with no further correction.

1.3 The plates (Part 4) go to the mediator and the parties’ principals, none of whom works with imagery. They will be laid side by side on a table and compared by eye.

**2. Source acquisitions**

2.1 The ten acquisitions in Schedule A are the whole of the source material. Each is a surface-reflectance product already clipped to the area. All ten are to be compiled, whether or not a plate is made from them.

2.2 Source files are to be kept exactly as received.

**3. Compiled files**

3.1 One GeoTIFF for each acquisition, named GDR0417\_\[Source No.\]\_\[YYYYMMDD\]\_\[satellite\].tif, for example GDR0417_S-02_20220918_L9.tif. Satellites are abbreviated L8, L9, S2A, S2B, S2C.

3.2 Every file is on one grid: WGS 84 / UTM zone 17N, 30-meter cells, 160 columns by 160 rows. The outer edges of the grid are West 383,985 m, East 388,785 m, North 3,831,015 m and South 3,826,215 m.

3.3 Seven bands in this order: (1) blue, (2) green, (3) red, (4) near infrared, (5) shortwave infrared near 1.6 µm, (6) shortwave infrared near 2.2 µm, (7) usability code.

3.4 Bands 1 to 6 hold surface reflectance multiplied by 10,000, stored as signed 16-bit integers. Cells without data hold −9999 in all seven bands.

3.5 A given row and column denotes the same ground in all ten files, to within half a cell.

3.6 Band 7 is the Preparer’s own finding for each cell: 0 = usable, 1 = cloud or haze, 2 = cloud shadow. The experts will leave out every cell coded 1 or 2 and will rely on every cell coded 0.

3.7 No cell may be filled or replaced from another acquisition, and no acquisition may be sharpened or color-balanced to resemble another. The Preparer chooses the resampling methods and states them.

**4. Plates**

4.1 One plate for each calendar year from 2021 to 2026, numbered by year. Each plate is made from one compiled file.

4.2 The acquisition for each plate is to fall between 15 August and 15 October and is to be free of cloud, haze and cloud shadow over the Site. Where more than one qualifies, the one nearest to 10 September is used.

4.3 Sheet size is 11 × 17 inches, landscape. Each plate has two panels side by side, natural color on the left and color infrared on the right. Each panel covers the whole grid at a true scale of 1:24,000 when printed at full size.

4.4 Each plate shows the Site boundary (Schedule B), a scale bar, a north arrow, the satellite, the Source No., and the date and local time of acquisition.

4.5 A comparison sheet follows the plates, also 11 × 17 landscape, with the six natural-color views together at 1:48,000.

4.6 No plate or sheet may carry words or marks stating what has changed, or who caused it.

**5. Statement of preparation**

5.1 A statement of no more than three pages, written so that the mediator and counsel can follow it, recording what was done to each acquisition, which acquisitions were used for the plates and why, and the limits on what the set can be relied on to show.

**6. Delivery**

6.1 Delivery is to the case manager, who will release the set to both sides at the same time. The Preparer will not discuss the set with either party alone.

Agreed for the parties

[TABLE]

**Schedule A. Source acquisitions**

| **No.** | **Date**    | **Satellite** | **File as received**                                                  | **Obtained from** | **Offered by** |
|---------|-------------|---------------|-----------------------------------------------------------------------|-------------------|----------------|
| S-01    | 8 Sep 2021  | Sentinel-2A   | S2A_MSIL2A_20210908T160901_N0500_R140_T17SLU_20230118T214507_clip.tif | Copernicus        | Joint          |
| S-02    | 18 Sep 2022 | Landsat 9     | LC09_L2SP_018036_20220918_20230327_02_T1_clip.tif                     | USGS              | Joint          |
| S-03    | 8 Oct 2022  | Sentinel-2B   | S2B_MSIL2A_20221008T160859_N0400_R140_T17SLU_20221008T203322_clip.tif | Copernicus        | Claimant       |
| S-04    | 13 Sep 2023 | Landsat 8     | LC08_L2SP_018036_20230913_20230919_02_T1_clip.tif                     | USGS              | Joint          |
| S-05    | 23 Sep 2023 | Sentinel-2B   | S2B_MSIL2A_20230923T160859_N0509_R140_T17SLU_20230923T204418_clip.tif | Copernicus        | Claimant       |
| S-06    | 12 Sep 2024 | Sentinel-2A   | S2_SR_20240912_FallowBranch_export.tif                                | Earth Engine      | Respondent     |
| S-07    | 7 Sep 2025  | Sentinel-2C   | S2C_MSIL2A_20250907T160911_N0511_R140_T17SLU_20250907T211518_clip.tif | Copernicus        | Claimant       |
| S-08    | 18 Sep 2025 | Landsat 8     | LC08_L2SP_018036_20250918_20250926_02_T2_clip.tif                     | USGS              | Respondent     |
| S-09    | 4 Aug 2026  | Landsat 8     | LC08_L2SP_018036_20260804_20260812_02_T1_clip.tif                     | USGS              | Respondent     |
| S-10    | 13 Sep 2026 | Landsat 9     | LC09_L2SP_018036_20260913_20260915_02_T1_clip.tif                     | USGS              | Claimant       |

S-09 and S-10 were added by the amendment of 18 September 2026 and their files were received on 21 September. Metadata for all ten is in Source_Metadata_S01-S10.txt.

**Schedule B. Site boundary**

Taken from the boundary survey by Saluda Ridge Land Surveying, plat dated 9 March 2021. South Carolina State Plane coordinates, NAD 83, in feet. Corners run clockwise from the northwest corner and the line closes on Corner 1.

| **Corner** | **Easting (ft)** | **Northing (ft)** |
|------------|------------------|-------------------|
| 1          | 1,625,127.43     | 1,008,463.49      |
| 2          | 1,628,802.53     | 1,008,645.04      |
| 3          | 1,629,311.42     | 1,007,709.99      |
| 4          | 1,630,246.67     | 1,007,513.38      |
| 5          | 1,630,099.87     | 1,004,494.46      |
| 6          | 1,628,147.54     | 1,004,198.57      |
| 7          | 1,627,934.51     | 1,003,279.73      |
| 8          | 1,625,522.67     | 1,003,393.88      |
| 9          | 1,624,832.83     | 1,006,002.37      |

Area by the plat: 537.1 acres, more or less.

## LC08\_L2SP\_018036\_20230913\_20230919\_02\_T1\_clip.tif

[Open the file](inputs/LC08_L2SP_018036_20230913_20230919_02_T1_clip.tif) · picture, 277 KB

Picture, 170 x 170 pixels (277 KB).

## LC08\_L2SP\_018036\_20250918\_20250926\_02\_T2\_clip.tif

[Open the file](inputs/LC08_L2SP_018036_20250918_20250926_02_T2_clip.tif) · picture, 269 KB

Picture, 170 x 170 pixels (269 KB).

## LC08\_L2SP\_018036\_20260804\_20260812\_02\_T1\_clip.tif

[Open the file](inputs/LC08_L2SP_018036_20260804_20260812_02_T1_clip.tif) · picture, 270 KB

Picture, 170 x 170 pixels (270 KB).

## LC09\_L2SP\_018036\_20220918\_20230327\_02\_T1\_clip.tif

[Open the file](inputs/LC09_L2SP_018036_20220918_20230327_02_T1_clip.tif) · picture, 269 KB

Picture, 170 x 170 pixels (269 KB).

## LC09\_L2SP\_018036\_20260913\_20260915\_02\_T1\_clip.tif

[Open the file](inputs/LC09_L2SP_018036_20260913_20260915_02_T1_clip.tif) · picture, 277 KB

Picture, 170 x 170 pixels (277 KB).

## S2A\_MSIL2A\_20210908T160901\_N0500\_R140\_T17SLU\_20230118T214507\_clip.tif

[Open the file](inputs/S2A_MSIL2A_20210908T160901_N0500_R140_T17SLU_20230118T214507_clip.tif) · picture, 528 KB

Picture, 255 x 255 pixels (528 KB).

## S2B\_MSIL2A\_20221008T160859\_N0400\_R140\_T17SLU\_20221008T203322\_clip.tif

[Open the file](inputs/S2B_MSIL2A_20221008T160859_N0400_R140_T17SLU_20221008T203322_clip.tif) · picture, 531 KB

Picture, 255 x 255 pixels (531 KB).

## S2B\_MSIL2A\_20230923T160859\_N0509\_R140\_T17SLU\_20230923T204418\_clip.tif

[Open the file](inputs/S2B_MSIL2A_20230923T160859_N0509_R140_T17SLU_20230923T204418_clip.tif) · picture, 525 KB

Picture, 255 x 255 pixels (525 KB).

## S2C\_MSIL2A\_20250907T160911\_N0511\_R140\_T17SLU\_20250907T211518\_clip.tif

[Open the file](inputs/S2C_MSIL2A_20250907T160911_N0511_R140_T17SLU_20250907T211518_clip.tif) · picture, 533 KB

Picture, 255 x 255 pixels (533 KB).

## S2\_SR\_20240912\_FallowBranch\_export.tif

[Open the file](inputs/S2_SR_20240912_FallowBranch_export.tif) · picture, 627 KB

Picture, 255 x 255 pixels (627 KB).

## Source\_Metadata\_S01-S10.txt

[Open the file](inputs/Source_Metadata_S01-S10.txt) · text, 22 KB

```
SOURCE METADATA EXTRACTS  -  Mediation No. GDR-2026-0417
Compiled by: D. Harvey, Goldberg Dispute Resolution      Date: 21 September 2026
Text copied from the metadata delivered with each acquisition. Groups not relating to the clipped bands have been left out.
Order follows Schedule A of the Joint Imagery Protocol.

========================================================================================
S-01    file: S2A_MSIL2A_20210908T160901_N0500_R140_T17SLU_20230118T214507_clip.tif
========================================================================================
MTD_MSIL2A.xml
  General_Info / Product_Info
    PRODUCT_START_TIME              2021-09-08T16:09:01.024Z
    PRODUCT_URI                     S2A_MSIL2A_20210908T160901_N0500_R140_T17SLU_20230118T214507.SAFE
    PROCESSING_LEVEL                Level-2A
    PROCESSING_BASELINE             05.00
    GENERATION_TIME                 2023-01-18T21:45:07.000000Z
    SPACECRAFT_NAME                 Sentinel-2A
    SENSING_ORBIT_NUMBER            140
    SENSING_ORBIT_DIRECTION         DESCENDING
  General_Info / Product_Image_Characteristics
    Special_Values                  NODATA = 0 ; SATURATED = 65535
    BOA_QUANTIFICATION_VALUE        10000   unit="none"
    AOT_QUANTIFICATION_VALUE        1000.0  unit="none"
    BOA_ADD_OFFSET_VALUES_LIST      band_id 0..12  each  -1000
  Quality_Indicators_Info
    Cloud_Coverage_Assessment       2.11
    SENSOR_QUALITY                  PASSED
    GEOMETRIC_QUALITY               PASSED
    GENERAL_QUALITY                 PASSED
    RADIOMETRIC_QUALITY             PASSED
    FORMAT_CORRECTNESS              PASSED
MTD_DS.xml / MTD_TL.xml
    Image_Refining flag             REFINED
    Mean_Sun_Angle  ZENITH_ANGLE    33.7260   AZIMUTH_ANGLE  143.3757
    HORIZONTAL_CS_CODE              EPSG:32617
    Geoposition resolution=20       ULX 300000   ULY 3900000   XDIM 20  YDIM -20
    Image_Content_QI                THIN_CIRRUS_PERCENTAGE 0.029   HIGH_PROBA_CLOUDS_PERCENTAGE 1.161

========================================================================================
S-02    file: LC09_L2SP_018036_20220918_20230327_02_T1_clip.tif
========================================================================================
GROUP = LANDSAT_METADATA_FILE
  GROUP = PRODUCT_CONTENTS
    LANDSAT_PRODUCT_ID = "LC09_L2SP_018036_20220918_20230327_02_T1"
    PROCESSING_LEVEL = "L2SP"
    COLLECTION_NUMBER = 02
    COLLECTION_CATEGORY = "T1"
    OUTPUT_FORMAT = "GEOTIFF"
  END_GROUP = PRODUCT_CONTENTS
  GROUP = IMAGE_ATTRIBUTES
    SPACECRAFT_ID = "LANDSAT_9"
    SENSOR_ID = "OLI_TIRS"
    WRS_TYPE = 2
    WRS_PATH = 18
    WRS_ROW = 36
    DATE_ACQUIRED = 2022-09-18
    SCENE_CENTER_TIME = "16:05:33.3188131Z"
    CLOUD_COVER = 1.84
    CLOUD_COVER_LAND = 1.91
    IMAGE_QUALITY_OLI = 9
    SUN_AZIMUTH = 146.65201524
    SUN_ELEVATION = 52.87553800
    EARTH_SUN_DISTANCE = 1.0047973
  END_GROUP = IMAGE_ATTRIBUTES
  GROUP = PROJECTION_ATTRIBUTES
    MAP_PROJECTION = "UTM"
    DATUM = "WGS84"
    ELLIPSOID = "WGS84"
    UTM_ZONE = 17
    GRID_CELL_SIZE_REFLECTIVE = 30.00
    ORIENTATION = "NORTH_UP"
    CORNER_UL_PROJECTION_X_PRODUCT = 285540.000
    CORNER_UL_PROJECTION_Y_PRODUCT = 3946500.000
  END_GROUP = PROJECTION_ATTRIBUTES
  GROUP = LEVEL2_PROCESSING_RECORD
    DATE_PRODUCT_GENERATED = 2023-03-27
    PROCESSING_SOFTWARE_VERSION = "LPGS_16.3.1"
    ALGORITHM_SOURCE_SURFACE_REFLECTANCE = "LaSRC_1.6.0"
    DATA_SOURCE_OZONE = "VIIRS"
  END_GROUP = LEVEL2_PROCESSING_RECORD
  GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
    REFLECTANCE_MULT_BAND_2 = 2.75e-05
    REFLECTANCE_MULT_BAND_3 = 2.75e-05
    REFLECTANCE_MULT_BAND_4 = 2.75e-05
    REFLECTANCE_MULT_BAND_5 = 2.75e-05
    REFLECTANCE_MULT_BAND_6 = 2.75e-05
    REFLECTANCE_MULT_BAND_7 = 2.75e-05
    REFLECTANCE_ADD_BAND_2 = -0.2
    REFLECTANCE_ADD_BAND_3 = -0.2
    REFLECTANCE_ADD_BAND_4 = -0.2
    REFLECTANCE_ADD_BAND_5 = -0.2
    REFLECTANCE_ADD_BAND_6 = -0.2
    REFLECTANCE_ADD_BAND_7 = -0.2
  END_GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
  GROUP = LEVEL1_PROCESSING_RECORD
    PROCESSING_LEVEL = "L1TP"
    GROUND_CONTROL_POINTS_VERSION = 5
    GROUND_CONTROL_POINTS_MODEL = 688
    GEOMETRIC_RMSE_MODEL = 6.318
    GEOMETRIC_RMSE_MODEL_Y = 4.170
    GEOMETRIC_RMSE_MODEL_X = 4.747
  END_GROUP = LEVEL1_PROCESSING_RECORD
  GROUP = LEVEL1_RADIOMETRIC_RESCALING
    REFLECTANCE_MULT_BAND_2 = 2.0000E-05
    REFLECTANCE_MULT_BAND_3 = 2.0000E-05
    REFLECTANCE_MULT_BAND_4 = 2.0000E-05
    REFLECTANCE_MULT_BAND_5 = 2.0000E-05
    REFLECTANCE_MULT_BAND_6 = 2.0000E-05
    REFLECTANCE_MULT_BAND_7 = 2.0000E-05
    REFLECTANCE_ADD_BAND_2 = -0.100000
    REFLECTANCE_ADD_BAND_3 = -0.100000
    REFLECTANCE_ADD_BAND_4 = -0.100000
    REFLECTANCE_ADD_BAND_5 = -0.100000
    REFLECTANCE_ADD_BAND_6 = -0.100000
    REFLECTANCE_ADD_BAND_7 = -0.100000
  END_GROUP = LEVEL1_RADIOMETRIC_RESCALING
END_GROUP = LANDSAT_METADATA_FILE
END

========================================================================================
S-03    file: S2B_MSIL2A_20221008T160859_N0400_R140_T17SLU_20221008T203322_clip.tif
========================================================================================
MTD_MSIL2A.xml
  General_Info / Product_Info
    PRODUCT_START_TIME              2022-10-08T16:08:59.024Z
    PRODUCT_URI                     S2B_MSIL2A_20221008T160859_N0400_R140_T17SLU_20221008T203322.SAFE
    PROCESSING_LEVEL                Level-2A
    PROCESSING_BASELINE             04.00
    GENERATION_TIME                 2022-10-08T20:33:22.000000Z
    SPACECRAFT_NAME                 Sentinel-2B
    SENSING_ORBIT_NUMBER            140
    SENSING_ORBIT_DIRECTION         DESCENDING
  General_Info / Product_Image_Characteristics
    Special_Values                  NODATA = 0 ; SATURATED = 65535
    BOA_QUANTIFICATION_VALUE        10000   unit="none"
    AOT_QUANTIFICATION_VALUE        1000.0  unit="none"
    BOA_ADD_OFFSET_VALUES_LIST      band_id 0..12  each  -1000
  Quality_Indicators_Info
    Cloud_Coverage_Assessment       0.62
    SENSOR_QUALITY                  PASSED
    GEOMETRIC_QUALITY               PASSED
    GENERAL_QUALITY                 PASSED
    RADIOMETRIC_QUALITY             PASSED
    FORMAT_CORRECTNESS              PASSED
MTD_DS.xml / MTD_TL.xml
    Image_Refining flag             NOT_REFINED
    Mean_Sun_Angle  ZENITH_ANGLE    43.3680   AZIMUTH_ANGLE  155.2116
    HORIZONTAL_CS_CODE              EPSG:32617
    Geoposition resolution=20       ULX 300000   ULY 3900000   XDIM 20  YDIM -20
    Image_Content_QI                THIN_CIRRUS_PERCENTAGE 0.040   HIGH_PROBA_CLOUDS_PERCENTAGE 0.341

========================================================================================
S-04    file: LC08_L2SP_018036_20230913_20230919_02_T1_clip.tif
========================================================================================
GROUP = LANDSAT_METADATA_FILE
  GROUP = PRODUCT_CONTENTS
    LANDSAT_PRODUCT_ID = "LC08_L2SP_018036_20230913_20230919_02_T1"
    PROCESSING_LEVEL = "L2SP"
    COLLECTION_NUMBER = 02
    COLLECTION_CATEGORY = "T1"
    OUTPUT_FORMAT = "GEOTIFF"
  END_GROUP = PRODUCT_CONTENTS
  GROUP = IMAGE_ATTRIBUTES
    SPACECRAFT_ID = "LANDSAT_8"
    SENSOR_ID = "OLI_TIRS"
    WRS_TYPE = 2
    WRS_PATH = 18
    WRS_ROW = 36
    DATE_ACQUIRED = 2023-09-13
    SCENE_CENTER_TIME = "16:05:12.8953298Z"
    CLOUD_COVER = 3.07
    CLOUD_COVER_LAND = 3.16
    IMAGE_QUALITY_OLI = 9
    SUN_AZIMUTH = 144.27482136
    SUN_ELEVATION = 54.35163940
    EARTH_SUN_DISTANCE = 1.0061537
  END_GROUP = IMAGE_ATTRIBUTES
  GROUP = PROJECTION_ATTRIBUTES
    MAP_PROJECTION = "UTM"
    DATUM = "WGS84"
    ELLIPSOID = "WGS84"
    UTM_ZONE = 17
    GRID_CELL_SIZE_REFLECTIVE = 30.00
    ORIENTATION = "NORTH_UP"
    CORNER_UL_PROJECTION_X_PRODUCT = 285570.000
    CORNER_UL_PROJECTION_Y_PRODUCT = 3946500.000
  END_GROUP = PROJECTION_ATTRIBUTES
  GROUP = LEVEL2_PROCESSING_RECORD
    DATE_PRODUCT_GENERATED = 2023-09-19
    PROCESSING_SOFTWARE_VERSION = "LPGS_16.4.0"
    ALGORITHM_SOURCE_SURFACE_REFLECTANCE = "LaSRC_1.6.0"
    DATA_SOURCE_OZONE = "VIIRS"
  END_GROUP = LEVEL2_PROCESSING_RECORD
  GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
    REFLECTANCE_MULT_BAND_2 = 2.75e-05
    REFLECTANCE_MULT_BAND_3 = 2.75e-05
    REFLECTANCE_MULT_BAND_4 = 2.75e-05
    REFLECTANCE_MULT_BAND_5 = 2.75e-05
    REFLECTANCE_MULT_BAND_6 = 2.75e-05
    REFLECTANCE_MULT_BAND_7 = 2.75e-05
    REFLECTANCE_ADD_BAND_2 = -0.2
    REFLECTANCE_ADD_BAND_3 = -0.2
    REFLECTANCE_ADD_BAND_4 = -0.2
    REFLECTANCE_ADD_BAND_5 = -0.2
    REFLECTANCE_ADD_BAND_6 = -0.2
    REFLECTANCE_ADD_BAND_7 = -0.2
  END_GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
  GROUP = LEVEL1_PROCESSING_RECORD
    PROCESSING_LEVEL = "L1TP"
    GROUND_CONTROL_POINTS_VERSION = 5
    GROUND_CONTROL_POINTS_MODEL = 641
    GEOMETRIC_RMSE_MODEL = 6.744
    GEOMETRIC_RMSE_MODEL_Y = 4.451
    GEOMETRIC_RMSE_MODEL_X = 5.067
  END_GROUP = LEVEL1_PROCESSING_RECORD
  GROUP = LEVEL1_RADIOMETRIC_RESCALING
    REFLECTANCE_MULT_BAND_2 = 2.0000E-05
    REFLECTANCE_MULT_BAND_3 = 2.0000E-05
    REFLECTANCE_MULT_BAND_4 = 2.0000E-05
    REFLECTANCE_MULT_BAND_5 = 2.0000E-05
    REFLECTANCE_MULT_BAND_6 = 2.0000E-05
    REFLECTANCE_MULT_BAND_7 = 2.0000E-05
    REFLECTANCE_ADD_BAND_2 = -0.100000
    REFLECTANCE_ADD_BAND_3 = -0.100000
    REFLECTANCE_ADD_BAND_4 = -0.100000
    REFLECTANCE_ADD_BAND_5 = -0.100000
    REFLECTANCE_ADD_BAND_6 = -0.100000
    REFLECTANCE_ADD_BAND_7 = -0.100000
  END_GROUP = LEVEL1_RADIOMETRIC_RESCALING
END_GROUP = LANDSAT_METADATA_FILE
END

========================================================================================
S-05    file: S2B_MSIL2A_20230923T160859_N0509_R140_T17SLU_20230923T204418_clip.tif
========================================================================================
MTD_MSIL2A.xml
  General_Info / Product_Info
    PRODUCT_START_TIME              2023-09-23T16:08:59.024Z
    PRODUCT_URI                     S2B_MSIL2A_20230923T160859_N0509_R140_T17SLU_20230923T204418.SAFE
    PROCESSING_LEVEL                Level-2A
    PROCESSING_BASELINE             05.09
    GENERATION_TIME                 2023-09-23T20:44:18.000000Z
    SPACECRAFT_NAME                 Sentinel-2B
    SENSING_ORBIT_NUMBER            140
    SENSING_ORBIT_DIRECTION         DESCENDING
  General_Info / Product_Image_Characteristics
    Special_Values                  NODATA = 0 ; SATURATED = 65535
    BOA_QUANTIFICATION_VALUE        10000   unit="none"
    AOT_QUANTIFICATION_VALUE        1000.0  unit="none"
    BOA_ADD_OFFSET_VALUES_LIST      band_id 0..12  each  -1000
  Quality_Indicators_Info
    Cloud_Coverage_Assessment       44.37
    SENSOR_QUALITY                  PASSED
    GEOMETRIC_QUALITY               PASSED
    GENERAL_QUALITY                 PASSED
    RADIOMETRIC_QUALITY             PASSED
    FORMAT_CORRECTNESS              PASSED
MTD_DS.xml / MTD_TL.xml
    Image_Refining flag             REFINED
    Mean_Sun_Angle  ZENITH_ANGLE    38.3431   AZIMUTH_ANGLE  150.0065
    HORIZONTAL_CS_CODE              EPSG:32617
    Geoposition resolution=20       ULX 300000   ULY 3900000   XDIM 20  YDIM -20
    Image_Content_QI                THIN_CIRRUS_PERCENTAGE 0.060   HIGH_PROBA_CLOUDS_PERCENTAGE 24.404

========================================================================================
S-06    file: S2_SR_20240912_FallowBranch_export.tif
========================================================================================
Supplied by Respondent's consultant as an Earth Engine export. Properties printed from the image:
  id: COPERNICUS/S2_SR_HARMONIZED/20240912T160901_20240912T161127_T17SLU
  type: Image      bands: 26 (8 selected for export)
  properties:
    BOA_ADD_OFFSET_B11: -1000
    BOA_ADD_OFFSET_B12: -1000
    BOA_ADD_OFFSET_B2: -1000
    BOA_ADD_OFFSET_B3: -1000
    BOA_ADD_OFFSET_B4: -1000
    BOA_ADD_OFFSET_B8: -1000
    BOA_ADD_OFFSET_B8A: -1000
    CLOUDY_PIXEL_PERCENTAGE: 12.900000
    GENERAL_QUALITY: PASSED
    GEOMETRIC_QUALITY: PASSED
    IMAGE_REFINING: REFINED
    MEAN_SOLAR_AZIMUTH_ANGLE: 145.722376
    MEAN_SOLAR_ZENITH_ANGLE: 35.198590
    MGRS_TILE: 17SLU
    PROCESSING_BASELINE: 05.11
    PRODUCT_ID: S2A_MSIL2A_20240912T160901_N0511_R140_T17SLU_20240912T221250
    SENSING_ORBIT_NUMBER: 140
    SPACECRAFT_NAME: Sentinel-2A
    system:time_start: 1726157487000
  export call:
    Export.image.toDrive({image: img, description: 'S2_SR_20240912_FallowBranch_export',
      region: aoi, scale: 20, crs: 'EPSG:32617', maxPixels: 1e9})

========================================================================================
S-07    file: S2C_MSIL2A_20250907T160911_N0511_R140_T17SLU_20250907T211518_clip.tif
========================================================================================
MTD_MSIL2A.xml
  General_Info / Product_Info
    PRODUCT_START_TIME              2025-09-07T16:09:11.024Z
    PRODUCT_URI                     S2C_MSIL2A_20250907T160911_N0511_R140_T17SLU_20250907T211518.SAFE
    PROCESSING_LEVEL                Level-2A
    PROCESSING_BASELINE             05.11
    GENERATION_TIME                 2025-09-07T21:15:18.000000Z
    SPACECRAFT_NAME                 Sentinel-2C
    SENSING_ORBIT_NUMBER            140
    SENSING_ORBIT_DIRECTION         DESCENDING
  General_Info / Product_Image_Characteristics
    Special_Values                  NODATA = 0 ; SATURATED = 65535
    BOA_QUANTIFICATION_VALUE        10000   unit="none"
    AOT_QUANTIFICATION_VALUE        1000.0  unit="none"
    BOA_ADD_OFFSET_VALUES_LIST      band_id 0..12  each  -1000
  Quality_Indicators_Info
    Cloud_Coverage_Assessment       3.48
    SENSOR_QUALITY                  PASSED
    GEOMETRIC_QUALITY               PASSED
    GENERAL_QUALITY                 PASSED
    RADIOMETRIC_QUALITY             PASSED
    FORMAT_CORRECTNESS              PASSED
MTD_DS.xml / MTD_TL.xml
    Image_Refining flag             REFINED
    Mean_Sun_Angle  ZENITH_ANGLE    33.4198   AZIMUTH_ANGLE  142.9588
    HORIZONTAL_CS_CODE              EPSG:32617
    Geoposition resolution=20       ULX 300000   ULY 3900000   XDIM 20  YDIM -20
    Image_Content_QI                THIN_CIRRUS_PERCENTAGE 0.015   HIGH_PROBA_CLOUDS_PERCENTAGE 1.914

========================================================================================
S-08    file: LC08_L2SP_018036_20250918_20250926_02_T2_clip.tif
========================================================================================
GROUP = LANDSAT_METADATA_FILE
  GROUP = PRODUCT_CONTENTS
    LANDSAT_PRODUCT_ID = "LC08_L2SP_018036_20250918_20250926_02_T2"
    PROCESSING_LEVEL = "L2SP"
    COLLECTION_NUMBER = 02
    COLLECTION_CATEGORY = "T2"
    OUTPUT_FORMAT = "GEOTIFF"
  END_GROUP = PRODUCT_CONTENTS
  GROUP = IMAGE_ATTRIBUTES
    SPACECRAFT_ID = "LANDSAT_8"
    SENSOR_ID = "OLI_TIRS"
    WRS_TYPE = 2
    WRS_PATH = 18
    WRS_ROW = 36
    DATE_ACQUIRED = 2025-09-18
    SCENE_CENTER_TIME = "16:05:02.8872412Z"
    CLOUD_COVER = 58.26
    CLOUD_COVER_LAND = 58.93
    IMAGE_QUALITY_OLI = 9
    SUN_AZIMUTH = 146.46143711
    SUN_ELEVATION = 52.81704899
    EARTH_SUN_DISTANCE = 1.0047973
  END_GROUP = IMAGE_ATTRIBUTES
  GROUP = PROJECTION_ATTRIBUTES
    MAP_PROJECTION = "UTM"
    DATUM = "WGS84"
    ELLIPSOID = "WGS84"
    UTM_ZONE = 17
    GRID_CELL_SIZE_REFLECTIVE = 30.00
    ORIENTATION = "NORTH_UP"
    CORNER_UL_PROJECTION_X_PRODUCT = 285300.000
    CORNER_UL_PROJECTION_Y_PRODUCT = 3946500.000
  END_GROUP = PROJECTION_ATTRIBUTES
  GROUP = LEVEL2_PROCESSING_RECORD
    DATE_PRODUCT_GENERATED = 2025-09-26
    PROCESSING_SOFTWARE_VERSION = "LPGS_16.4.0"
    ALGORITHM_SOURCE_SURFACE_REFLECTANCE = "LaSRC_1.6.0"
    DATA_SOURCE_OZONE = "VIIRS"
  END_GROUP = LEVEL2_PROCESSING_RECORD
  GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
    REFLECTANCE_MULT_BAND_2 = 2.75e-05
    REFLECTANCE_MULT_BAND_3 = 2.75e-05
    REFLECTANCE_MULT_BAND_4 = 2.75e-05
    REFLECTANCE_MULT_BAND_5 = 2.75e-05
    REFLECTANCE_MULT_BAND_6 = 2.75e-05
    REFLECTANCE_MULT_BAND_7 = 2.75e-05
    REFLECTANCE_ADD_BAND_2 = -0.2
    REFLECTANCE_ADD_BAND_3 = -0.2
    REFLECTANCE_ADD_BAND_4 = -0.2
    REFLECTANCE_ADD_BAND_5 = -0.2
    REFLECTANCE_ADD_BAND_6 = -0.2
    REFLECTANCE_ADD_BAND_7 = -0.2
  END_GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
  GROUP = LEVEL1_PROCESSING_RECORD
    PROCESSING_LEVEL = "L1TP"
    GROUND_CONTROL_POINTS_VERSION = 5
    GROUND_CONTROL_POINTS_MODEL = 19
    GEOMETRIC_RMSE_MODEL = 52.871
    GEOMETRIC_RMSE_MODEL_Y = 34.895
    GEOMETRIC_RMSE_MODEL_X = 39.722
  END_GROUP = LEVEL1_PROCESSING_RECORD
  GROUP = LEVEL1_RADIOMETRIC_RESCALING
    REFLECTANCE_MULT_BAND_2 = 2.0000E-05
    REFLECTANCE_MULT_BAND_3 = 2.0000E-05
    REFLECTANCE_MULT_BAND_4 = 2.0000E-05
    REFLECTANCE_MULT_BAND_5 = 2.0000E-05
    REFLECTANCE_MULT_BAND_6 = 2.0000E-05
    REFLECTANCE_MULT_BAND_7 = 2.0000E-05
    REFLECTANCE_ADD_BAND_2 = -0.100000
    REFLECTANCE_ADD_BAND_3 = -0.100000
    REFLECTANCE_ADD_BAND_4 = -0.100000
    REFLECTANCE_ADD_BAND_5 = -0.100000
    REFLECTANCE_ADD_BAND_6 = -0.100000
    REFLECTANCE_ADD_BAND_7 = -0.100000
  END_GROUP = LEVEL1_RADIOMETRIC_RESCALING
END_GROUP = LANDSAT_METADATA_FILE
END

========================================================================================
S-09    file: LC08_L2SP_018036_20260804_20260812_02_T1_clip.tif
========================================================================================
GROUP = LANDSAT_METADATA_FILE
  GROUP = PRODUCT_CONTENTS
    LANDSAT_PRODUCT_ID = "LC08_L2SP_018036_20260804_20260812_02_T1"
    PROCESSING_LEVEL = "L2SP"
    COLLECTION_NUMBER = 02
    COLLECTION_CATEGORY = "T1"
    OUTPUT_FORMAT = "GEOTIFF"
  END_GROUP = PRODUCT_CONTENTS
  GROUP = IMAGE_ATTRIBUTES
    SPACECRAFT_ID = "LANDSAT_8"
    SENSOR_ID = "OLI_TIRS"
    WRS_TYPE = 2
    WRS_PATH = 18
    WRS_ROW = 36
    DATE_ACQUIRED = 2026-08-04
    SCENE_CENTER_TIME = "16:05:21.4931421Z"
    CLOUD_COVER = 11.62
    CLOUD_COVER_LAND = 11.80
    IMAGE_QUALITY_OLI = 9
    SUN_AZIMUTH = 124.70594746
    SUN_ELEVATION = 63.66879989
    EARTH_SUN_DISTANCE = 1.0146128
  END_GROUP = IMAGE_ATTRIBUTES
  GROUP = PROJECTION_ATTRIBUTES
    MAP_PROJECTION = "UTM"
    DATUM = "WGS84"
    ELLIPSOID = "WGS84"
    UTM_ZONE = 17
    GRID_CELL_SIZE_REFLECTIVE = 30.00
    ORIENTATION = "NORTH_UP"
    CORNER_UL_PROJECTION_X_PRODUCT = 285420.000
    CORNER_UL_PROJECTION_Y_PRODUCT = 3946500.000
  END_GROUP = PROJECTION_ATTRIBUTES
  GROUP = LEVEL2_PROCESSING_RECORD
    DATE_PRODUCT_GENERATED = 2026-08-12
    PROCESSING_SOFTWARE_VERSION = "LPGS_16.4.0"
    ALGORITHM_SOURCE_SURFACE_REFLECTANCE = "LaSRC_1.6.0"
    DATA_SOURCE_OZONE = "VIIRS"
  END_GROUP = LEVEL2_PROCESSING_RECORD
  GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
    REFLECTANCE_MULT_BAND_2 = 2.75e-05
    REFLECTANCE_MULT_BAND_3 = 2.75e-05
    REFLECTANCE_MULT_BAND_4 = 2.75e-05
    REFLECTANCE_MULT_BAND_5 = 2.75e-05
    REFLECTANCE_MULT_BAND_6 = 2.75e-05
    REFLECTANCE_MULT_BAND_7 = 2.75e-05
    REFLECTANCE_ADD_BAND_2 = -0.2
    REFLECTANCE_ADD_BAND_3 = -0.2
    REFLECTANCE_ADD_BAND_4 = -0.2
    REFLECTANCE_ADD_BAND_5 = -0.2
    REFLECTANCE_ADD_BAND_6 = -0.2
    REFLECTANCE_ADD_BAND_7 = -0.2
  END_GROUP = LEVEL2_SURFACE_REFLECTANCE_PARAMETERS
  GROUP = LEVEL1_PROCESSING_RECORD
    PROCESSING_LEVEL = "L1TP"
    GROUND_CONTROL_POINTS_VERSION = 5
    GROUND_CONTROL_POINTS_MODEL = 655
    GEOMETRIC_RMSE_MODEL = 6.502
    GEOMETRIC_RMSE_MODEL_Y = 4.291
    GEOMETRIC_RMSE_MODEL_X = 4.885
  END_GROUP = LEVEL1_PROCESSING_RECORD
  GROUP = LEVEL1_RADIOMETRIC_RESCALING
    REFLECTANCE_MULT_BAND_2 = 2.0000E-05
    REFLECTANCE_MULT_BAND_3 = 2.0000E-05
    REFLECTANCE_MULT_BAND_4 = 2.0000E-05
    REFLECTANCE_MULT_BAND_5 = 2.0000E-05
    REFLECTANCE_MULT_BAND_6 = 2.0000E-05
    REFLECTANCE_MULT_BAND_7 = 2.0000E-05
    REFLECTANCE_ADD_BAND_2 = -0.100000
    REFLECTANCE_ADD_BAND_3 = -0.100000
    REFLECTANCE_ADD_BAND_4 = -0.100000
    REFLECTANCE_ADD_BAND_5 = -0.100000
    REFLECTANCE_ADD_BAND_6 = -0.100000

… (the rest is in the original file)
```
