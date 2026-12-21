# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Form\_IR-1\_imagery\_inspection.xlsx

[Open the file](inputs/Form_IR-1_imagery_inspection.xlsx) · Excel workbook, 12 KB

**Sheet: Summary**

| IMAGERY DELIVERY INSPECTION |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cypress Fork Mitigation Group     Form IR-1, rev. 3/2025 |   |   |   |   |   |   |   |
| Delivery |   |   |   |   |   |   |   |
| Project no. and site |   |   |   |   |   |   |   |
| Agreement and milestone |   |   |   |   |   |   |   |
| Contractor |   |   |   |   |   |   |   |
| Transmittal no. and drive |   |   |   |   |   |   |   |
| Date received |   |   |   |   |   |   |   |
| Inspected by |   |   |   |   |   |   |   |
| Inspection date |   |   |   |   |   |   |   |
| Notice to contractor due by |   |   |   |   |   |   |   |
| Tile count |   |   |   |   |   |   |   |
| Status | All blocks | Block 1 | Block 2 | Block 3 | Block 4 |   |   |
| Scheduled |   |   |   |   |   |   |   |
| ACCEPT |   |   |   |   |   |   |   |
| RETURN |   |   |   |   |   |   |   |
| RELOAD |   |   |   |   |   |   |   |
| Returned, % of scheduled |   |   |   |   |   |   |   |
| Horizontal accuracy (ft) |   |   |   |   |   |   |   |
| Measure | Project | Block 1 | Block 2 | Block 3 | Block 4 | Limit | Pass / fail |
| Checkpoints used |   |   |   |   |   |   |   |
| Mean error x |   |   |   |   |   |   |   |
| Mean error y |   |   |   |   |   |   |   |
| RMSE x |   |   |   |   |   |   |   |
| RMSE y |   |   |   |   |   |   |   |
| RMSE r |   |   |   |   |   |   |   |
| NSSDA 95% |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |   |
| Delivery result |   |   |   |   |   |   |   |
| Milestone 3 payment (release / hold) |   |   |   |   |   |   |   |
| Reload from drive (our copy) |   |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |
| Visual review (Section 5) is recorded separately on Form IR-2. |   |   |   |   |   |   |   |

**Sheet: Tile log**

| Tile log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per scheduled tile. Mark each check OK or X, or NC if it could not be checked. Status: ACCEPT, RETURN (contractor to correct) or RELOAD (our copy to be redone). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tile | Block | On drive | Drive = manifest | Server = drive | Opens / format (3.1, 3.2) | CRS (3.3) | Corners (3.4) | Bands (3.5) | Coverage (3.6) | Clipping (3.7) | Sidecar (3.8) | Flight date / sun (2.1, 2.2) | Block accuracy (4.3) | Status | What is wrong |

**Sheet: Checkpoints**

| Checkpoint test |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Error = image minus survey, US survey ft |   |   |   |   |   |   |   |   |   |   |   |
| Point | Block | Tile | Survey X | Survey Y | Image X | Image Y | Error x | Error y | Error r | Used (Y / N) | Reason if not used |

## LH26\_Exhibit\_B\_imagery\_spec.pdf

[Open the file](inputs/LH26_Exhibit_B_imagery_spec.pdf) · PDF, 255 KB

```
--- page 1 of 3 ---
Agreement CF-2026-014, Exhibit B
B-1
EXHIBIT B: IMAGERY SPECIFICATION
Agreement CF-2026-014 between Cypress Fork Mitigation Group ("Owner") and Peninsula Aerial Survey, Inc.
("Contractor")
2026 annual monitoring imagery, Long Hammock Mitigation Bank, Osceola County, Florida
Owner project 26-117. Dated 20 February 2026
1. Coverage
1.1
The project area is the bank boundary plus a 300 ft buffer, flown in four blocks.
1.2
The delivery is the 52 tiles listed in LH26_tile_index.csv and shown on Attachment 1. Each tile is 2,500 ft
square and is named for its southwest corner in hundreds of feet: LH26_E6225_N13875 has its
southwest corner at E 622,500, N 1,387,500.
1.3
Tiles that are not on the index are not part of the delivery and are not paid for.
2. Flight
2.1
Imagery is flown between 1 April and 31 May 2026. Later flying needs the Owner's written approval.
2.2
Sun elevation at exposure is 35 degrees or more.
3. Tile files
3.1
GeoTIFF with lossless compression (LZW or DEFLATE).
3.2
5,000 columns by 5,000 rows at a pixel size of 0.50 US survey ft.
3.3
Coordinate reference system NAD83(2011) / Florida East (ftUS), EPSG:6438, written in the file header.
3.4
Georeferencing is PixelIsArea. Tile corners agree with the tile index within 0.01 ft.
3.5
Four bands, 16-bit unsigned, in the order red, green, blue, near infrared.
3.6
NoData is 0. The part of each tile inside the project area is fully covered by valid pixels, so a tile's valid
percentage is never less than its pct_in_buffer on the index.
3.7
No more than 0.50 percent of the valid pixels in any band are clipped at the top of the range.
3.8
Each tile has an XML sidecar of the same name giving acquisition date, start time, sun elevation, pixel
size, horizontal datum and sensor.
4. Horizontal accuracy
4.1
The Owner tests accuracy with at least 20 surveyed checkpoints, no fewer than 5 in each block, that
were not used by the Contractor as control. Errors are taken as image position minus surveyed position.
4.2
For the whole project, RMSE in x and RMSE in y are each 1.00 ft or less, and NSSDA horizontal
accuracy at 95 percent confidence (1.7308 x RMSEr) is 2.45 ft or less.
4.3
For each block, the mean error in x and the mean error in y are each within plus or minus 0.50 ft. A block
that exceeds this has a systematic shift. It fails as a block, and all of its tiles are returned for
re-rectification.
4.4
A checkpoint is left out of the test only where the field or image notes show a reason. The reason is
recorded with the results.
5. Visual quality
5.1
Tiles are free of cloud, cloud shadow, smear, and visible mismatch over 2 pixels at seamlines.
5.2
Color and tone are consistent from tile to tile within a block.

--- page 2 of 3 ---
Agreement CF-2026-014, Exhibit B
B-2
6. Delivery
6.1
Files are delivered on an external drive with an MD5 manifest listing every .tif and .xml file.
6.2
A file whose checksum on the delivery drive does not match the manifest is not accepted. Redelivered
files come with a new manifest.
7. Inspection and acceptance
7.1
The Owner inspects the delivery and gives written notice of any returned tiles within 10 business days of
receipt.
7.2
Inspection is tile by tile. A tile that fails any item of Section 3, 5 or 6 is returned. Where only the sidecar is
at fault, only the sidecar has to be sent again.
7.3
All corrections to delivered files are made by the Contractor, who redelivers within 10 business days of
the notice.
7.4
Files damaged in the Owner's own copying are recopied by the Owner from the delivery drive and are
not counted as returned.
7.5
If more than 10 percent of the scheduled tiles are returned, payment of Milestone 3 (Imagery Delivery) is
held until the redelivered tiles pass inspection. Tiles never delivered count as returned.

--- page 3 of 3 ---
Agreement CF-2026-014, Exhibit B
B-3
ATTACHMENT 1: TILE LAYOUT
```

