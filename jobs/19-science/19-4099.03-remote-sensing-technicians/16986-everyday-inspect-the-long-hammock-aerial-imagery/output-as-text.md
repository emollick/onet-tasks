# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LH26\_correction\_list\_Peninsula.docx

[Open the file](output/LH26_correction_list_Peninsula.docx) · Word document, 39 KB

Long Hammock Mitigation Bank, 2026 imagery. Agreement CF-2026-014, Milestone 3

| **Date**           | July 16, 2026                                                                  |
|--------------------|--------------------------------------------------------------------------------|
| **To**             | Jerry Price, Production Manager, Peninsula Aerial Survey, Inc.                 |
| **From**           | Jean Drummond, Monitoring Program Manager, Cypress Fork Mitigation Group       |
| **Delivery**       | Transmittal T-2026-061, drive PAS-0388, received July 8, 2026                  |
| **Redelivery due** | **Thursday, July 30, 2026** (10 business days from this notice, Exhibit B 7.3) |

Jerry,

We checked the delivery against Exhibit B. We are returning 25 of the 52 scheduled tiles: all 13 in Block 4 and 12 in Blocks 1 to 3. **Please send 24 TIFs, 3 XML sidecars and a new manifest by July 30.** The numbers in parentheses are Exhibit B sections.

#### 1. Block 4: all 13 tiles

| LH26_E6300_N13875 | LH26_E6325_N13875 | LH26_E6350_N13875 | LH26_E6375_N13875 |
|-------------------|-------------------|-------------------|-------------------|
| LH26_E6300_N13850 | LH26_E6325_N13850 | LH26_E6350_N13850 | LH26_E6375_N13850 |
| LH26_E6300_N13825 | LH26_E6325_N13825 | LH26_E6350_N13825 | LH26_E6300_N13800 |
| LH26_E6325_N13800 |                   |                   |                   |

**What is wrong.** The block is shifted east. At our 7 checkpoints the mean error in x (image minus survey) is +0.97 ft, and the limit is 0.50 ft either way (4.3). Every point is off in the same direction, from +0.59 to +1.44 ft. The mean error in y is -0.14 ft, which passes. Blocks 1 to 3 are within 0.07 ft on average. Your transmittal says Block 4 was adjusted on its own and joined afterward, so that is the first place to look.

**What to send.** All 13 TIFs, re-rectified. Two of these tiles also need the following:

| **Tile**          | **What else is wrong**                                                                               | **What to send**                                                                                                              |
|-------------------|------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| LH26_E6375_N13875 | Coverage gap. Valid pixels are 47.36% of the tile, but 58.5% of it is inside the project area (3.6). | In the new TIF, fill the gap so the whole project area is covered. If the June 3 flight did not cover it, tell us right away. |
| LH26_E6300_N13800 | No XML sidecar on the drive or in the manifest (3.8, 6.1).                                           | The XML sidecar, along with the new TIF.                                                                                      |

#### 2. Blocks 1 to 3: 12 tiles

[TABLE]

#### 3. Extra tile on the drive

LH26_E6400_N13875 (TIF and XML) is not on the tile index, so it is not part of the delivery and is not paid for (1.3). It is also why the drive held 52 TIFs with a scheduled tile missing. Do not resend it, and leave it off the new manifest.

#### 4. Redelivery

Send the files on an external drive, with a new MD5 manifest listing every TIF and XML on it (6.1, 6.2). Keep the index tile names. If a correction changes anything in a tile’s sidecar, send that sidecar again too. We will inspect the new files against all of Exhibit B.

Our visual review (Section 5) is recorded separately. If it returns more tiles, we will send you a separate notice by July 22. More than 10 percent of the tiles are returned, so payment of Milestone 3 is held until the redelivered tiles pass inspection (7.5).

Jean Drummond  
Monitoring Program Manager, Cypress Fork Mitigation Group  
jdrummond@cypressforkmitigation.com

## LH26\_IR-1\_imagery\_inspection.xlsx

[Open the file](output/LH26_IR-1_imagery_inspection.xlsx) · Excel workbook, 19 KB

