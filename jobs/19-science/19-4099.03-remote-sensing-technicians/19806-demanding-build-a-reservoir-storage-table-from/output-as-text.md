# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## lake\_masks/StottsFork\_lake\_mask\_20190220.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20190220.tif) · picture, 2 KB

Picture, 320 x 300 pixels (2 KB).

## lake\_masks/StottsFork\_lake\_mask\_20200922.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20200922.tif) · picture, 1 KB

Picture, 320 x 300 pixels (1 KB).

## lake\_masks/StottsFork\_lake\_mask\_20201007.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20201007.tif) · picture, 1 KB

Picture, 320 x 300 pixels (1 KB).

## lake\_masks/StottsFork\_lake\_mask\_20201216.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20201216.tif) · picture, 1 KB

Picture, 320 x 300 pixels (1 KB).

## lake\_masks/StottsFork\_lake\_mask\_20210520.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20210520.tif) · picture, 2 KB

Picture, 320 x 300 pixels (2 KB).

## lake\_masks/StottsFork\_lake\_mask\_20230420.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20230420.tif) · picture, 2 KB

Picture, 320 x 300 pixels (2 KB).

## lake\_masks/StottsFork\_lake\_mask\_20241120.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20241120.tif) · picture, 1 KB

Picture, 320 x 300 pixels (1 KB).

## lake\_masks/StottsFork\_lake\_mask\_20250404.tif

[Open the file](output/lake_masks/StottsFork_lake_mask_20250404.tif) · picture, 2 KB

Picture, 320 x 300 pixels (2 KB).

## StottsFork\_delivery\_note\_Munoz.docx

[Open the file](output/StottsFork_delivery_note_Munoz.docx) · Word document, 143 KB

**To:** Alice Munoz, Stotts Fork Water Authority  
**From:** Crossroads Hydrographic Survey, LLC  
**Date:** September 10, 2026  
**Re:** Data request 2026-11. Table and eight lake masks delivered with this note

#### The drawdown volume

Taking the pool from El. 742.0 to El. 731.0 removes **about 4,400 acre-feet** from the lake. We are about 90 percent sure the true figure is within 150 acre-feet of that, so between 4,250 and 4,550. About the same amount comes back into service on the refill. Inflow during the drawdown is extra, and the outlet has to pass that too.

The 1968 table gives about 4,980 acre-feet between the same two elevations, which is 13 percent more.

#### Before you load the table

1.  **Start storage at 1,906 acre-feet at El. 730.0, not the 1968 figure of 2,290.** A boat crew sounded the pool in October 2020 and found 1,645 acre-feet below El. 728.86. We built up from that.

2.  **Load elevation against storage, not elevation against area.** An area curve would start from zero at El. 730 and lose the 1,906 acre-feet below it. It would also blur the two places where the area jumps: El. 732.6, where the dredged flat goes under, and El. 737.8, where the east cove joins.

3.  **The table is in NAVD88; the gage and the dam drawings are not.** Pool elevation in NAVD88 is SFR-1 gage height plus 699.62. Take 0.38 ft off any elevation from the drawings, and check that your gate and spillway ratings have had this done.

4.  **Gage readings from October 2018 to October 1, 2021 are 0.21 ft too high.** Subtract it if you use them. Your April 2025 flood is not affected.

5.  **SFR-1 will not see the 2027 hold.** Its intake is at El. 731.62, so it goes flat just above your target of 731.0. In 2020 it read 32.02 for two months while the lake was up to 2.8 ft lower. Plan on tape readings from RM-2 (El. 746.75 NAVD88).

6.  **The east cove stops draining at El. 737.82.** The pipes under CR 550 W hold back about 33 acres of water below that level. It will not reach the outlet, so we left it out of the table at those elevations.

7.  **The April 2025 flood goes above this table.** It peaked at El. 744.78, so the top 0.8 ft depends on your lidar. Compare the lidar area at El. 744.0 with our 658 acres before you join them.