## LH26\_checkpoints.xlsx

[Open the file](inputs/LH26_checkpoints.xlsx) · Excel workbook, 10 KB

**Sheet: Survey**

| Long Hammock 2026 image checkpoints |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Crew: A. Jackson. RTK GNSS on FPRN. NAD83(2011) Florida East, US survey ft (EPSG:6438). NAVD88 elevations. |   |   |   |   |   |   |   |   |
| PNL = 24 in panel centered on a nail. PID = photo-identifiable hard corner. Not given to the imagery contractor. |   |   |   |   |   |   |   |   |
| Point | Northing | Easting | Elev | Code | Description | Date shot | H prec (ft) | Field notes |
| CP-01 | 1,398,557.66 | 624409 | 63.36 | PNL | 24in panel | 2026-05-04 | 0.07 |   |
| CP-02 | 1,397,737.91 | 629898 | 69.87 | PID | culvert headwall NE cor | 2026-05-04 | 0.04 |   |
| CP-03 | 1,395,270.78 | 622964 | 58.55 | PNL | 24in panel | 2026-05-04 | 0.06 |   |
| CP-04 | 1,394,573.60 | 626007 | 63.48 | PNL | 24in panel | 2026-05-04 | 0.04 |   |
| CP-05 | 1,393,600.59 | 628869 | 64.34 | PNL | 24in panel | 2026-05-04 | 0.03 |   |
| CP-06 | 1,391,894.45 | 622247 | 70.21 | PNL | 24in panel | 2026-05-04 | 0.05 |   |
| CP-07 | 1,391,465.91 | 625089 | 65.19 | PID | conc pad NW cor | 2026-05-04 | 0.07 |   |
| CP-08 | 1,390,395.88 | 627603 | 66.52 | PNL | 24in panel | 2026-05-04 | 0.03 |   |
| CP-09 | 1,398,619.53 | 633768 | 66.95 | PNL | 24in panel | 2026-05-05 | 0.04 |   |
| CP-10 | 1,396,356.40 | 631964 | 59.26 | PNL | 24in panel | 2026-05-05 | 0.05 |   |
| CP-11 | 1,396,025.63 | 634668 | 60.35 | PNL | 24in panel | 2026-05-05 | 0.03 | Panel pickup 5/8: panel found dragged off the nail, hoof prints all around. Nail undisturbed, reshot OK. |
| CP-12 | 1,394,236.91 | 630102 | 62.04 | PID | conc weir SW cor | 2026-05-05 | 0.07 |   |
| CP-13 | 1,393,061.44 | 635833 | 68.12 | PID | culvert headwall NE cor | 2026-05-05 | 0.05 |   |
| CP-14 | 1,390,899.25 | 631059 | 67.37 | PID | conc weir SW cor | 2026-05-05 | 0.05 |   |
| CP-15 | 1,390,219.48 | 634709 | 67.7 | PID | conc weir SW cor | 2026-05-05 | 0.04 |   |
| CP-16 | 1,390,199.05 | 637744 | 67.88 | PNL | 24in panel | 2026-05-05 | 0.07 |   |
| CP-17 | 1,387,675.29 | 623245 | 64.7 | PNL | 24in panel | 2026-05-05 | 0.07 |   |
| CP-18 | 1,389,400.04 | 623716 | 68.24 | PID | conc weir SW cor | 2026-05-05 | 0.06 |   |
| CP-19 | 1,387,195.98 | 625172 | 59.11 | PNL | 24in panel | 2026-05-05 | 0.06 |   |
| CP-20 | 1,385,944.43 | 626552 | 63.06 | PNL | 24in panel | 2026-05-05 | 0.04 |   |
| CP-21 | 1,385,202.28 | 628622 | 61.51 | PID | conc pad NW cor | 2026-05-05 | 0.04 |   |
| CP-22 | 1,386,765.83 | 629660 | 67.91 | PID | cattle guard SE cor | 2026-05-05 | 0.04 |   |
| CP-23 | 1,381,515.08 | 629851 | 60.82 | PNL | 24in panel | 2026-05-05 | 0.05 |   |
| CP-24 | 1,387,665.32 | 630792 | 66.59 | PNL | 24in panel | 2026-06-02 | 0.05 | Panel set and shot 6/2 for reflight |
| CP-25 | 1,389,490.48 | 634567 | 66.25 | PNL | 24in panel | 2026-06-02 | 0.03 | Panel set and shot 6/2 for reflight |
| CP-26 | 1,388,089.71 | 636807 | 61.79 | PNL | 24in panel | 2026-06-02 | 0.05 | Panel set and shot 6/2 for reflight |
| CP-27 | 1,385,305.10 | 631927 | 62.07 | PNL | 24in panel | 2026-06-02 | 0.03 | Panel set and shot 6/2 for reflight |
| CP-28 | 1,386,782.71 | 634499 | 66.42 | PID | boardwalk cor | 2026-06-02 | 0.05 | Shot 6/2 |
| CP-29 | 1,382,683.69 | 631211 | 67.82 | PNL | 24in panel | 2026-06-02 | 0.05 | Panel set and shot 6/2 for reflight |
| CP-30 | 1,384,036.37 | 634258 | 70.78 | PNL | 24in panel | 2026-06-02 | 0.07 | Panel set and shot 6/2 for reflight |

**Sheet: Image picks**