**Sheet: Summary**

| IMAGERY DELIVERY INSPECTION |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cypress Fork Mitigation Group     Form IR-1, rev. 3/2025 |   |   |   |   |   |   |   |
| Delivery |   |   |   |   |   |   |   |
| Project no. and site | 26-117, Long Hammock Mitigation Bank, Osceola County, Florida |   |   |   |   |   |   |
| Agreement and milestone | CF-2026-014, Milestone 3 (Imagery Delivery) |   |   |   |   |   |   |
| Contractor | Peninsula Aerial Survey, Inc., Lakeland, FL |   |   |   |   |   |   |
| Transmittal no. and drive | T-2026-061 (July 7, 2026), drive PAS-0388 |   |   |   |   |   |   |
| Date received | July 8, 2026 |   |   |   |   |   |   |
| Inspected by | Sanjay Martinez |   |   |   |   |   |   |
| Inspection date | July 13, 2026 |   |   |   |   |   |   |
| Notice to contractor due by | July 22, 2026 (10 business days from receipt, 7.1). Planned for July 16; redelivery is then due July 30, 2026 (7.3). |   |   |   |   |   |   |
| Tile count |   |   |   |   |   |   |   |
| Status | All blocks | Block 1 | Block 2 | Block 3 | Block 4 |   |   |
| Scheduled | 52 | 16 | 13 | 10 | 13 |   |   |
| ACCEPT | 26 | 12 | 8 | 6 | 0 |   |   |
| RETURN | 25 | 4 | 4 | 4 | 13 |   |   |
| RELOAD | 1 | 0 | 1 | 0 | 0 |   |   |
| Returned, % of scheduled | 0.4808 | 0.25 | 0.3077 | 0.4 | 1 |   |   |
| Horizontal accuracy (ft) |   |   |   |   |   |   |   |
| Measure | Project | Block 1 | Block 2 | Block 3 | Block 4 | Limit | Pass / fail |
| Checkpoints used | 28 | 8 | 7 | 6 | 7 | 20 total, 5 per block | Pass |
| Mean error x | 0.2568 | 0.0692 | -0.0507 | 0.0322 | 0.9713 | ±0.50 each block | Fail |
| Mean error y | -0.0566 | -0.0491 | -0.0241 | -0.0085 | -0.139 | ±0.50 each block | Pass |
| RMSE x | 0.5894 | 0.3677 | 0.3615 | 0.2895 | 1.0162 | 1.00 project | Pass |
| RMSE y | 0.3563 | 0.3445 | 0.3319 | 0.3748 | 0.3764 | 1.00 project | Pass |
| RMSE r | 0.6888 | 0.5039 | 0.4908 | 0.4736 | 1.0836 | No limit | n/a |
| NSSDA 95% | 1.1921 | 0.8721 | 0.8494 | 0.8197 | 1.8756 | 2.45 project | Pass |
| Result |   |   |   |   |   |   |   |
| Delivery result | Accepted in part: 26 tiles ACCEPT, 25 RETURN, 1 RELOAD. Project accuracy passes 4.2. Block 4 fails 4.3 (mean error in x +0.97 ft), so all 13 of its tiles are returned. |   |   |   |   |   |   |
| Milestone 3 payment (release / hold) | HOLD. 25 of 52 tiles returned (48.1%), over the 10% limit (7.5). Hold until the redelivered tiles pass inspection. |   |   |   |   |   |   |
| Reload from drive (our copy) | LH26\_E6325\_N13925.tif. The copy on the server is cut off (100,663,296 of 164,015,243 bytes), although the log says COPIED. Recopy from drive PAS-0388 and check MD5 38ff718226c258ab99d46b97f244215b. Not counted as returned (7.4). |   |   |   |   |   |   |
| Notes | 1. ACCEPT means the tile passes Sections 2, 3, 4 and 6. Section 5 is on Form IR-2; a tile that fails there is returned too.<br>2. The checks use the checksums in the load log and manifest and the header, statistics and sidecar values in the server inventory. Clipping is 0.17% at most in any band … |   |   |   |   |   |   |
| Visual review (Section 5) is recorded separately on Form IR-2. |   |   |   |   |   |   |   |