#### How well each part is known

(picture: Lake area against pool elevation: new table, 1968 table and the eight images used)

We traced the shoreline on satellite images taken at known pool levels. Each dot is one image. Between dots the area is filled in with a smooth curve. Every row in the workbook says which kind it is and how far off it could be.

| **Elevation**  | **What it rests on**                                                                                          | **Area could be off by** |
|----------------|---------------------------------------------------------------------------------------------------------------|--------------------------|
| 730.0 to 733.0 | **Weakest part, and it includes your hold level.** No image between El. 729.1 and 733.4. Last seen in 2020.   | 12 to 16 acres           |
| 733.5 to 737.5 | Three images, one of them partly under cloud. Below El. 737.4 the lake was last seen in 2020.                 | 9 to 13 acres            |
| 738.0 to 741.0 | No clear image. Lotus hides the shore in every summer image at these levels. What can be seen fits the table. | 12 to 22 acres           |
| 741.5 to 744.0 | Four images. The top two were taken in floods, with water standing among the trees.                           | 11 to 15 acres           |

Total storage could be off by about 100 acre-feet at El. 730 and 200 at El. 742. Most of that error is shared by every row, which is why the drawdown volume is known better than the totals.

#### What we decided without asking you

- **Dredging.** The low-pool images are from 2020, before the 2022–23 work. We replaced the dredged area and the new bench with the finished grades in the completion record. The bench is dry below El. 743.12.

- **Images.** We used eight of the twelve. The four with lotus served only as a check. We kept the cloudy December 2020 image because nothing else shows the lake near El. 733, and filled in the 69 acres of lake under the cloud from the images above and below it.

- **Silt.** We made no allowance for silt since 2020. The long-term rate looks like roughly 20 acre-feet a year, so the lake may hold about 100 acre-feet less than the table says. The ranges above allow for that.

- **Masks.** They show the lake on the image date, without the dredging correction. The cove is coded 0 (not lake) when it is cut off.

If someone reads the tape on days when the sky is clear during the 2027 drawdown, the images from those days would tighten the part of the table below El. 737.

## StottsFork\_elevation\_area\_storage.xlsx

[Open the file](output/StottsFork_elevation_area_storage.xlsx) · Excel workbook, 150 KB

**Sheet: Table**