| Checkpoint positions read from the delivered tiles |   |   |   |   |   |
|---|---|---|---|---|---|
| Picked by F. Begay, 7/9 and 7/10/2026, from the server copies at 1:100. Tile coordinates as they read, US survey ft. |   |   |   |   |   |
| Point | Block | Tile | Image easting (X) | Image northing (Y) | Pick notes |
| CP-01 | 1 | LH26\_E6225\_N13975 | 624409 | 1,398,557.29 |   |
| CP-02 | 1 | LH26\_E6275\_N13975 | 629899 | 1,397,738.06 |   |
| CP-03 | 1 | LH26\_E6225\_N13950 | 622964 | 1,395,270.45 |   |
| CP-04 | 1 | LH26\_E6250\_N13925 | 626006 | 1,394,573.78 |   |
| CP-05 | 1 | LH26\_E6275\_N13925 | 628869 | 1393600 |   |
| CP-06 | 1 | LH26\_E6200\_N13900 | 622247 | 1,391,894.32 |   |
| CP-07 | 1 | LH26\_E6250\_N13900 | 625090 | 1,391,466.39 |   |
| CP-08 | 1 | LH26\_E6275\_N13900 | 627602 | 1,390,396.09 |   |
| CP-09 | 2 | LH26\_E6325\_N13975 | 633767 | 1,398,619.62 |   |
| CP-10 | 2 | LH26\_E6300\_N13950 | 631964 | 1,396,356.91 |   |
| CP-11 | 2 | LH26\_E6325\_N13950 | 634673 | 1,396,021.51 | Good clear target |
| CP-12 | 2 | LH26\_E6300\_N13925 | 630102 | 1,394,236.57 |   |
| CP-13 | 2 | LH26\_E6350\_N13925 | 635833 | 1,393,061.35 |   |
| CP-14 | 2 | LH26\_E6300\_N13900 | 631060 | 1,390,899.50 |   |
| CP-15 | 2 | LH26\_E6325\_N13900 | 634709 | 1,390,219.44 |   |
| CP-16 | 2 | LH26\_E6375\_N13900 | 637743 | 1,390,198.49 |   |
| CP-17 | 3 | LH26\_E6225\_N13875 | 623245 | 1,387,675.28 |   |
| CP-18 | 3 | LH26\_E6225\_N13875 | 623716 | 1,389,400.15 |   |
| CP-19 | 3 | LH26\_E6250\_N13850 | 625172 | 1,387,196.71 |   |
| CP-20 | 3 | LH26\_E6250\_N13850 | 626553 | 1,385,944.10 |   |
| CP-21 | 3 | LH26\_E6275\_N13850 |   |   | Corner in oak shadow, could not pick |
| CP-22 | 3 | LH26\_E6275\_N13850 | 629660 | 1,386,765.43 |   |
| CP-23 | 3 | LH26\_E6275\_N13800 | 629851 | 1,381,514.92 |   |
| CP-24 | 4 | LH26\_E6300\_N13875 | 630793 | 1,387,665.36 |   |
| CP-25 | 4 | LH26\_E6325\_N13875 | 634568 | 1,389,490.37 |   |
| CP-26 | 4 | LH26\_E6350\_N13875 | 636809 | 1,388,089.30 |   |
| CP-27 | 4 | LH26\_E6300\_N13850 | 631928 | 1,385,305.57 |   |
| CP-28 | 4 | LH26\_E6325\_N13850 | 634500 | 1,386,782.11 |   |
| CP-29 | 4 | LH26\_E6300\_N13825 | 631212 | 1,382,683.79 |   |
| CP-30 | 4 | LH26\_E6325\_N13825 | 634259 | 1,384,035.90 |   |

## LH26\_image\_inventory.csv

[Open the file](inputs/LH26_image_inventory.csv) · CSV table, 17 KB

| file | bytes | read\_status | compression | cols | rows | bands | dtype | nodata | epsg | crs\_name | area\_or\_point | ul\_x | ul\_y | px\_x | px\_y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LH26\_E6200\_N13875.tif | 30545730 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 620000.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6200\_N13900.tif | 96007944 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 620000.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6200\_N13925.tif | 120891489 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 620000.000 | 1395000.000 | 0.500 | 0.500 |
| LH26\_E6200\_N13950.tif | 94037261 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 620000.000 | 1397500.000 | 0.500 | 0.500 |
| LH26\_E6200\_N13975.tif | 24826733 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 620000.000 | 1400000.000 | 0.500 | 0.500 |
| LH26\_E6225\_N13875.tif | 161012405 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 622500.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6225\_N13900.tif | 172208502 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 622500.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6225\_N13925.tif | 171608575 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 622500.000 | 1395000.000 | 0.500 | 0.500 |
| LH26\_E6225\_N13950.tif | 172357022 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 622500.000 | 1397500.000 | 0.500 | 0.500 |
| LH26\_E6225\_N13975.tif | 110013037 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 622500.000 | 1400000.000 | 0.500 | 0.500 |
| LH26\_E6250\_N13825.tif | 58861596 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 625000.000 | 1385000.000 | 0.500 | 0.500 |
| LH26\_E6250\_N13850.tif | 162128456 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 625000.000 | 1387500.000 | 0.500 | 0.500 |
| LH26\_E6250\_N13875.tif | 168430456 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6250\_N13900.tif | 170853206 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 625000.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6250\_N13925.tif | 168901521 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 625000.000 | 1395000.000 | 0.500 | 0.500 |
| LH26\_E6250\_N13950.tif | 162466007 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Point | 624999.750 | 1397500.250 | 0.500 | 0.500 |
| LH26\_E6250\_N13975.tif | 127680653 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Point | 624999.750 | 1400000.250 | 0.500 | 0.500 |
| LH26\_E6275\_N13800.tif | 68623187 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1382500.000 | 0.500 | 0.500 |
| LH26\_E6275\_N13825.tif | 169747698 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1385000.000 | 0.500 | 0.500 |
| LH26\_E6275\_N13850.tif | 169412832 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1387500.000 | 0.500 | 0.500 |
| LH26\_E6275\_N13875.tif | 162198571 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 625000.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6275\_N13900.tif | 161100426 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6275\_N13925.tif | 167552999 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1395000.000 | 0.500 | 0.500 |
| LH26\_E6275\_N13950.tif | 165429197 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1397500.000 | 0.500 | 0.500 |
| LH26\_E6275\_N13975.tif | 127587205 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 627500.000 | 1400000.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13800.tif | 119212142 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 630000.000 | 1382500.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13825.tif | 172186485 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 630000.000 | 1385000.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13850.tif | 175672280 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 630000.000 | 1387500.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13875.tif | 163892789 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 630000.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13900.tif | 175339232 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 2236 | NAD83 / Florida East (ftUS) | Area | 630000.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13925.tif | 168057435 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 630000.000 | 1395000.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13950.tif | 173967658 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 630000.000 | 1397500.000 | 0.500 | 0.500 |
| LH26\_E6300\_N13975.tif | 138436145 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 630000.000 | 1400000.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13800.tif | 66788539 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 632500.000 | 1382500.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13825.tif | 165532139 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 632500.000 | 1385000.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13850.tif | 164358130 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 632500.000 | 1387500.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13875.tif | 167088835 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 632500.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13900.tif | 164009034 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 2236 | NAD83 / Florida East (ftUS) | Area | 632500.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13925.tif | 100663296 | TIFFReadEncodedTile() failed: read error at band 3, tile row 11 | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 632500.000 | 1395000.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13950.tif | 173497305 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 632500.000 | 1397500.000 | 0.500 | 0.500 |
| LH26\_E6325\_N13975.tif | 128549376 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 632500.000 | 1400000.000 | 0.500 | 0.500 |
| LH26\_E6350\_N13825.tif | 44973210 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 635000.000 | 1385000.000 | 0.500 | 0.500 |
| LH26\_E6350\_N13850.tif | 168820946 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 635000.000 | 1387500.000 | 0.500 | 0.500 |
| LH26\_E6350\_N13875.tif | 166600590 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 635000.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6350\_N13900.tif | 174333185 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 2236 | NAD83 / Florida East (ftUS) | Area | 635000.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6350\_N13925.tif | 133754418 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 635000.000 | 1395000.000 | 0.500 | 0.500 |
| LH26\_E6350\_N13950.tif | 127458553 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 635000.000 | 1397500.000 | 0.500 | 0.500 |
| LH26\_E6350\_N13975.tif | 46821564 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 635000.000 | 1400000.000 | 0.500 | 0.500 |
| LH26\_E6375\_N13850.tif | 73971916 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 637500.000 | 1387500.000 | 0.500 | 0.500 |
| LH26\_E6375\_N13875.tif | 79434117 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 637500.000 | 1390000.000 | 0.500 | 0.500 |
| LH26\_E6375\_N13900.tif | 34639814 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 637500.000 | 1392500.000 | 0.500 | 0.500 |
| LH26\_E6400\_N13875.tif | 65524623 | OK | LZW | 5000 | 5000 | 4 | UInt16 | 0 | 6438 | NAD83(2011) / Florida East (ftUS) | Area | 640000.000 | 1390000.000 | 0.500 | 0.500 |