**Sheet: Tile log**

| Tile log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per scheduled tile. Mark each check OK or X, or NC if it could not be checked. Status: ACCEPT, RETURN (contractor to correct) or RELOAD (our copy to be redone). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tile | Block | On drive | Drive = manifest | Server = drive | Opens / format (3.1, 3.2) | CRS (3.3) | Corners (3.4) | Bands (3.5) | Coverage (3.6) | Clipping (3.7) | Sidecar (3.8) | Flight date / sun (2.1, 2.2) | Block accuracy (4.3) | Status | What is wrong |
| LH26\_E6200\_N13975 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6225\_N13975 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6250\_N13975 | 1 | OK | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | OK | RETURN | Georeferenced as PixelIsPoint, not PixelIsArea. Upper-left corner reads 624,999.75 / 1,400,000.25, half a pixel (0.25 ft) off the index in x and y (3.4). |
| LH26\_E6275\_N13975 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6200\_N13950 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6225\_N13950 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6250\_N13950 | 1 | OK | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | OK | RETURN | Georeferenced as PixelIsPoint, not PixelIsArea. Upper-left corner reads 624,999.75 / 1,397,500.25, half a pixel (0.25 ft) off the index in x and y (3.4). |
| LH26\_E6275\_N13950 | 1 | OK | OK | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | RETURN | No near infrared. Band 4 has the same min, max, mean and std dev as band 1 (1134 / 32009 / 8300.0 / 2502.3), so it is a copy of red (3.5). |
| LH26\_E6200\_N13925 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6225\_N13925 | 1 | OK | X | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | RETURN | TIF on the drive does not match the manifest: drive aaf73c8e492babf730ce850d2ab4e220, manifest 2097751168440c80dc89dd35b54ec5e0 (6.2). Our copy matches the drive. |
| LH26\_E6250\_N13925 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6275\_N13925 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6200\_N13900 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6225\_N13900 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6250\_N13900 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6275\_N13900 | 1 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6300\_N13975 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | NC | OK | RETURN | Sidecar only. XML gives acquisition date 2025-05-07; the transmittal gives May 7, 2026 for Block 2 (3.8). Flight date cannot be confirmed until the XML is corrected. The TIF passes. |
| LH26\_E6325\_N13975 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6350\_N13975 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6300\_N13950 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6325\_N13950 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6350\_N13950 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6300\_N13925 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6325\_N13925 | 2 | OK | OK | X | X | OK | OK | NC | NC | NC | OK | OK | OK | RELOAD | OUR COPY. Server file is cut off at 100,663,296 of 164,015,243 bytes and fails to read. The drive file matches the manifest. Reload, then run the checks marked NC before anyone uses it. |
| LH26\_E6350\_N13925 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6300\_N13900 | 2 | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | OK | OK | RETURN | Header CRS is EPSG:2236, NAD83, not EPSG:6438, NAD83(2011) (3.3). CP-14 fits within 0.33 ft, so the coordinates look right and the label wrong. |
| LH26\_E6325\_N13900 | 2 | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | OK | OK | RETURN | Header CRS is EPSG:2236, NAD83, not EPSG:6438, NAD83(2011) (3.3). CP-15 fits within 0.05 ft, so the coordinates look right and the label wrong. |
| LH26\_E6350\_N13900 | 2 | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | OK | OK | RETURN | Header CRS is EPSG:2236, NAD83, not EPSG:6438, NAD83(2011) (3.3). No checkpoint falls in this tile. |
| LH26\_E6375\_N13900 | 2 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6200\_N13875 | 3 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6225\_N13875 | 3 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6250\_N13875 | 3 | OK | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | OK | RETURN | Placed one tile too far east: header upper-left is E 627,500, should be E 625,000. Exchanged with E6275\_N13875 (3.4). Either the names or the positions are wrong; the contractor has to say which. |
| LH26\_E6275\_N13875 | 3 | OK | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | OK | RETURN | Placed one tile too far west: header upper-left is E 625,000, should be E 627,500. Exchanged with E6250\_N13875 (3.4). Either the names or the positions are wrong; the contractor has to say which. |
| LH26\_E6225\_N13850 | 3 | X | NC | NC | NC | NC | NC | NC | NC | NC | NC | NC | NC | RETURN | Not delivered. No TIF or XML on the drive or in the manifest (1.2, 6.1). |
| LH26\_E6250\_N13850 | 3 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6275\_N13850 | 3 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6250\_N13825 | 3 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6275\_N13825 | 3 | OK | OK | OK | OK | OK | OK | X | OK | OK | OK | OK | OK | RETURN | Bands are in the order blue, green, red, NIR. The header says so and the band means agree (3.5). |
| LH26\_E6275\_N13800 | 3 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | ACCEPT |   |
| LH26\_E6300\_N13875 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6325\_N13875 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6350\_N13875 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6375\_N13875 | 4 | OK | OK | OK | OK | OK | OK | OK | X | OK | OK | OK | X | RETURN | Coverage gap: 47.36% valid pixels, and 58.5% of the tile is inside the project area (3.6). Also: Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6300\_N13850 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6325\_N13850 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6350\_N13850 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6375\_N13850 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6300\_N13825 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6325\_N13825 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6350\_N13825 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6300\_N13800 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | NC | X | RETURN | No XML sidecar on the drive or in the manifest (3.8, 6.1), so sun elevation cannot be checked. Also: Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |
| LH26\_E6325\_N13800 | 4 | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | X | RETURN | Block 4 mean error in x is +0.97 ft (limit 0.50), so the whole block is returned for re-rectification (4.3). |