| Stotts Fork Reservoir: elevation, area and storage |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Elevations in feet NAVD88. Lake as it is in September 2026. Storage is total storage in the pool, zero at the bottom of the lake. |   |   |   |   |   |   |   |
| Data request 2026-11. "Could be off by" is the range we are about 90 percent sure of. Load elevation against storage. |   |   |   |   |   |   |   |
| Elevation (ft NAVD88) | Area (acres) | Storage (acre-feet) | Support | What the row rests on | Area could be off by (± acres) | Storage could be off by (± ac-ft) | SFR-1 gage height (ft) |
| 730 | 236 | 1906 | Between images | Between Oct 7, 2020 (El. 729.11) and Dec 16, 2020 (El. 733.40). | 12 | 100 | no reading |
| 730.5 | 243 | 2025 | Between images | Between Oct 7, 2020 (El. 729.11) and Dec 16, 2020 (El. 733.40). | 15 | 100 | no reading |
| 731 | 250 | 2149 | Between images | Between Oct 7, 2020 (El. 729.11) and Dec 16, 2020 (El. 733.40). | 16 | 110 | no reading |
| 731.5 | 257 | 2275 | Between images | Between Oct 7, 2020 (El. 729.11) and Dec 16, 2020 (El. 733.40). | 16 | 110 | no reading |
| 732 | 265 | 2406 | Between images | Between Oct 7, 2020 (El. 729.11) and Dec 16, 2020 (El. 733.40). | 15 | 110 | 32.38 |
| 732.5 | 273 | 2541 | Between images | Between Oct 7, 2020 (El. 729.11) and Dec 16, 2020 (El. 733.40). Sits 0.1 ft below the dredged floor. If that floor is a touch lower than reported, area here is up to 36 acres larger. | 15 | 120 | 32.88 |
| 733 | 317 | 2693 | Between images | Between Oct 7, 2020 (El. 729.11) and Dec 16, 2020 (El. 733.40). Dredged area has just flooded (El. 732.62), which adds 36 acres. | 12 | 120 | 33.38 |
| 733.5 | 325 | 2853 | Image | Dec 16, 2020 image, pool El. 733.40. 69 acres under cloud filled from the higher and lower images. Dredged area and bench corrected to today. | 11 | 130 | 33.88 |
| 734 | 334 | 3018 | Between images | Between Dec 16, 2020 (El. 733.40) and Sep 22, 2020 (El. 736.20). | 12 | 130 | 34.38 |
| 734.5 | 343 | 3187 | Between images | Between Dec 16, 2020 (El. 733.40) and Sep 22, 2020 (El. 736.20). | 13 | 140 | 34.88 |
| 735 | 353 | 3361 | Between images | Between Dec 16, 2020 (El. 733.40) and Sep 22, 2020 (El. 736.20). | 12 | 140 | 35.38 |
| 735.5 | 362 | 3540 | Between images | Between Dec 16, 2020 (El. 733.40) and Sep 22, 2020 (El. 736.20). | 11 | 150 | 35.88 |
| 736 | 371 | 3723 | Image | Sep 22, 2020 image, pool El. 736.20. Dredged area and bench corrected to today. | 9 | 150 | 36.38 |
| 736.5 | 380 | 3911 | Between images | Between Sep 22, 2020 (El. 736.20) and Nov 20, 2024 (El. 737.39). | 9 | 150 | 36.88 |
| 737 | 388 | 4103 | Between images | Between Sep 22, 2020 (El. 736.20) and Nov 20, 2024 (El. 737.39). | 9 | 160 | 37.38 |
| 737.5 | 397 | 4299 | Image | Nov 20, 2024 image, pool El. 737.39. | 9 | 160 | 37.88 |
| 738 | 443 | 4506 | Between images | Between Nov 20, 2024 (El. 737.39) and Apr 20, 2023 (El. 741.28). Lotus hides the shore in images at these levels. East cove has just joined the lake (El. 737.82), which adds 33 acres. | 14 | 160 | 38.38 |
| 738.5 | 460 | 4732 | Between images | Between Nov 20, 2024 (El. 737.39) and Apr 20, 2023 (El. 741.28). Lotus hides the shore in images at these levels. | 19 | 170 | 38.88 |
| 739 | 478 | 4967 | Between images | Between Nov 20, 2024 (El. 737.39) and Apr 20, 2023 (El. 741.28). Lotus hides the shore in images at these levels. | 21 | 170 | 39.38 |
| 739.5 | 496 | 5211 | Between images | Between Nov 20, 2024 (El. 737.39) and Apr 20, 2023 (El. 741.28). Lotus hides the shore in images at these levels. | 22 | 180 | 39.88 |
| 740 | 514 | 5463 | Between images | Between Nov 20, 2024 (El. 737.39) and Apr 20, 2023 (El. 741.28). Lotus hides the shore in images at these levels. | 20 | 180 | 40.38 |
| 740.5 | 531 | 5725 | Between images | Between Nov 20, 2024 (El. 737.39) and Apr 20, 2023 (El. 741.28). Lotus hides the shore in images at these levels. | 17 | 190 | 40.88 |
| 741 | 547 | 5994 | Between images | Between Nov 20, 2024 (El. 737.39) and Apr 20, 2023 (El. 741.28). Lotus hides the shore in images at these levels. | 12 | 190 | 41.38 |
| 741.5 | 560 | 6271 | Image | Apr 20, 2023 image, pool El. 741.28. | 11 | 200 | 41.88 |
| 742 | 572 | 6554 | Image | May 20, 2021 image, pool El. 742.00. Dredged area and bench corrected to today. | 13 | 200 | 42.38 |
| 742.5 | 589 | 6844 | Between images | Between May 20, 2021 (El. 742.00) and Apr 4, 2025 (El. 743.55). | 15 | 200 | 42.88 |
| 743 | 609 | 7144 | Between images | Between May 20, 2021 (El. 742.00) and Apr 4, 2025 (El. 743.55). | 15 | 210 | 43.38 |
| 743.5 | 638 | 7456 | Image | Apr 4, 2025 image, pool El. 743.55. 24 acres under cloud filled in. Bench is under water. | 14 | 210 | 43.88 |
| 744 | 658 | 7781 | Between images | Between Apr 4, 2025 (El. 743.55) and Feb 20, 2019 (El. 744.45). | 13 | 220 | 44.38 |
| Out of the lake from El. 742.0 to El. 731.0 (ac-ft) |   | 4405 |   | Could be off by about ±150 ac-ft. This is tighter than either storage figure because most of the storage error is the same in both rows and cancels. |   |   |   |
| Shaded rows have an image within 0.25 ft of that elevation. The main lake below El. 737.4 was last seen in 2020. |   |   |   |   |   |   |   |