… (more columns in the original file)

## LH26\_load\_log.csv

[Open the file](inputs/LH26_load_log.csv) · CSV table, 13 KB

| copied\_at | file | bytes\_drive | md5\_drive | bytes\_server | md5\_server | copy\_status |
|---|---|---|---|---|---|---|
| 2026-07-08 14:11:22 | LH26\_E6200\_N13875.tif | 30545730 | 084a3706230bf47350b2efb9c0b3ee0f | 30545730 | 084a3706230bf47350b2efb9c0b3ee0f | COPIED |
| 2026-07-08 14:11:23 | LH26\_E6200\_N13875.xml | 3392 | 05a64cce3f4760791746bc60e5df7867 | 3392 | 05a64cce3f4760791746bc60e5df7867 | COPIED |
| 2026-07-08 14:11:28 | LH26\_E6200\_N13900.tif | 96007944 | fb4f1e7ded95df1f17c9e49ae91763f8 | 96007944 | fb4f1e7ded95df1f17c9e49ae91763f8 | COPIED |
| 2026-07-08 14:11:29 | LH26\_E6200\_N13900.xml | 3406 | 018a05e56a311ce17f767e35b39cc4a8 | 3406 | 018a05e56a311ce17f767e35b39cc4a8 | COPIED |
| 2026-07-08 14:11:35 | LH26\_E6200\_N13925.tif | 120891489 | a5806fab10bfca6e52588f541ea79504 | 120891489 | a5806fab10bfca6e52588f541ea79504 | COPIED |
| 2026-07-08 14:11:37 | LH26\_E6200\_N13925.xml | 3417 | 34f019253d78affe80b82f1b392f5980 | 3417 | 34f019253d78affe80b82f1b392f5980 | COPIED |
| 2026-07-08 14:11:42 | LH26\_E6200\_N13950.tif | 94037261 | 96ec2fb7a69ff146b834e4b2acb0121d | 94037261 | 96ec2fb7a69ff146b834e4b2acb0121d | COPIED |
| 2026-07-08 14:11:43 | LH26\_E6200\_N13950.xml | 3430 | 1e065b8480770fbe2bef8fb3e18b71a4 | 3430 | 1e065b8480770fbe2bef8fb3e18b71a4 | COPIED |
| 2026-07-08 14:11:45 | LH26\_E6200\_N13975.tif | 24826733 | 772d311ceebb85bf97248992990ee27b | 24826733 | 772d311ceebb85bf97248992990ee27b | COPIED |
| 2026-07-08 14:11:45 | LH26\_E6200\_N13975.xml | 3393 | 26ec64ca6e923d840bca789e255c0554 | 3393 | 26ec64ca6e923d840bca789e255c0554 | COPIED |
| 2026-07-08 14:11:53 | LH26\_E6225\_N13875.tif | 161012405 | 367310022146c79fbf25a7b67347c1d0 | 161012405 | 367310022146c79fbf25a7b67347c1d0 | COPIED |
| 2026-07-08 14:11:54 | LH26\_E6225\_N13875.xml | 3415 | af08b3bc2024a365322106ea9e3666c4 | 3415 | af08b3bc2024a365322106ea9e3666c4 | COPIED |
| 2026-07-08 14:12:04 | LH26\_E6225\_N13900.tif | 172208502 | f442e56ba9ac0f861b5c3f397ed25f3c | 172208502 | f442e56ba9ac0f861b5c3f397ed25f3c | COPIED |
| 2026-07-08 14:12:05 | LH26\_E6225\_N13900.xml | 3429 | ce16a93e6ac4f1a827be471be6274642 | 3429 | ce16a93e6ac4f1a827be471be6274642 | COPIED |
| 2026-07-08 14:12:14 | LH26\_E6225\_N13925.tif | 171608575 | aaf73c8e492babf730ce850d2ab4e220 | 171608575 | aaf73c8e492babf730ce850d2ab4e220 | COPIED |
| 2026-07-08 14:12:16 | LH26\_E6225\_N13925.xml | 3380 | f5dab1b9ab1ea921ce832c75bdf1020e | 3380 | f5dab1b9ab1ea921ce832c75bdf1020e | COPIED |
| 2026-07-08 14:12:25 | LH26\_E6225\_N13950.tif | 172357022 | dfdf7c9e1ee85e0c08c05d45d743e9ff | 172357022 | dfdf7c9e1ee85e0c08c05d45d743e9ff | COPIED |
| 2026-07-08 14:12:26 | LH26\_E6225\_N13950.xml | 3406 | ee96b6e7fe7576cffacb56fea5b6484d | 3406 | ee96b6e7fe7576cffacb56fea5b6484d | COPIED |
| 2026-07-08 14:12:32 | LH26\_E6225\_N13975.tif | 110013037 | 537b16177876f80f2356305c9e947136 | 110013037 | 537b16177876f80f2356305c9e947136 | COPIED |
| 2026-07-08 14:12:34 | LH26\_E6225\_N13975.xml | 3382 | 8acaf5f0ccb500804bf3fe08595d0d33 | 3382 | 8acaf5f0ccb500804bf3fe08595d0d33 | COPIED |
| 2026-07-08 14:12:38 | LH26\_E6250\_N13825.tif | 58861596 | 678d1de28e1fb308a13c97db9390c903 | 58861596 | 678d1de28e1fb308a13c97db9390c903 | COPIED |
| 2026-07-08 14:12:39 | LH26\_E6250\_N13825.xml | 3396 | b0212362230c2f73a37b1f1fc87c82c7 | 3396 | b0212362230c2f73a37b1f1fc87c82c7 | COPIED |
| 2026-07-08 14:12:47 | LH26\_E6250\_N13850.tif | 162128456 | 9885c8bd233b50eeff2b58243e343143 | 162128456 | 9885c8bd233b50eeff2b58243e343143 | COPIED |
| 2026-07-08 14:12:48 | LH26\_E6250\_N13850.xml | 3428 | cc68f910244209c4c178b98132180d5b | 3428 | cc68f910244209c4c178b98132180d5b | COPIED |
| 2026-07-08 14:12:56 | LH26\_E6250\_N13875.tif | 168430456 | c42323bffd0f64b718e5626b15d2adc2 | 168430456 | c42323bffd0f64b718e5626b15d2adc2 | COPIED |
| 2026-07-08 14:12:57 | LH26\_E6250\_N13875.xml | 3426 | 78bada55a0d8c6754355806afd1bb0b2 | 3426 | 78bada55a0d8c6754355806afd1bb0b2 | COPIED |
| 2026-07-08 14:13:06 | LH26\_E6250\_N13900.tif | 170853206 | 2a73618c30c06fc8ecd08afd9bb49974 | 170853206 | 2a73618c30c06fc8ecd08afd9bb49974 | COPIED |
| 2026-07-08 14:13:06 | LH26\_E6250\_N13900.xml | 3412 | 8d9412413c2376ac5107f99eb0d64b9b | 3412 | 8d9412413c2376ac5107f99eb0d64b9b | COPIED |
| 2026-07-08 14:13:15 | LH26\_E6250\_N13925.tif | 168901521 | 71f21dddefda196ffe3b5275a30c683c | 168901521 | 71f21dddefda196ffe3b5275a30c683c | COPIED |
| 2026-07-08 14:13:15 | LH26\_E6250\_N13925.xml | 3428 | b8a108b974ec1eaaf48abf110ab6017f | 3428 | b8a108b974ec1eaaf48abf110ab6017f | COPIED |
| 2026-07-08 14:13:24 | LH26\_E6250\_N13950.tif | 162466007 | 7898ea12717ab19502987bd656914718 | 162466007 | 7898ea12717ab19502987bd656914718 | COPIED |
| 2026-07-08 14:13:25 | LH26\_E6250\_N13950.xml | 3384 | 3de119c4425d04882d61dada8c23df6c | 3384 | 3de119c4425d04882d61dada8c23df6c | COPIED |
| 2026-07-08 14:13:32 | LH26\_E6250\_N13975.tif | 127680653 | f93201ea33a0ba3363bb843078e5fc92 | 127680653 | f93201ea33a0ba3363bb843078e5fc92 | COPIED |
| 2026-07-08 14:13:32 | LH26\_E6250\_N13975.xml | 3420 | 254e82efeb35d9e9b83cda53b20f5f11 | 3420 | 254e82efeb35d9e9b83cda53b20f5f11 | COPIED |
| 2026-07-08 14:13:37 | LH26\_E6275\_N13800.tif | 68623187 | b86931f66c480ddfabb921a76db6ca58 | 68623187 | b86931f66c480ddfabb921a76db6ca58 | COPIED |
| 2026-07-08 14:13:37 | LH26\_E6275\_N13800.xml | 3407 | 90acd397f7387c4fd066bc0399bd9546 | 3407 | 90acd397f7387c4fd066bc0399bd9546 | COPIED |
| 2026-07-08 14:13:46 | LH26\_E6275\_N13825.tif | 169747698 | dd38a127625cea1387fdbba1bae72b3b | 169747698 | dd38a127625cea1387fdbba1bae72b3b | COPIED |
| 2026-07-08 14:13:47 | LH26\_E6275\_N13825.xml | 3412 | 3af13deb9fd3132cc41218cd2a83f1c9 | 3412 | 3af13deb9fd3132cc41218cd2a83f1c9 | COPIED |
| 2026-07-08 14:13:56 | LH26\_E6275\_N13850.tif | 169412832 | 4fc504e549e3fb796bbefc35a652c9a3 | 169412832 | 4fc504e549e3fb796bbefc35a652c9a3 | COPIED |
| 2026-07-08 14:13:57 | LH26\_E6275\_N13850.xml | 3390 | f20ecdc92fff45acaaa942b62d7a2f19 | 3390 | f20ecdc92fff45acaaa942b62d7a2f19 | COPIED |
| 2026-07-08 14:14:06 | LH26\_E6275\_N13875.tif | 162198571 | a10f993c085300bfe691b2d93be547fc | 162198571 | a10f993c085300bfe691b2d93be547fc | COPIED |
| 2026-07-08 14:14:06 | LH26\_E6275\_N13875.xml | 3439 | 1f707fb4c6220af65af3c0c8c8fac424 | 3439 | 1f707fb4c6220af65af3c0c8c8fac424 | COPIED |
| 2026-07-08 14:14:15 | LH26\_E6275\_N13900.tif | 161100426 | 5862e596ce675e77f30621a8b9b3412c | 161100426 | 5862e596ce675e77f30621a8b9b3412c | COPIED |
| 2026-07-08 14:14:16 | LH26\_E6275\_N13900.xml | 3380 | 7e9ef8618b5fff2890659618143a9676 | 3380 | 7e9ef8618b5fff2890659618143a9676 | COPIED |
| 2026-07-08 14:14:25 | LH26\_E6275\_N13925.tif | 167552999 | adc5bebed8668aede32edc54326b19cb | 167552999 | adc5bebed8668aede32edc54326b19cb | COPIED |
| 2026-07-08 14:14:25 | LH26\_E6275\_N13925.xml | 3384 | 10956f27fa859dadfa62d099bf1ac579 | 3384 | 10956f27fa859dadfa62d099bf1ac579 | COPIED |
| 2026-07-08 14:14:35 | LH26\_E6275\_N13950.tif | 165429197 | 28eb4475e6df000f070a32673bacf127 | 165429197 | 28eb4475e6df000f070a32673bacf127 | COPIED |
| 2026-07-08 14:14:35 | LH26\_E6275\_N13950.xml | 3385 | 1f74b7eb7e9d4472cbeb275e0c53ce65 | 3385 | 1f74b7eb7e9d4472cbeb275e0c53ce65 | COPIED |
| 2026-07-08 14:14:42 | LH26\_E6275\_N13975.tif | 127587205 | d61c8d3d7cdf3169d6abc40d9f656299 | 127587205 | d61c8d3d7cdf3169d6abc40d9f656299 | COPIED |
| 2026-07-08 14:14:43 | LH26\_E6275\_N13975.xml | 3435 | 2b795a212aedc828f8f1e525d7099a4b | 3435 | 2b795a212aedc828f8f1e525d7099a4b | COPIED |
| 2026-07-08 14:14:49 | LH26\_E6300\_N13800.tif | 119212142 | 931cfc7b280d1784f5f79275297f05fd | 119212142 | 931cfc7b280d1784f5f79275297f05fd | COPIED |
| 2026-07-08 14:14:58 | LH26\_E6300\_N13825.tif | 172186485 | af84d7d3a8171473a77b3d03f200f4e0 | 172186485 | af84d7d3a8171473a77b3d03f200f4e0 | COPIED |
| 2026-07-08 14:14:59 | LH26\_E6300\_N13825.xml | 3399 | 8e35088269af853d19c28282b774fe02 | 3399 | 8e35088269af853d19c28282b774fe02 | COPIED |
| 2026-07-08 14:15:08 | LH26\_E6300\_N13850.tif | 175672280 | 67886560c11e2a3ab9b44853a1e1dd3b | 175672280 | 67886560c11e2a3ab9b44853a1e1dd3b | COPIED |
| 2026-07-08 14:15:10 | LH26\_E6300\_N13850.xml | 3416 | 2c90f5da9c123d822a9ce643f05300a7 | 3416 | 2c90f5da9c123d822a9ce643f05300a7 | COPIED |
| 2026-07-08 14:15:19 | LH26\_E6300\_N13875.tif | 163892789 | 9aeede5007a45c3662b6039441a5d644 | 163892789 | 9aeede5007a45c3662b6039441a5d644 | COPIED |
| 2026-07-08 14:15:20 | LH26\_E6300\_N13875.xml | 3422 | 87130fad21823ded9e674d68695453e3 | 3422 | 87130fad21823ded9e674d68695453e3 | COPIED |
| 2026-07-08 14:15:30 | LH26\_E6300\_N13900.tif | 175339232 | 3600b8723d31c442f696d3c7d8e1c9ce | 175339232 | 3600b8723d31c442f696d3c7d8e1c9ce | COPIED |
| 2026-07-08 14:15:31 | LH26\_E6300\_N13900.xml | 3423 | f68eee71bf2a51134956a3581b31a61a | 3423 | f68eee71bf2a51134956a3581b31a61a | COPIED |