**Sheet: Checkpoints**

| Checkpoint test |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Error = image minus survey, US survey ft |   |   |   |   |   |   |   |   |   |   |   |
| Point | Block | Tile | Survey X | Survey Y | Image X | Image Y | Error x | Error y | Error r | Used (Y / N) | Reason if not used |
| CP-01 | 1 | LH26\_E6225\_N13975 | 624409 | 1,398,557.66 | 624409 | 1,398,557.29 | -0.081 | -0.373 | 0.3817 | Y |   |
| CP-02 | 1 | LH26\_E6275\_N13975 | 629898 | 1,397,737.91 | 629899 | 1,397,738.06 | 0.656 | 0.152 | 0.6734 | Y |   |
| CP-03 | 1 | LH26\_E6225\_N13950 | 622964 | 1,395,270.78 | 622964 | 1,395,270.45 | 0.045 | -0.335 | 0.338 | Y |   |
| CP-04 | 1 | LH26\_E6250\_N13925 | 626007 | 1,394,573.60 | 626006 | 1,394,573.78 | -0.463 | 0.184 | 0.4982 | Y |   |
| CP-05 | 1 | LH26\_E6275\_N13925 | 628869 | 1,393,600.59 | 628869 | 1393600 | -0.06 | -0.587 | 0.5901 | Y |   |
| CP-06 | 1 | LH26\_E6200\_N13900 | 622247 | 1,391,894.45 | 622247 | 1,391,894.32 | 0.016 | -0.13 | 0.131 | Y |   |
| CP-07 | 1 | LH26\_E6250\_N13900 | 625089 | 1,391,465.91 | 625090 | 1,391,466.39 | 0.625 | 0.485 | 0.7911 | Y |   |
| CP-08 | 1 | LH26\_E6275\_N13900 | 627603 | 1,390,395.88 | 627602 | 1,390,396.09 | -0.184 | 0.211 | 0.28 | Y |   |
| CP-09 | 2 | LH26\_E6325\_N13975 | 633768 | 1,398,619.53 | 633767 | 1,398,619.62 | -0.488 | 0.087 | 0.4957 | Y |   |
| CP-10 | 2 | LH26\_E6300\_N13950 | 631964 | 1,396,356.40 | 631964 | 1,396,356.91 | 0.314 | 0.515 | 0.6032 | Y |   |
| CP-11 | 2 | LH26\_E6325\_N13950 | 634668 | 1,396,025.63 | 634673 | 1,396,021.51 | 5.372 | -4.116 | 6.7676 | N | Panel was dragged off the nail. Found at panel pickup 5/8, the day after Block 2 was flown (5/7). The image shows the moved panel, not the surveyed nail. |
| CP-12 | 2 | LH26\_E6300\_N13925 | 630102 | 1,394,236.91 | 630102 | 1,394,236.57 | 0.274 | -0.339 | 0.4359 | Y |   |
| CP-13 | 2 | LH26\_E6350\_N13925 | 635833 | 1,393,061.44 | 635833 | 1,393,061.35 | 0.002 | -0.086 | 0.086 | Y |   |
| CP-14 | 2 | LH26\_E6300\_N13900 | 631059 | 1,390,899.25 | 631060 | 1,390,899.50 | 0.204 | 0.253 | 0.325 | Y |   |
| CP-15 | 2 | LH26\_E6325\_N13900 | 634709 | 1,390,219.48 | 634709 | 1,390,219.44 | 0.018 | -0.042 | 0.0457 | Y |   |
| CP-16 | 2 | LH26\_E6375\_N13900 | 637744 | 1,390,199.05 | 637743 | 1,390,198.49 | -0.679 | -0.557 | 0.8782 | Y |   |
| CP-17 | 3 | LH26\_E6225\_N13875 | 623245 | 1,387,675.29 | 623245 | 1,387,675.28 | 0.151 | -0.007 | 0.1512 | Y |   |
| CP-18 | 3 | LH26\_E6225\_N13875 | 623716 | 1,389,400.04 | 623716 | 1,389,400.15 | 0.18 | 0.112 | 0.212 | Y |   |
| CP-19 | 3 | LH26\_E6250\_N13850 | 625172 | 1,387,195.98 | 625172 | 1,387,196.71 | -0.075 | 0.733 | 0.7368 | Y |   |
| CP-20 | 3 | LH26\_E6250\_N13850 | 626552 | 1,385,944.43 | 626553 | 1,385,944.10 | 0.459 | -0.327 | 0.5636 | Y |   |
| CP-21 | 3 | LH26\_E6275\_N13850 | 628622 | 1,385,202.28 |   |   |   |   |   | N | Not picked. Corner is in oak shadow in the image. |
| CP-22 | 3 | LH26\_E6275\_N13850 | 629660 | 1,386,765.83 | 629660 | 1,386,765.43 | -0.043 | -0.4 | 0.4023 | Y |   |
| CP-23 | 3 | LH26\_E6275\_N13800 | 629851 | 1,381,515.08 | 629851 | 1,381,514.92 | -0.479 | -0.162 | 0.5057 | Y |   |
| CP-24 | 4 | LH26\_E6300\_N13875 | 630792 | 1,387,665.32 | 630793 | 1,387,665.36 | 0.697 | 0.043 | 0.6983 | Y |   |
| CP-25 | 4 | LH26\_E6325\_N13875 | 634567 | 1,389,490.48 | 634568 | 1,389,490.37 | 1.29 | -0.112 | 1.2949 | Y |   |
| CP-26 | 4 | LH26\_E6350\_N13875 | 636807 | 1,388,089.71 | 636809 | 1,388,089.30 | 1.44 | -0.406 | 1.4961 | Y |   |
| CP-27 | 4 | LH26\_E6300\_N13850 | 631927 | 1,385,305.10 | 631928 | 1,385,305.57 | 1.067 | 0.473 | 1.1671 | Y |   |
| CP-28 | 4 | LH26\_E6325\_N13850 | 634499 | 1,386,782.71 | 634500 | 1,386,782.11 | 0.698 | -0.597 | 0.9185 | Y |   |
| CP-29 | 4 | LH26\_E6300\_N13825 | 631211 | 1,382,683.69 | 631212 | 1,382,683.79 | 0.594 | 0.098 | 0.602 | Y |   |
| CP-30 | 4 | LH26\_E6325\_N13825 | 634258 | 1,384,036.37 | 634259 | 1,384,035.90 | 1.013 | -0.472 | 1.1176 | Y |   |