**Sheet: Images**

| The twelve Sentinel-2 images |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pool elevation is at the time of the image (about 11:45 Eastern Standard Time, the gage clock). Areas are as mapped on the date unless the column says today. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Date | Time (EST) | Pool level taken from | Gage height as recorded (ft) | Gage correction (ft) | Pool elevation (ft NGVD29) | Pool elevation (ft NAVD88) | Lake water seen (ac) | Hidden, could not tell (ac) | Lake area mapped, hidden parts filled (ac) | Same level, lake as it is today (ac) | East cove cut off, not counted (ac) | Used? | Why | Mask file |
| 1 | 2019-02-20 | 11:44 | Gage SFR-1 | 45.04 | -0.21 | 744.83 | 744.45 | 676 | 0 | 676 | 676 |   | Yes | Winter, no cloud, highest pool we have. Sets the curve above El. 743.5. Flooded trees around the shore are counted as lake. | StottsFork\_lake\_mask\_20190220.tif |
| 2 | 2020-09-22 | 11:45 | Gage SFR-1 | 36.79 | -0.21 | 736.58 | 736.2 | 362 | 0 | 362 | 375 | 33 | Yes | Clear. Only image between El. 733.4 and 737.4. Taken before the dredging, so the dredged area and bench were replaced with their finished grades. | StottsFork\_lake\_mask\_20200922.tif |
| 3 | 2020-10-07 | 11:44 | Tape from RM-2 | 32.02 | not used | 729.49 | 729.11 | 226 | 0 | 226 | 225 | 33 | Yes | Clear, and the only image near the bottom of the table. The gage was stuck at 32.02 because the pool was below its intake, so the level comes from the tape readings of Oct 5 and Oct 8. Area fits the 219 acres run by GNSS on Oct 14 to within 2 percent. | StottsFork\_lake\_mask\_20201007.tif |
| 4 | 2020-12-16 | 11:45 | Gage SFR-1 | 33.99 | -0.21 | 733.78 | 733.4 | 229 | 99 | 298 | 323 | 32 | Yes | Cloud over the middle of the lake, but there is nothing else between El. 729.1 and 736.2. Water under the cloud lies between the Oct 7 and Sep 22 outlines: at least 55 acres, at most 75, taken as 69. Corrected for dredging. | StottsFork\_lake\_mask\_20201216.tif |
| 5 | 2021-05-20 | 11:45 | Gage SFR-1 | 42.59 | -0.21 | 742.38 | 742 | 580 | 0 | 580 | 572 |   | Yes | Clear, at normal pool, before the lotus came up. Corrected for dredging and the bench. | StottsFork\_lake\_mask\_20210520.tif |
| 6 | 2022-08-18 | 11:45 | Gage SFR-1 | 40.99 | 0 | 740.99 | 740.61 | 477 | 94 | not filled |   |   | Check only | Lotus covers the upper lake and the head of the cove, so the waterline cannot be seen there. Used only as a check. | none |
| 7 | 2023-04-20 | 11:45 | Gage SFR-1 | 41.66 | 0 | 741.66 | 741.28 | 555 | 0 | 555 | 555 |   | Yes | Clear over the lake, first image after the dredging, before the lotus came up. | StottsFork\_lake\_mask\_20230420.tif |
| 8 | 2024-09-16 | 11:44 | Gage SFR-1 | 39.28 | 0 | 739.28 | 738.9 | 441 | 92 | not filled |   |   | Check only | Lotus hides the shore. Used only as a check. | none |
| 9 | 2024-11-20 | 11:45 | Gage SFR-1 | 37.77 | 0 | 737.77 | 737.39 | 395 | 0 | 395 | 395 | 33 | Yes | Clear, lotus gone. Lowest image since the dredging. Confirms the dredged area is under water and the bench is dry. | StottsFork\_lake\_mask\_20241120.tif |
| 10 | 2025-04-04 | 11:45 | Gage SFR-1 | 43.93 | 0 | 743.93 | 743.55 | 616 | 24 | 640 | 640 |   | Yes | Taken while the flood was rising about 0.2 ft an hour, so the level could be 0.1 ft off. 24 acres under cloud filled in. Flooded trees counted as lake. The bench is under water, as it should be at this level. | StottsFork\_lake\_mask\_20250404.tif |
| 11 | 2026-07-13 | 11:45 | Gage SFR-1 | 42.17 | 0 | 742.17 | 741.79 | 481 | 90 | not filled |   |   | Check only | Lotus hides the shore. Floating algae near the dam was counted as water. Used only as a check. | none |
| 12 | 2026-09-01 | 11:45 | Gage SFR-1 | 40.58 | 0 | 740.58 | 740.2 | 458 | 101 | not filled |   |   | Check only | Lotus hides the shore. Most recent image. Used only as a check; it shows no change from the earlier outlines. | none |
| Gage correction: the gage read 0.21 ft high from October 2018 until it was reset on October 1, 2021, and that part of the record was never revised. Nine tape readings from 2020, taken while the pool was inside the gage range, show the same 0.2 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Datum: gage height + 700.00 is NGVD29. NGVD29 - 0.38 is NAVD88 (all three bench marks at the dam). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The cloud filling and the lotus check are described on the Notes sheet. The light blue cove in the pictures below is water held back by the CR 550 W pipes; the masks code it 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Outlines of the eight images used. Blue: lake. Orange: could not tell. Light blue: cove cut off. Black lines: dredged area and bench. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc**