… (44 more rows in the original file)

## LH26\_manifest.md5

[Open the file](inputs/LH26_manifest.md5) · MD5 file, 6 KB

```
084a3706230bf47350b2efb9c0b3ee0f *LH26_E6200_N13875.tif
05a64cce3f4760791746bc60e5df7867 *LH26_E6200_N13875.xml
fb4f1e7ded95df1f17c9e49ae91763f8 *LH26_E6200_N13900.tif
018a05e56a311ce17f767e35b39cc4a8 *LH26_E6200_N13900.xml
a5806fab10bfca6e52588f541ea79504 *LH26_E6200_N13925.tif
34f019253d78affe80b82f1b392f5980 *LH26_E6200_N13925.xml
96ec2fb7a69ff146b834e4b2acb0121d *LH26_E6200_N13950.tif
1e065b8480770fbe2bef8fb3e18b71a4 *LH26_E6200_N13950.xml
772d311ceebb85bf97248992990ee27b *LH26_E6200_N13975.tif
26ec64ca6e923d840bca789e255c0554 *LH26_E6200_N13975.xml
367310022146c79fbf25a7b67347c1d0 *LH26_E6225_N13875.tif
af08b3bc2024a365322106ea9e3666c4 *LH26_E6225_N13875.xml
f442e56ba9ac0f861b5c3f397ed25f3c *LH26_E6225_N13900.tif
ce16a93e6ac4f1a827be471be6274642 *LH26_E6225_N13900.xml
2097751168440c80dc89dd35b54ec5e0 *LH26_E6225_N13925.tif
f5dab1b9ab1ea921ce832c75bdf1020e *LH26_E6225_N13925.xml
dfdf7c9e1ee85e0c08c05d45d743e9ff *LH26_E6225_N13950.tif
ee96b6e7fe7576cffacb56fea5b6484d *LH26_E6225_N13950.xml
537b16177876f80f2356305c9e947136 *LH26_E6225_N13975.tif
8acaf5f0ccb500804bf3fe08595d0d33 *LH26_E6225_N13975.xml
678d1de28e1fb308a13c97db9390c903 *LH26_E6250_N13825.tif
b0212362230c2f73a37b1f1fc87c82c7 *LH26_E6250_N13825.xml
9885c8bd233b50eeff2b58243e343143 *LH26_E6250_N13850.tif
cc68f910244209c4c178b98132180d5b *LH26_E6250_N13850.xml
c42323bffd0f64b718e5626b15d2adc2 *LH26_E6250_N13875.tif
78bada55a0d8c6754355806afd1bb0b2 *LH26_E6250_N13875.xml
2a73618c30c06fc8ecd08afd9bb49974 *LH26_E6250_N13900.tif
8d9412413c2376ac5107f99eb0d64b9b *LH26_E6250_N13900.xml
71f21dddefda196ffe3b5275a30c683c *LH26_E6250_N13925.tif
b8a108b974ec1eaaf48abf110ab6017f *LH26_E6250_N13925.xml
7898ea12717ab19502987bd656914718 *LH26_E6250_N13950.tif
3de119c4425d04882d61dada8c23df6c *LH26_E6250_N13950.xml
f93201ea33a0ba3363bb843078e5fc92 *LH26_E6250_N13975.tif
254e82efeb35d9e9b83cda53b20f5f11 *LH26_E6250_N13975.xml
b86931f66c480ddfabb921a76db6ca58 *LH26_E6275_N13800.tif
90acd397f7387c4fd066bc0399bd9546 *LH26_E6275_N13800.xml
dd38a127625cea1387fdbba1bae72b3b *LH26_E6275_N13825.tif
3af13deb9fd3132cc41218cd2a83f1c9 *LH26_E6275_N13825.xml
4fc504e549e3fb796bbefc35a652c9a3 *LH26_E6275_N13850.tif
f20ecdc92fff45acaaa942b62d7a2f19 *LH26_E6275_N13850.xml
a10f993c085300bfe691b2d93be547fc *LH26_E6275_N13875.tif
1f707fb4c6220af65af3c0c8c8fac424 *LH26_E6275_N13875.xml
5862e596ce675e77f30621a8b9b3412c *LH26_E6275_N13900.tif
7e9ef8618b5fff2890659618143a9676 *LH26_E6275_N13900.xml
adc5bebed8668aede32edc54326b19cb *LH26_E6275_N13925.tif
10956f27fa859dadfa62d099bf1ac579 *LH26_E6275_N13925.xml
28eb4475e6df000f070a32673bacf127 *LH26_E6275_N13950.tif
1f74b7eb7e9d4472cbeb275e0c53ce65 *LH26_E6275_N13950.xml
d61c8d3d7cdf3169d6abc40d9f656299 *LH26_E6275_N13975.tif
2b795a212aedc828f8f1e525d7099a4b *LH26_E6275_N13975.xml
931cfc7b280d1784f5f79275297f05fd *LH26_E6300_N13800.tif
af84d7d3a8171473a77b3d03f200f4e0 *LH26_E6300_N13825.tif
8e35088269af853d19c28282b774fe02 *LH26_E6300_N13825.xml
67886560c11e2a3ab9b44853a1e1dd3b *LH26_E6300_N13850.tif
2c90f5da9c123d822a9ce643f05300a7 *LH26_E6300_N13850.xml
9aeede5007a45c3662b6039441a5d644 *LH26_E6300_N13875.tif
87130fad21823ded9e674d68695453e3 *LH26_E6300_N13875.xml
3600b8723d31c442f696d3c7d8e1c9ce *LH26_E6300_N13900.tif
f68eee71bf2a51134956a3581b31a61a *LH26_E6300_N13900.xml
15b5cfc036fa7e53b0abf39f867203fa *LH26_E6300_N13925.tif
26c031c1ba2c4916e55e2c0ccdd254ed *LH26_E6300_N13925.xml
58b67f42be8241ef88322e4e6f464c0f *LH26_E6300_N13950.tif
685fa21cdf5f223f1c21abc1595375b5 *LH26_E6300_N13950.xml
11cae54cb4fbe34d8c449b27ce53d3d3 *LH26_E6300_N13975.tif
7fd7ae9f7b2ffbba5ec6a805edb9dfe9 *LH26_E6300_N13975.xml
bd2adcf5b6197119053c2016cfbf7261 *LH26_E6325_N13800.tif
a53cfd57a507fcc1b2d70db9473a6158 *LH26_E6325_N13800.xml
8468675261af8308203b6a48efc585bc *LH26_E6325_N13825.tif
db8cb067e8589f49e24ffdb5ed16206f *LH26_E6325_N13825.xml
fdaede88be251c02454d4734448aad35 *LH26_E6325_N13850.tif
1a952cf2a4b65a0bf460de3f4faf97f4 *LH26_E6325_N13850.xml
39dd3f9ed678ee57a08feb904d1604dd *LH26_E6325_N13875.tif
0edb6cf28edb6a39aa5014c6dc1d55f7 *LH26_E6325_N13875.xml
31668e0e90af8c6422001cf0dc5fff75 *LH26_E6325_N13900.tif
efcb8c37024254ead507ba74f5b2857c *LH26_E6325_N13900.xml
38ff718226c258ab99d46b97f244215b *LH26_E6325_N13925.tif
abf039092e9100ba1c17dfe225ab2207 *LH26_E6325_N13925.xml
d5e6d2dddfb377ad4d54d2a50764766e *LH26_E6325_N13950.tif
056d2068dd7f81de257b572d71975167 *LH26_E6325_N13950.xml
b0b43e3679209e2950877199ae91aabc *LH26_E6325_N13975.tif
c59a8bd16ebf168507dcde7e4c7d18b9 *LH26_E6325_N13975.xml
5a94a361a6d950d90b5221a36fca2c50 *LH26_E6350_N13825.tif
ad207a1805b61d93b844d181130b2eb7 *LH26_E6350_N13825.xml
8881d9f019c44a65c9ef266f0d3123a0 *LH26_E6350_N13850.tif
0cfa20acfc9cff4fa33baeeebe650812 *LH26_E6350_N13850.xml
4963f88596cc02158886bc5a93578f2a *LH26_E6350_N13875.tif
363bfc8a89406db9d9fcea140dad451a *LH26_E6350_N13875.xml
fc33071972b224fdc82e2f14ae644e7f *LH26_E6350_N13900.tif
046475d08d331da070b75dd054482463 *LH26_E6350_N13900.xml
099f2d45ba97da376d05af0a88696d6a *LH26_E6350_N13925.tif
294b122781478336a4eb9988dfc91765 *LH26_E6350_N13925.xml
7f436922ad145343bb355ebe86935d4e *LH26_E6350_N13950.tif
005243bb9053c98722a943e0522dfd6b *LH26_E6350_N13950.xml
4fa4ce22cde391a53334b6fa1815ab72 *LH26_E6350_N13975.tif
7a723ada877c661c6e4087443749626e *LH26_E6350_N13975.xml
814e4376a73d24fa892798a9bc0428fc *LH26_E6375_N13850.tif
2bf9251978956a62f74637141a1d76c5 *LH26_E6375_N13850.xml
0a26ab0e8914d8f5a20476b33d2b4ee8 *LH26_E6375_N13875.tif
df77913403bbee0d93ab3f2e464e02af *LH26_E6375_N13875.xml
b33c0a6287e0887d4b4d7b5fe8cb509c *LH26_E6375_N13900.tif
f88271de63fd8aa40ef012a6fe73635f *LH26_E6375_N13900.xml
a80e8c6fcc3743281fddd4c45679ae80 *LH26_E6400_N13875.tif
c6e7650efc738b439d8fe2daaad5fc36 *LH26_E6400_N13875.xml
```

## LH26\_tile\_index.csv

[Open the file](inputs/LH26_tile_index.csv) · CSV table, 3 KB

| tile\_id | block | ll\_easting\_ft | ll\_northing\_ft | ur\_easting\_ft | ur\_northing\_ft | pct\_in\_buffer |
|---|---|---|---|---|---|---|
| LH26\_E6200\_N13975 | 1 | 620000 | 1397500 | 622500 | 1400000 | 7.7 |
| LH26\_E6225\_N13975 | 1 | 622500 | 1397500 | 625000 | 1400000 | 60.6 |
| LH26\_E6250\_N13975 | 1 | 625000 | 1397500 | 627500 | 1400000 | 72.4 |
| LH26\_E6275\_N13975 | 1 | 627500 | 1397500 | 630000 | 1400000 | 64.3 |
| LH26\_E6200\_N13950 | 1 | 620000 | 1395000 | 622500 | 1397500 | 48.0 |
| LH26\_E6225\_N13950 | 1 | 622500 | 1395000 | 625000 | 1397500 | 100.0 |
| LH26\_E6250\_N13950 | 1 | 625000 | 1395000 | 627500 | 1397500 | 100.0 |
| LH26\_E6275\_N13950 | 1 | 627500 | 1395000 | 630000 | 1397500 | 100.0 |
| LH26\_E6200\_N13925 | 1 | 620000 | 1392500 | 622500 | 1395000 | 66.2 |
| LH26\_E6225\_N13925 | 1 | 622500 | 1392500 | 625000 | 1395000 | 100.0 |
| LH26\_E6250\_N13925 | 1 | 625000 | 1392500 | 627500 | 1395000 | 100.0 |
| LH26\_E6275\_N13925 | 1 | 627500 | 1392500 | 630000 | 1395000 | 100.0 |
| LH26\_E6200\_N13900 | 1 | 620000 | 1390000 | 622500 | 1392500 | 55.0 |
| LH26\_E6225\_N13900 | 1 | 622500 | 1390000 | 625000 | 1392500 | 100.0 |
| LH26\_E6250\_N13900 | 1 | 625000 | 1390000 | 627500 | 1392500 | 100.0 |
| LH26\_E6275\_N13900 | 1 | 627500 | 1390000 | 630000 | 1392500 | 100.0 |
| LH26\_E6300\_N13975 | 2 | 630000 | 1397500 | 632500 | 1400000 | 82.3 |
| LH26\_E6325\_N13975 | 2 | 632500 | 1397500 | 635000 | 1400000 | 69.7 |
| LH26\_E6350\_N13975 | 2 | 635000 | 1397500 | 637500 | 1400000 | 19.3 |
| LH26\_E6300\_N13950 | 2 | 630000 | 1395000 | 632500 | 1397500 | 100.0 |
| LH26\_E6325\_N13950 | 2 | 632500 | 1395000 | 635000 | 1397500 | 100.0 |
| LH26\_E6350\_N13950 | 2 | 635000 | 1395000 | 637500 | 1397500 | 74.3 |
| LH26\_E6300\_N13925 | 2 | 630000 | 1392500 | 632500 | 1395000 | 100.0 |
| LH26\_E6325\_N13925 | 2 | 632500 | 1392500 | 635000 | 1395000 | 100.0 |
| LH26\_E6350\_N13925 | 2 | 635000 | 1392500 | 637500 | 1395000 | 79.6 |
| LH26\_E6300\_N13900 | 2 | 630000 | 1390000 | 632500 | 1392500 | 100.0 |
| LH26\_E6325\_N13900 | 2 | 632500 | 1390000 | 635000 | 1392500 | 100.0 |
| LH26\_E6350\_N13900 | 2 | 635000 | 1390000 | 637500 | 1392500 | 94.4 |
| LH26\_E6375\_N13900 | 2 | 637500 | 1390000 | 640000 | 1392500 | 17.2 |
| LH26\_E6200\_N13875 | 3 | 620000 | 1387500 | 622500 | 1390000 | 8.7 |
| LH26\_E6225\_N13875 | 3 | 622500 | 1387500 | 625000 | 1390000 | 98.9 |
| LH26\_E6250\_N13875 | 3 | 625000 | 1387500 | 627500 | 1390000 | 100.0 |
| LH26\_E6275\_N13875 | 3 | 627500 | 1387500 | 630000 | 1390000 | 100.0 |
| LH26\_E6225\_N13850 | 3 | 622500 | 1385000 | 625000 | 1387500 | 51.9 |
| LH26\_E6250\_N13850 | 3 | 625000 | 1385000 | 627500 | 1387500 | 96.2 |
| LH26\_E6275\_N13850 | 3 | 627500 | 1385000 | 630000 | 1387500 | 100.0 |
| LH26\_E6250\_N13825 | 3 | 625000 | 1382500 | 627500 | 1385000 | 32.8 |
| LH26\_E6275\_N13825 | 3 | 627500 | 1382500 | 630000 | 1385000 | 99.8 |
| LH26\_E6275\_N13800 | 3 | 627500 | 1380000 | 630000 | 1382500 | 33.8 |
| LH26\_E6300\_N13875 | 4 | 630000 | 1387500 | 632500 | 1390000 | 100.0 |
| LH26\_E6325\_N13875 | 4 | 632500 | 1387500 | 635000 | 1390000 | 100.0 |
| LH26\_E6350\_N13875 | 4 | 635000 | 1387500 | 637500 | 1390000 | 100.0 |
| LH26\_E6375\_N13875 | 4 | 637500 | 1387500 | 640000 | 1390000 | 58.5 |
| LH26\_E6300\_N13850 | 4 | 630000 | 1385000 | 632500 | 1387500 | 100.0 |
| LH26\_E6325\_N13850 | 4 | 632500 | 1385000 | 635000 | 1387500 | 100.0 |
| LH26\_E6350\_N13850 | 4 | 635000 | 1385000 | 637500 | 1387500 | 98.9 |
| LH26\_E6375\_N13850 | 4 | 637500 | 1385000 | 640000 | 1387500 | 35.6 |
| LH26\_E6300\_N13825 | 4 | 630000 | 1382500 | 632500 | 1385000 | 100.0 |
| LH26\_E6325\_N13825 | 4 | 632500 | 1382500 | 635000 | 1385000 | 97.2 |
| LH26\_E6350\_N13825 | 4 | 635000 | 1382500 | 637500 | 1385000 | 20.5 |
| LH26\_E6300\_N13800 | 4 | 630000 | 1380000 | 632500 | 1382500 | 64.9 |
| LH26\_E6325\_N13800 | 4 | 632500 | 1380000 | 635000 | 1382500 | 30.7 |