| How storage is added up |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Area at each level is the sum of four pieces. Storage is the average area times the step, added to the 2020 sounded volume. Double rows are places where the area jumps. |   |   |   |   |   |   |   |
| Elevation (ft NAVD88) | Main lake outside the dredge limits (ac) | Dredged Area 1, floods at El. 732.62 (ac) | Bench, floods at El. 743.12 (ac) | East cove, joins at El. 737.82 (ac) | Total area (ac) | Volume of step (ac-ft) | Storage (ac-ft) |
| 728.86 | 221.5 | 0 | 0 | 0 | 221.5 | 0 | 1645 |
| 729 | 223.2 | 0 | 0 | 0 | 223.2 | 31.129 | 1676.13 |
| 729.5 | 229.47 | 0 | 0 | 0 | 229.47 | 113.168 | 1789.3 |
| 730 | 236.04 | 0 | 0 | 0 | 236.04 | 116.377 | 1905.67 |
| 730.5 | 242.9 | 0 | 0 | 0 | 242.9 | 119.735 | 2025.41 |
| 731 | 250.02 | 0 | 0 | 0 | 250.02 | 123.23 | 2148.64 |
| 731.5 | 257.39 | 0 | 0 | 0 | 257.39 | 126.853 | 2275.49 |
| 732 | 264.98 | 0 | 0 | 0 | 264.98 | 130.593 | 2406.08 |
| 732.5 | 272.78 | 0 | 0 | 0 | 272.78 | 134.44 | 2540.52 |
| 732.62 | 274.68 | 0 | 0 | 0 | 274.68 | 32.8476 | 2573.37 |
| 732.62 | 274.68 | 36.14 | 0 | 0 | 310.82 | 0 | 2573.37 |
| 733 | 280.77 | 36.14 | 0 | 0 | 316.91 | 119.269 | 2692.64 |
| 733.5 | 288.94 | 36.14 | 0 | 0 | 325.08 | 160.498 | 2853.14 |
| 734 | 297.65 | 36.14 | 0 | 0 | 333.79 | 164.718 | 3017.86 |
| 734.5 | 306.89 | 36.14 | 0 | 0 | 343.03 | 169.205 | 3187.06 |
| 735 | 316.38 | 36.14 | 0 | 0 | 352.52 | 173.887 | 3360.95 |
| 735.5 | 325.88 | 36.14 | 0 | 0 | 362.02 | 178.635 | 3539.58 |
| 736 | 335.11 | 36.14 | 0 | 0 | 371.25 | 183.317 | 3722.9 |
| 736.5 | 343.72 | 36.14 | 0 | 0 | 379.86 | 187.778 | 3910.68 |
| 737 | 351.84 | 36.14 | 0 | 0 | 387.98 | 191.96 | 4102.64 |
| 737.5 | 361.2 | 36.14 | 0 | 0 | 397.34 | 196.33 | 4298.97 |
| 737.82 | 368.34 | 36.14 | 0 | 0 | 404.48 | 128.291 | 4427.26 |
| 737.82 | 368.34 | 36.14 | 0 | 32.64 | 437.12 | 0 | 4427.26 |
| 738 | 372.69 | 36.14 | 0 | 34.19 | 443.02 | 79.2126 | 4506.47 |
| 738.5 | 385.81 | 36.14 | 0 | 38.3 | 460.25 | 225.817 | 4732.29 |
| 739 | 399.98 | 36.14 | 0 | 42.12 | 478.24 | 234.623 | 4966.91 |
| 739.5 | 414.64 | 36.14 | 0 | 45.67 | 496.45 | 243.673 | 5210.58 |
| 740 | 429.21 | 36.14 | 0 | 48.97 | 514.32 | 252.692 | 5463.28 |
| 740.5 | 443.13 | 36.14 | 0 | 52.03 | 531.3 | 261.405 | 5724.68 |
| 741 | 455.81 | 36.14 | 0 | 54.88 | 546.83 | 269.533 | 5994.21 |
| 741.5 | 466.44 | 36.14 | 0 | 57.46 | 560.04 | 276.717 | 6270.93 |
| 742 | 476.05 | 36.14 | 0 | 59.7 | 571.89 | 282.983 | 6553.91 |
| 742.5 | 490.37 | 36.14 | 0 | 62.27 | 588.78 | 290.168 | 6844.08 |
| 743 | 507.85 | 36.14 | 0 | 64.95 | 608.94 | 299.43 | 7143.51 |
| 743.12 | 512.2 | 36.14 | 0 | 65.6 | 613.94 | 73.3728 | 7216.88 |
| 743.12 | 512.2 | 36.14 | 8.8 | 65.6 | 622.74 | 0 | 7216.88 |
| 743.5 | 525.65 | 36.14 | 8.91 | 67.59 | 638.29 | 239.596 | 7456.48 |
| 744 | 542.55 | 36.14 | 9.06 | 70.07 | 657.82 | 324.027 | 7780.51 |
| First row: 1,645 ac-ft is the volume sounded by boat on October 14, 2020 with the water at El. 728.86 (747.13 - 17.89 - 0.38). Report LDE-20-117, Table 1 and Section 5. |   |   |   |   |   |   |   |
| Main lake and east cove areas are the mapped image areas (Images sheet) joined by a smooth curve that always rises (monotone cubic). The curve passes through every image used. |   |   |   |   |   |   |   |
| The small pieces at the elevations below 730.0 are there only to carry the sounded volume up to the first table row. |   |   |   |   |   |   |   |