## PAS\_transmittal\_2026-07-07.pdf

[Open the file](inputs/PAS_transmittal_2026-07-07.pdf) · PDF, 3 KB

```
PENINSULA AERIAL SURVEY, INC.
Hangar 6, 4180 Airfield Service Road, Lakeland, FL 33811    863-555-0142
TRANSMITTAL T-2026-061
7 July 2026
Jean Drummond
Cypress Fork Mitigation Group
Orlando, FL
Re: Long Hammock Mitigation Bank, 2026 imagery. Agreement CF-2026-014, Milestone 3
Jean,
Enclosed is drive PAS-0388 with the Long Hammock tiles: 52 GeoTIFFs with XML sidecars and the
MD5 manifest (LH26_manifest.md5).
Block
Tiles
Date flown
Camera
1
16
6 May 2026
UCE-M3 sn 1178
2
13
7 May 2026
UCE-M3 sn 1178
3
10
12 May 2026
UCE-M3 sn 1178
4
13
3 June 2026 (reflight)
UCE-M3 sn 0946
Block 4 was first flown on 13 May and came out hazy. We reflew it on 3 June under your email approval
of 29 May. Our main camera was in for service that week, so the reflight used our second camera body.
Block 4 was adjusted on its own and joined to the other blocks afterward.
Our aerotriangulation residuals are under one pixel in all four blocks. The AT report will follow with the
final invoice.
Please keep the drive until you have finished your inspection. If anything needs attention, send me a list
by tile name and we will turn it around.
Jerry Price
Production Manager
jprice@peninsulaaerial.com
```