**Sheet: Notes**

| Notes on method, checks and error |   |
|---|---|
| For whoever has to defend or update the table. |   |
| Mapping |   |
| Pixel size | Near-infrared and green at 10 m. The 20 m bands were used only to tell lotus, mud, algae and cloud from water. |
| Brightness scale | Images from 2022 on carry an offset of 1,000 counts (processing baseline 04.00 and later). It was removed before any image was compared with another. |
| Waterline | Set halfway between the brightness of the water and of the ground next to it, shore by shore. In the two flood images the line was taken at the landward edge of the flooded trees. |
| Not lake | Quarry pond, farm ponds, the disposal cell, the river below the dam and the stream channel across the exposed flats. |
| Under cloud | Filled from a lower and a higher image. The hidden waterline was placed at the same share of the distance between those two outlines as it has where the shore can be seen. Cloud shadow on Dec 16, 2020 was read from the ratio of near-infrared to green; shadow on Apr 4, 2025 was treated as hidden. |
| Masks | Show the lake on the image date: no dredging correction and no filling. 1 lake, 0 not lake, 255 could not tell. EPSG:32616, 10 m, same corner and size as the B03 and B08 clips. 255 is not set as a no-data value, so it will show. |
| Today's lake |   |
| Dredged Area 1 | Counted as fully wet above El. 732.62 (733.0 NGVD29) and dry below. Area 36.1 ac from the corner coordinates; the completion record says 36.6. |
| Bench, Area 2 | Dry below El. 743.12 (743.5 NGVD29). 8.8 to 9.2 ac of it was lake above that level; the rest was already bank. No settlement plates were set. If it has sunk, it floods sooner. |
| East cove | Counted only above El. 737.82, the cove-side pipe invert (738.2 NGVD29). Below that the cove holds about 33 acres of water that cannot drain. Its depth was never sounded, so its volume is not in the table. |
| Silt since 2020 | No allowance. The 1968 table and this one, with the dredging taken out, differ by about 1,150 ac-ft at El. 742, or roughly 20 ac-ft a year. Storage may have dropped by something like 100 ac-ft since the 2020 sounding. The error columns allow for it. |
| Checks |   |
| 2020 GNSS shoreline | Mapped 226 ac at El. 729.11 on Oct 7. The boat crew ran 219 ac at El. 728.86 on Oct 14. Brought to the same level, we are about 3 ac (1 percent) high. |
| Bench volume | Images before the work give 72 ac-ft of space under the bench. The contractor placed 114,850 cu yd, which is 71 ac-ft. |
| Lotus images | Where the shore is clear of lotus, the four summer images show 0 to 3 ac more water than the curve. On the upper-lake flats, the share of open ground that was wet also points slightly high, by up to about 8 ac near El. 739 to 740.6. Both are inside the stated error. |
| East cove, cut off | 32.5 to 32.8 ac in all four low-pool images, as expected for a pool held by a fixed invert. |
| Post-dredging images | April 2023 mapped 555 ac; the built-up curve gives 555. November 2024 mapped 395; the curve gives 395. |
| Error on the 742.0 to 731.0 volume (ac-ft, one standard deviation) |   |
| Placing the waterline | 55 |
| Shape of the curve between images | 35 |
| Cloud on Dec 16, 2020 | 15 |
| Silt since 2020 | 15, and about 20 low on average |
| Pool level at image time | 5 |
| Dredged floor level | 5 |
| Together | About 70. The 90 percent range is about 4,270 to 4,490; we quote ±150 to leave room for what the 2020 images cannot show about the lake bed today. These inputs are our judgment, informed by the checks above, and not a formal survey error budget. |
