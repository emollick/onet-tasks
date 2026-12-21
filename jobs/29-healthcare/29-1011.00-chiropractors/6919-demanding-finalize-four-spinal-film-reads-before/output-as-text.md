# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Film\_Measurements\_2026-03-17.xlsx

[Open the file](output/Film_Measurements_2026-03-17.xlsx) · Excel workbook, 103 KB

**Sheet: Read me**

| Film measurements: Bennett, Carlson, Porter, Vasquez |   |
|---|---|
| Working behind the final reads of 17 March 2026 (CS-07 rev 4). Confidential patient information, four patients. Internal use. |   |
| Start here | Summary lists every figure the reads rely on, current and prior. Each patient sheet shows how it was worked out. |
| To re-run | Paste new points over columns B to H of Points, and new header values into Acquisition. Everything recalculates. For another study, add its rows below, fill down columns A, K and L of Points (M to O of Acquisition), then change the accession and view in rows 4 and 5 of a patient sheet. Labels must … |
| Colours | Blue text = typed-in input. Black = formula. Grey = distance at the detector. Yellow = key result or a changed input. Red = fails a check. |
| Magnification | The exported pixel spacing is at the detector. A film magnifies the patient by source-to-detector / source-to-patient distance. The outside films were shot at 1000 mm and ours at 1150 to 1830 mm, so film distances cannot be compared between them. All final figures are divided by the magnification. |
| Proof it works | Point check: the same vertebrae measure about 12% different between studies at the detector, and the same once corrected. |
| One point replaced | Porter, L5 PS, extension view. Exported 2111.8, 690.3. Used 2127.8, 685.0. Set column I on that row of Points to N to see the effect. |
| Points I added | Aortic walls (Porter), side markers (Vasquez) and pedicle rings (Carlson) were not in the export. They are on Reader points. |
| Carlson numbering | Counted down from the last ribs. The 2023 outside labels run one number too high: its "L2" is L1 here, its "L4" is L3. |
| Limits used | CS-07 sets no measurement limits. The "usual limit" columns are standard published cut-offs, most of them set on uncorrected films. Every current finding for Bennett, Vasquez and the Porter aorta is past its limit with or without the correction, except the 2026 ADI, which sits on the line. |
| What this cannot do | JPEGs are a processed export, not the originals. Distances are good to about 1 mm, the aorta to about 3 mm, Cobb angles to about 5 degrees. |

**Sheet: Summary**

| Summary: every measurement the final reads rely on |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All values are live links, corrected to the patient. Grey column is the same current measurement at the detector, which is what the preliminary read quotes. |   |   |   |   |   |   |   |   |   |
| Patient | Measurement | Unit | Prior | Current | Change | Current, at detector | Preliminary read (prior / current) | Usual limit | Final reading |
| Porter | Widest abdominal aorta (wall centre to centre) | mm | 34.0478 | 43.9463 | 9.8985 | 51.885 | "Calcification", not measured | 30 or more | Aneurysm, about 10 mm wider than 2021 |
| Porter | Widest aorta, outer edge to outer edge | mm | 36.5894 | 46.3836 | 9.7943 | 54.7626 |   | 30 or more | Same finding, outer edges |
| Porter | L4-5 slip, neutral | mm | 6.7677 | 7.1867 | 0.419 | 8.4849 | 9.2 / 8.5 |   | Unchanged |
| Porter | L4-5 slip, neutral | % of L5 | 0.1825 | 0.1926 | 0.0101 |   | 18% / 19% | 25% = grade 2 | Grade 1, unchanged |
| Porter | L4-5 motion, flexion minus extension | mm | not taken | 1.5163 |   | 1.7902 | 7.8 | over 4.5 | Not unstable. One misplaced point made the 7.8. |
| Bennett | Dens tip above McGregor line | mm | 1.3645 | 11.1704 | 9.8059 | 12.7363 | not measured | over 4.5 | Vertical settling, new |
| Bennett | Redlund-Johnell | mm | 33.5702 | 23.8792 | -9.691 | 27.2267 | not measured | under 29 | Vertical settling, new |
| Bennett | Ranawat | mm | 15.6921 | 7.8971 | -7.795 | 9.0042 | not measured | under 13 | Vertical settling, new |
| Bennett | Clark station | third | I | II |   |   | not measured | II or III | C1 front arch now at mid C2 |
| Bennett | Front atlantodental gap (ADI), neutral | mm | 5.1091 | 3.0068 | -2.1022 | 3.4284 | 6.5 / 3.4 | over 3 | Smaller because C1 has dropped, not healed |
| Bennett | Space for the cord (PADI), neutral | mm | 12.0219 | 11.8185 | -0.2034 | 13.4753 | not measured | under 14 | Cord at risk on both films |
| Bennett | C5-6 disc height, back | mm | 3.0796 | 2.6464 | -0.4331 | 3.0174 | "a little narrower" |   | No real change |
| Carlson | Old wedge (L1 here, "L2" in 2023): front/back height | ratio | 0.7628 | 0.7365 | -0.0263 |   | 0.95 / 0.74 (two different bones) | under 0.80 | Same old fracture, no deeper |
| Carlson | Bone below it (L2 here, "L3" in 2023): front/back height | ratio | 0.969 | 0.9871 | 0.0181 |   | 0.76 / 0.99 (two different bones) |   | Normal on both |
| Carlson | L3 here ("L4" in 2023): front/back height | ratio | 1.0088 | 1.0146 | 0.0058 |   | 0.97 / 1.01 (two different bones) |   | Height normal. Left pedicle absent on AP, new. |
| Vasquez | Cobb angle, T5 to T12 | degrees | 22.9755 | 32.8398 | 9.8644 |   | 23 / not measured | change over 5 | Progressing |
| Vasquez | Cobb angle, T6 to T11 | degrees | 18.5597 | 25.1964 | 6.6367 |   | not measured / 25 |   | Also up, on the shorter span |
| Vasquez | Convex side | patient side | LEFT | LEFT |   |   | Left / Right |   | Left on both. Uncommon side for an idiopathic curve. |
| Vasquez | Height velocity | cm/year | not taken | 9.6042 |   |   | not measured |   | Growth spurt |
| 0.5269 | Repeat readings of the same endplate agree to within this (Point check). Single landmarks are less steady, so a change under about 1 mm is read as no change. |   |   |   |   |   |   |   |   |

**Sheet: Bennett**

| Bennett, Bernice. MRN 0448127. Cervical spine |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each view has two columns. In the measurement block the first is distance at the detector (as on the film), the second is corrected to the patient. Read the second. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession |   | PB22-118406 | PB22-118406 | PB22-118406 | PB22-118406 | EB26-004471 | EB26-004471 | EB26-004471 | EB26-004471 | EB26-004471 | EB26-004471 |   |   |   |   |
| View |   | LAT NEUTRAL | LAT NEUTRAL | LAT FLEXION | LAT FLEXION | LAT NEUTRAL | LAT NEUTRAL | LAT FLEXION | LAT FLEXION | LAT EXTENSION | LAT EXTENSION |   |   |   |   |
| Study date |   | 19 May 2022 | 19 May 2022 | 19 May 2022 | 19 May 2022 | 12 Mar 2026 | 12 Mar 2026 | 12 Mar 2026 | 12 Mar 2026 | 12 Mar 2026 | 12 Mar 2026 |   |   |   |   |
|   |   | Magnification | 1.2706 | Magnification | 1.2706 | Magnification | 1.1402 | Magnification | 1.1402 | Magnification | 1.1402 |   |   |   |   |
|   |   | mm/px in patient | 0.1731 | mm/px in patient | 0.1731 | mm/px in patient | 0.1754 | mm/px in patient | 0.1754 | mm/px in patient | 0.1754 |   |   |   |   |
| Measurement | Unit | At detector | In patient | At detector | In patient | At detector | In patient | At detector | In patient | At detector | In patient | Change, neutral 2022 to 2026 | Motion 2026, flexion minus extension | Usual limit | What it means |
| Front atlantodental gap (ADI): C1\_ANT\_POST to DENS\_ANT | mm | 6.4918 | 5.1091 | 8.7762 | 6.9069 | 3.4284 | 3.0068 | 3.674 | 3.2222 | 3.1436 | 2.7571 | -2.1022 | 0.4652 | over 3 abnormal | Gap narrows only because C1 has dropped to a wider part of C2. Not improvement. |
| Space for the cord behind the dens (PADI): DENS\_POST to C1\_POST\_ANT | mm | 15.2756 | 12.0219 | 13.0166 | 10.2441 | 13.4753 | 11.8185 | 13.4648 | 11.8093 | 13.6825 | 12.0002 | -0.2034 | -0.1909 | under 14 = cord at risk | No better than 2022. |
| Front-to-back width of C2 at the level of C1: DENS\_ANT to DENS\_POST | mm | 13.7291 | 10.8048 | 13.8277 | 10.8824 | 15.6058 | 13.687 | 15.7256 | 13.7921 | 15.6739 | 13.7468 | 2.8822 | 0.0454 |   | Same bone, wider part: confirms C1 is now level with the base of C2. |
| Dens tip above McGregor's line (hard palate to occiput) | mm | 1.7338 | 1.3645 | 2.1869 | 1.7211 | 12.7363 | 11.1704 | 12.5973 | 11.0485 | 12.8405 | 11.2618 | 9.8059 | -0.2133 | over 4.5 abnormal | Dens has moved up toward the skull base. |
| Redlund-Johnell: C2 base below McGregor line | mm | 42.6559 | 33.5702 | 42.7782 | 33.6665 | 27.2267 | 23.8792 | 27.75 | 24.3382 | 27.5404 | 24.1543 | -9.691 | 0.1839 | under 29 (women) abnormal | Skull has settled onto C2. |
| Ranawat: C2 pedicle ring to the C1 axis | mm | 19.9391 | 15.6921 | 19.9743 | 15.7197 | 9.0042 | 7.8971 | 8.8607 | 7.7713 | 9.0867 | 7.9695 | -7.795 | -0.1982 | under 13 abnormal | C1 has settled onto C2. |
| Clark station: C1 front arch, fraction of the way from dens tip to C2 base | ratio |   | 0.2485 |   | 0.254 |   | 0.5222 |   | 0.5229 |   | 0.5239 | 0.2737 | -0.001 | over 0.33 abnormal | Upper third is normal. |
| Clark station (I, II, III) | third |   | I |   | I |   | II |   | II |   | II |   |   | II or III abnormal |   |
| C3 upper to C7 lower endplate angle, plus = lordosis | degrees |   | 2.5356 |   | -10.8387 |   | 3.479 |   | -8.1705 |   | 13.4916 | 0.9434 | -21.6622 |   | Near straight on both. |
| C3-4 forward slip, posterior corners | mm | 0.9293 | 0.7313 | 0.9706 | 0.7638 | 0.6891 | 0.6044 | 1.3684 | 1.2002 | 0.5865 | 0.5144 | -0.1269 | 0.6858 | over 3.5 with motion |   |
| C3-4 disc height, front | mm | 6.2587 | 4.9256 | 6.176 | 4.8605 | 5.9313 | 5.202 | 5.3017 | 4.6499 | 6.5979 | 5.7866 | 0.2764 | -1.1368 |   |   |
| C3-4 disc height, back | mm | 5.6145 | 4.4186 | 6.1478 | 4.8383 | 5.345 | 4.6878 | 5.7725 | 5.0628 | 4.6343 | 4.0646 | 0.2692 | 0.9982 |   |   |
| C4-5 forward slip, posterior corners | mm | 0.9958 | 0.7837 | 2.3719 | 1.8667 | 1.234 | 1.0823 | 1.7414 | 1.5273 | 1.4526 | 1.274 | 0.2986 | 0.2533 | over 3.5 with motion |   |
| C4-5 disc height, front | mm | 6.1411 | 4.833 | 6.6168 | 5.2074 | 6.1372 | 5.3826 | 5.0869 | 4.4615 | 6.2392 | 5.4721 | 0.5496 | -1.0107 |   |   |
| C4-5 disc height, back | mm | 5.2507 | 4.1323 | 5.6923 | 4.4798 | 4.9652 | 4.3547 | 5.0995 | 4.4725 | 4.4718 | 3.922 | 0.2224 | 0.5505 |   |   |
| C5-6 forward slip, posterior corners | mm | 0.8998 | 0.7081 | 0.4596 | 0.3617 | 0.0338 | 0.0296 | 1.2416 | 1.0889 | 0.0281 | 0.0247 | -0.6785 | 1.0642 | over 3.5 with motion |   |
| C5-6 disc height, front | mm | 4.4186 | 3.4775 | 3.828 | 3.0126 | 3.4996 | 3.0693 | 2.6829 | 2.353 | 3.6055 | 3.1622 | -0.4081 | -0.8092 |   | 0.4 mm change is inside reading error. |
| C5-6 disc height, back | mm | 3.913 | 3.0796 | 4.5421 | 3.5746 | 3.0174 | 2.6464 | 3.1938 | 2.8011 | 2.6327 | 2.309 | -0.4331 | 0.4921 |   | 0.4 mm change is inside reading error. |
| C6-7 forward slip, posterior corners | mm | -0.5351 | -0.4211 | 0.7052 | 0.555 | -0.0978 | -0.0857 | 0.4712 | 0.4133 | -0.2458 | -0.2156 | 0.3354 | 0.6289 | over 3.5 with motion |   |
| C6-7 disc height, front | mm | 6.2758 | 4.939 | 5.5773 | 4.3893 | 5.433 | 4.765 | 4.7193 | 4.139 | 5.7427 | 5.0366 | -0.174 | -0.8976 |   |   |
| C6-7 disc height, back | mm | 5.4316 | 4.2746 | 5.4448 | 4.2851 | 4.5849 | 4.0212 | 5.7135 | 5.011 | 4.4613 | 3.9128 | -0.2535 | 1.0982 |   |   |
| Source points (pulled from the Points sheet) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Level | Point | x\_px | y\_px | x\_px | y\_px | x\_px | y\_px | x\_px | y\_px | x\_px | y\_px |   |   |   |   |
| Skull | HARD\_PALATE | 150.3 | 121.7 | 947.5 | 264.2 | 157.1 | 188.3 | 983.1 | 310.6 | 1912.4 | 125.6 |   |   |   |   |
| Skull | OCCIPUT\_LOW | 576.8 | 101.4 | 1327.5 | 63.9 | 580 | 168.2 | 1365 | 129.8 | 2318.2 | 238 |   |   |   |   |
| C2 | DENS\_TIP | 327 | 105.4 | 1114 | 165.2 | 328.5 | 116.4 | 1120 | 176.1 | 2090.1 | 108.2 |   |   |   |   |
| C1 | C1\_ANT\_POST | 274.6 | 162.4 | 1075.8 | 242.3 | 287.1 | 225.7 | 1117.9 | 294.3 | 2019.7 | 204.1 |   |   |   |   |
| C2 | DENS\_ANT | 303.9 | 158.9 | 1111.4 | 224.3 | 304.1 | 223.5 | 1134.8 | 287.1 | 2035 | 207.7 |   |   |   |   |
| C2 | DENS\_POST | 365.9 | 151.8 | 1166.9 | 194.8 | 378.6 | 200.3 | 1195.4 | 237 | 2113.3 | 204.4 |   |   |   |   |
| C1 | C1\_POST\_ANT | 434.8 | 143.2 | 1219.8 | 168.3 | 443.5 | 182.2 | 1249.7 | 197.2 | 2181.7 | 205.7 |   |   |   |   |
| C1 | C1\_ANT\_CTR | 254.6 | 164.3 | 1058.5 | 252.3 | 267.8 | 229.1 | 1101.3 | 304.3 | 2001.7 | 201.2 |   |   |   |   |
| C1 | C1\_POST\_CTR | 454.9 | 139.8 | 1236.5 | 157.4 | 463.7 | 179.5 | 1264.3 | 187.6 | 2200.9 | 206.4 |   |   |   |   |
| C2 | C2\_RING | 349.5 | 244 | 1184.9 | 287.8 | 351.3 | 254.4 | 1188.3 | 296.5 | 2072.6 | 248.5 |   |   |   |   |
| C2 | C2\_INF\_MID | 350.1 | 306.3 | 1207.8 | 346.8 | 352.5 | 315.3 | 1212.1 | 355.7 | 2056.5 | 308.4 |   |   |   |   |
| C3 | AS | 313.4 | 347.2 | 1187.7 | 395.1 | 313.6 | 354.7 | 1190.5 | 403.7 | 2009.6 | 337.4 |   |   |   |   |
| C3 | PS | 402.1 | 330.7 | 1267.4 | 352.6 | 404 | 339.8 | 1270.4 | 362.3 | 2098.7 | 344.5 |   |   |   |   |
| C3 | AI | 321.8 | 423.9 | 1218.4 | 464.5 | 325.1 | 430.6 | 1222.5 | 471.6 | 2002.6 | 412.2 |   |   |   |   |
| C3 | PI | 411.2 | 412.2 | 1301.7 | 425.4 | 412.7 | 417.9 | 1303.5 | 432.5 | 2090.5 | 422.9 |   |   |   |   |
| C4 | AS | 329.9 | 451.4 | 1234.6 | 487.9 | 331.4 | 459.6 | 1238.2 | 493.6 | 2003.5 | 445.2 |   |   |   |   |
| C4 | PS | 419.5 | 436.7 | 1317.6 | 448.8 | 420.8 | 443.6 | 1321.6 | 456 | 2093.2 | 446.1 |   |   |   |   |
| C4 | AI | 342.7 | 527.7 | 1265.6 | 554.9 | 345.3 | 532.9 | 1269.3 | 565 | 2000.8 | 519.9 |   |   |   |   |
| C4 | PI | 433 | 512.6 | 1349.6 | 520.4 | 432.8 | 518.7 | 1351.1 | 526.1 | 2090.6 | 522.5 |   |   |   |   |
| C5 | AS | 350.4 | 554.6 | 1282.3 | 580.3 | 352.2 | 562.8 | 1286.9 | 584.8 | 2004.7 | 550.9 |   |   |   |   |
| C5 | PS | 442.4 | 535 | 1370.3 | 539.3 | 444.4 | 541.5 | 1369.9 | 545.4 | 2099.4 | 544.3 |   |   |   |   |
| C5 | AI | 363.4 | 627.6 | 1311.8 | 645.7 | 367.4 | 631 | 1314.3 | 651 | 2007.1 | 621.9 |   |   |   |   |
| C5 | PI | 456.8 | 609.5 | 1399.7 | 608.2 | 457.9 | 613.6 | 1399.5 | 615.7 | 2103 | 618.3 |   |   |   |   |
| C6 | AS | 368.7 | 647 | 1319.7 | 661.3 | 370.2 | 648.3 | 1321 | 662.8 | 2011.6 | 639.6 |   |   |   |   |
| C6 | PS | 464.6 | 626 | 1409.1 | 626.7 | 461.3 | 628.3 | 1411 | 628.4 | 2104.3 | 631.4 |   |   |   |   |
| C6 | AI | 383.2 | 722.4 | 1348.4 | 734 | 385.3 | 722.5 | 1349.1 | 734.9 | 2017.7 | 716.8 |   |   |   |   |
| C6 | PI | 477.8 | 701.6 | 1438.5 | 702.2 | 477.6 | 704.6 | 1436.6 | 700 | 2111.9 | 707.4 |   |   |   |   |
| C7 | AS | 388.5 | 750.5 | 1356.3 | 758.1 | 388.8 | 749.6 | 1357.7 | 756.9 | 2019 | 745.7 |   |   |   |   |
| C7 | PS | 481.7 | 726.1 | 1449.9 | 724.4 | 482.5 | 727 | 1448 | 726.3 | 2114.4 | 729.6 |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Carlson**

| Carlson, Nadia. MRN 0391560. Lumbar lateral |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The two studies number the spine differently. Column A is the number used in the final read: counted down from the last rib pair (T12). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Accession |   | PB23-207915 | PB23-207915 | EB26-004498 | EB26-004498 |   |   |   |   |   |   |   |   |
|   |   | View |   | LATERAL | LATERAL | LATERAL | LATERAL |   |   |   |   |   |   |   |   |
|   |   | Study date |   | 27 Jun 2023 | 27 Jun 2023 | 13 Mar 2026 | 13 Mar 2026 |   |   |   |   |   |   |   |   |
|   |   |   |   | Magnification | 1.2987 | Magnification | 1.1795 |   |   |   |   |   |   |   |   |
|   |   |   |   | mm/px in patient | 0.2849 | mm/px in patient | 0.3052 |   |   |   |   |   |   |   |   |
| A. Vertebral heights, same bone against same bone (in-patient mm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vertebra (this read) | 2023 label | 2026 label | Front 2023 | Back 2023 | Front/back 2023 | Front 2026 | Back 2026 | Front/back 2026 | Front height lost 2023 | Front height lost 2026 | Change in front height (mm) | Endplate width 2023 | Endplate width 2026 | Width difference | Note |
| T11 | T12 | T11 | 22.3438 | 23.7302 | 0.9416 | 22.2778 | 23.4862 | 0.9485 | 0.0584 | 0.0515 | -0.066 | 29.7974 | 30.0803 | 0.2829 |   |
| T12 | L1 | T12 | 23.9093 | 25.2181 | 0.9481 | 24.0401 | 25.4365 | 0.9451 | 0.0519 | 0.0549 | 0.1308 | 31.0116 | 31.6491 | 0.6375 |   |
| L1 | L2 | L1 | 19.3721 | 25.3947 | 0.7628 | 18.5282 | 25.1557 | 0.7365 | 0.2372 | 0.2635 | -0.8439 | 33.1638 | 33.2993 | 0.1355 | Old wedge. Called L2 in 2023. Not new, not deeper. |
| L2 | L3 | L2 | 25.9679 | 26.7975 | 0.969 | 26.3477 | 26.6908 | 0.9871 | 0.031 | 0.0129 | 0.3798 | 33.0768 | 33.133 | 0.0562 |   |
| L3 | L4 | L3 | 26.9429 | 26.7078 | 1.0088 | 27.008 | 26.6195 | 1.0146 | -0.0088 | -0.0146 | 0.0651 | 33.9774 | 34.0594 | 0.082 | Left pedicle gone on the AP view. Called L4 in 2023. Height still normal. |
| L4 | L5 | L4 | 27.8131 | 26.4778 | 1.0504 | 27.0335 | 26.5175 | 1.0195 | -0.0504 | -0.0195 | -0.7795 | 34.4787 | 34.0081 | -0.4706 |   |
| L5 | S1 | L5 | n/a | n/a | n/a | 23.2889 | 21.4053 | 1.088 | n/a | -0.088 | n/a | 34.5003 | 34.6292 | 0.1289 | Joined to the sacrum by broad transverse processes. Called S1 in 2023. |
| B. Disc heights, same disc against same disc (in-patient mm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Disc (this read) | 2023 label | 2026 label | Front 2023 | Back 2023 |   | Front 2026 | Back 2026 |   |   |   |   |   |   |   |   |
| T11-T12 | T12-L1 | T11-T12 | 5.6014 | 4.9679 |   | 5.5082 | 5.0715 |   |   |   |   |   |   |   |   |
| T12-L1 | L1-L2 | T12-L1 | 6.9421 | 6.3528 |   | 7.516 | 6.095 |   |   |   |   |   |   |   |   |
| L1-L2 | L2-L3 | L1-L2 | 9.3085 | 7.5339 |   | 8.9706 | 7.5995 |   |   |   |   |   |   |   |   |
| L2-L3 | L3-L4 | L2-L3 | 6.3324 | 4.5112 |   | 5.952 | 4.417 |   |   |   |   |   |   |   |   |
| L3-L4 | L4-L5 | L3-L4 | 11.3696 | 7.1895 |   | 11.3961 | 6.8401 |   |   |   |   |   |   |   |   |
| L4-L5 | L5-S1 | L4-L5 | 11.3612 | 5.8447 |   | 11.5891 | 5.6692 |   |   |   |   |   |   |   |   |
| C. Which numbering makes the two films agree? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pairing |   |   | RMS difference in front/back ratio | RMS difference in endplate width (mm) |   | Reading |   |   |   |   |   |   |   |   |   |
| Label to label (T12 with T12, L2 with L2), as in the preliminary read |   |   | 0.1282 | 1.2684 |   | Needs one old crush to vanish and a new one to appear next door. |   |   |   |   |   |   |   |   |   |
| Shifted one level (2023 L2 = 2026 L1), as in this read |   |   | 0.0186 | 0.3279 |   | Every bone matches within reading error. The wedge, its corner beak and the bridging spur all line up. |   |   |   |   |   |   |   |   |   |
| Why the ribs decide it: the AP view shows three rib pairs, and the chest film of 14 November 2024 counts twelve. The last pair sits on the body above the wedge, so the wedge is L1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 2023 report counted up from "the lumbosacral disc" and took the disc above the sacralised L5 as L5-S1. That makes every 2023 label one number too high (its "L2" is L1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Chart figures used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weight 9 Sep 2025 (lb) |   |   | 148 |   |   |   |   |   |   |   |   |   |   |   |   |
| Weight 13 Mar 2026 (lb) |   |   | 136 |   |   |   |   |   |   |   |   |   |   |   |   |
| Change |   |   | -0.0811 |   |   |   |   |   |   |   |   |   |   |   |   |
| Alkaline phosphatase 24 Feb 2026 (U/L), upper limit 104 |   |   | 171 |   |   |   |   |   |   |   |   |   |   |   |   |
| Times upper limit |   |   | 1.6442 |   |   |   |   |   |   |   |   |   |   |   |   |
| Source points (pulled from the Points sheet by each study's own label) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vertebra (this read) | 2023 label | 2026 label | Point | x 2023 | y 2023 | x 2026 | y 2026 |   |   |   |   |   |   |   |   |
| T11 | T12 | T11 | AS | 1036.4 | 85.2 | 1052.3 | 136.1 |   |   |   |   |   |   |   |   |
| T11 | T12 | T11 | PS | 1135.1 | 50.6 | 1145.2 | 103.2 |   |   |   |   |   |   |   |   |
| T11 | T12 | T11 | AI | 1059 | 160.3 | 1074.6 | 205.6 |   |   |   |   |   |   |   |   |
| T11 | T12 | T11 | PI | 1159.3 | 130.3 | 1168.3 | 176.6 |   |   |   |   |   |   |   |   |
| T12 | L1 | T12 | AS | 1062.9 | 179.7 | 1077.3 | 223.7 |   |   |   |   |   |   |   |   |
| T12 | L1 | T12 | PS | 1166.5 | 146.3 | 1175.9 | 191.6 |   |   |   |   |   |   |   |   |
| T12 | L1 | T12 | AI | 1084.1 | 260.9 | 1099.4 | 299.3 |   |   |   |   |   |   |   |   |
| T12 | L1 | T12 | PI | 1190.5 | 231.5 | 1198.2 | 271.9 |   |   |   |   |   |   |   |   |
| L1 | L2 | L1 | AS | 1088.2 | 285.1 | 1103.4 | 323.9 |   |   |   |   |   |   |   |   |
| L1 | L2 | L1 | PS | 1199.8 | 252 | 1207.1 | 290 |   |   |   |   |   |   |   |   |
| L1 | L2 | L1 | AI | 1096.4 | 352.6 | 1110.4 | 384.2 |   |   |   |   |   |   |   |   |
| L1 | L2 | L1 | PI | 1208.6 | 340.7 | 1215.4 | 372 |   |   |   |   |   |   |   |   |
| L2 | L3 | L2 | AS | 1100.1 | 385.1 | 1113.3 | 413.5 |   |   |   |   |   |   |   |   |
| L2 | L3 | L2 | PS | 1214.7 | 366.5 | 1220.5 | 396.4 |   |   |   |   |   |   |   |   |
| L2 | L3 | L2 | AI | 1112.5 | 475.4 | 1125.9 | 498.9 |   |   |   |   |   |   |   |   |
| L2 | L3 | L2 | PI | 1228.1 | 459.6 | 1234 | 482.8 |   |   |   |   |   |   |   |   |
| L3 | L4 | L3 | AS | 1115.8 | 497.4 | 1127.8 | 518.4 |   |   |   |   |   |   |   |   |
| L3 | L4 | L3 | PS | 1232.9 | 474.8 | 1237.3 | 496.9 |   |   |   |   |   |   |   |   |
| L3 | L4 | L3 | AI | 1135 | 590 | 1145 | 605.2 |   |   |   |   |   |   |   |   |
| L3 | L4 | L3 | PI | 1250.9 | 566.8 | 1255 | 582.3 |   |   |   |   |   |   |   |   |
| L4 | L5 | L4 | AS | 1145.4 | 628.6 | 1156.6 | 640.7 |   |   |   |   |   |   |   |   |
| L4 | L5 | L4 | PS | 1260.2 | 590.3 | 1261.7 | 603.7 |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Porter**

| Porter, Harold. MRN 0417733. Lumbar lateral and aorta |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each view has two columns. In the measurement blocks the first is distance at the detector (as on the film), the second is corrected to the patient. Read the second. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession |   | PB21-061288 | PB21-061288 | EB26-004516 | EB26-004516 | EB26-004516 | EB26-004516 | EB26-004516 | EB26-004516 |   |   |   |   |
| View |   | LAT NEUTRAL | LAT NEUTRAL | LAT NEUTRAL | LAT NEUTRAL | LAT FLEXION | LAT FLEXION | LAT EXTENSION | LAT EXTENSION |   |   |   |   |
| Study date |   | 9 Feb 2021 | 9 Feb 2021 | 16 Mar 2026 | 16 Mar 2026 | 16 Mar 2026 | 16 Mar 2026 | 16 Mar 2026 | 16 Mar 2026 |   |   |   |   |
|   |   | Magnification | 1.3605 | Magnification | 1.1806 | Magnification | 1.1806 | Magnification | 1.1806 |   |   |   |   |
|   |   | mm/px in patient | 0.2793 | mm/px in patient | 0.3049 | mm/px in patient | 0.3049 | mm/px in patient | 0.3049 |   |   |   |   |
| A. Abdominal aorta (from Reader points) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measurement | Unit | At detector | In patient | At detector | In patient | At detector | In patient | At detector | In patient | Change 2021 to 2026, neutral | Per year | Usual limit | What it means |
| Widest aorta, centre to centre of the calcified walls | mm | 46.3236 | 34.0478 | 51.885 | 43.9463 | 51.8893 | 43.95 | 52.231 | 44.2394 | 9.8985 | 1.9427 | 30 or more = aneurysm | Aneurysm on both films. About 10 mm wider in five years. |
| Widest aorta, outer edge to outer edge | mm | 49.7815 | 36.5894 | 54.7626 | 46.3836 |   | not traced |   | not traced | 9.7943 | 1.9223 |   | Nearest to how CT and ultrasound measure. |
| Aorta at the top of the calcified segment | mm | 25.1439 | 18.4807 | 22.3664 | 18.9442 |   | not traced |   | not traced | 0.4635 | 0.091 |   | Normal width here, so the bulge is local. |
| B. L4 on L5 and disc spaces |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measurement | Unit | At detector | In patient | At detector | In patient | At detector | In patient | At detector | In patient | Change 2021 to 2026, neutral | Motion, flexion minus extension | Usual limit | What it means |
| L4-5 forward slip, posterior corners | mm | 9.2078 | 6.7677 | 8.4849 | 7.1867 | 9.8829 | 8.3708 | 8.0928 | 6.8545 | 0.419 | 1.5163 | motion over 4.5 = unstable | Stable. The preliminary 7.8 mm came from one bad point. |
| L4-5 slip as % of L5 endplate | % |   | 0.1825 |   | 0.1926 |   | 0.2236 |   | 0.1842 | 0.0101 | 0.0395 | motion over 15 points = unstable |   |
| L5 upper endplate width | mm | 50.462 | 37.0895 | 44.0513 | 37.3112 | 44.1973 | 37.4348 | 43.9458 | 37.2219 | 0.2217 | 0.213 |   |   |
| L4-5 disc angle | degrees |   | 5.6384 |   | 5.2597 |   | 1.7862 |   | 7.5937 | -0.3787 | -5.8075 |   |   |
| L1-2 disc height, front | mm | 14.5576 | 10.6998 | 12.5146 | 10.5998 | 12.0885 | 10.2389 | 13.561 | 11.4861 | -0.1 | -1.2472 |   |   |
| L1-2 disc height, back | mm | 11.0253 | 8.1036 | 9.2665 | 7.8487 | 10.8069 | 9.1534 | 8.7485 | 7.4099 | -0.2549 | 1.7435 |   |   |
| L2-3 disc height, front | mm | 16.7912 | 12.3415 | 14.2604 | 12.0785 | 13.01 | 11.0194 | 15.5125 | 13.139 | -0.263 | -2.1196 |   |   |
| L2-3 disc height, back | mm | 11.5201 | 8.4673 | 10.2624 | 8.6922 | 11.4912 | 9.733 | 9.2203 | 7.8095 | 0.2249 | 1.9235 |   |   |
| L3-4 disc height, front | mm | 18.2861 | 13.4403 | 16.0689 | 13.6102 | 15.0064 | 12.7103 | 16.7472 | 14.1848 | 0.1699 | -1.4745 |   |   |
| L3-4 disc height, back | mm | 11.3752 | 8.3608 | 9.8694 | 8.3593 | 11.0464 | 9.3562 | 9.42 | 7.9787 | -0.0014 | 1.3776 |   |   |
| L4-5 disc height, front | mm | 10.7834 | 7.9258 | 8.9912 | 7.6155 | 7.593 | 6.4312 | 9.3328 | 7.9048 | -0.3103 | -1.4736 |   |   |
| L4-5 disc height, back | mm | 5.8926 | 4.3311 | 5.0537 | 4.2805 | 6.2441 | 5.2887 | 3.6498 | 3.0913 | -0.0506 | 2.1974 |   |   |
| L5-S1 disc height, front | mm | 19.0328 | 13.9891 | 16.4223 | 13.9096 | 15.4247 | 13.0646 | 16.5533 | 14.0205 | -0.0795 | -0.9559 |   |   |
| L5-S1 disc height, back | mm | 7.1292 | 5.24 | 5.9234 | 5.0171 | 7.1175 | 6.0285 | 5.5214 | 4.6766 | -0.2229 | 1.352 |   |   |
| C. The L5 corner in extension: exported point against two checks |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | x\_px | y\_px | L5 endplate (mm, in patient) | L4-5 slip in extension (mm) | Motion, flexion minus extension (mm) | Comment |   |   |   |   |   |   |
| As exported |   | 2111.8 | 690.3 | 32.096 | 1.7637 | 6.6071 | L5 is about 5 mm narrower than on the other three views. Bone does not shrink. The point sits on the endplate, short of the corner. |   |   |   |   |   |   |
| Re-read off the film (used) |   | 2127.8 | 685 | 37.2219 | 6.8545 | 1.5163 | Matches the other views. |   |   |   |   |   |   |
| Predicted: L5 from the 2026 neutral film fitted to its other three corners in extension |   | 2128.16 | 686.113 | 37.2441 | 6.9077 | 1.4631 | Independent of my re-read. Agrees with it. |   |   |   |   |   |   |
| rotation used (degrees) |   | 3.4491 |   |   |   |   |   |   |   |   |   |   |   |
| The spine figures in block B assume midline structures. The aorta lies slightly left of midline, nearer the detector, so its true width could be 1 to 2% more than shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No side view shows aortic width left to right, and none can show a leak. CT is the measurement that counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source points (pulled from the Points sheet, L5 PS in extension replaced) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Level | Point | x\_px | y\_px | x\_px | y\_px | x\_px | y\_px | x\_px | y\_px |   |   |   |   |
| L1 | AS | 277.5 | 169.6 | 286.3 | 226.3 | 1114.5 | 271.8 | 2044 | 215.7 |   |   |   |   |
| L1 | PS | 397.9 | 181.9 | 398 | 237 | 1221.9 | 245.8 | 2150.8 | 247 |   |   |   |   |
| L1 | AI | 265.3 | 263.8 | 276.5 | 312.9 | 1132.8 | 357.2 | 2016.1 | 297.4 |   |   |   |   |
| L1 | PI | 385 | 279.6 | 386.9 | 326.3 | 1241 | 333.2 | 2121.8 | 333.9 |   |   |   |   |
| L2 | AS | 260.4 | 301.9 | 271.7 | 347.5 | 1138.9 | 390.3 | 2006.2 | 333.8 |   |   |   |   |
| L2 | PS | 385.8 | 308.7 | 387.9 | 352.1 | 1251.5 | 361.5 | 2119.2 | 358.2 |   |   |   |   |
| L2 | AI | 253.8 | 400.4 | 266.5 | 438.2 | 1159.1 | 478.3 | 1985.3 | 421.3 |   |   |   |   |
| L2 | PI | 378.7 | 409.5 | 382.3 | 444 | 1271.7 | 451.2 | 2097.4 | 448.1 |   |   |   |   |
| L3 | AS | 251.7 | 444.7 | 265.5 | 477.9 | 1166.7 | 513.7 | 1978.8 | 464 |   |   |   |   |
| L3 | PS | 379.7 | 439.8 | 383.1 | 472.5 | 1280.8 | 481.8 | 2096.2 | 473.7 |   |   |   |   |
| L3 | AI | 256.3 | 545.2 | 268.8 | 570.6 | 1192.3 | 602.6 | 1970 | 555.2 |   |   |   |   |
| L3 | PI | 385 | 540.4 | 387.6 | 564.5 | 1306.3 | 570.6 | 2088.7 | 565.3 |   |   |   |   |
| L4 | AS | 263.5 | 592.8 | 277.9 | 614.3 | 1207.8 | 641.3 | 1973.4 | 601.6 |   |   |   |   |
| L4 | PS | 392.3 | 569.5 | 395.4 | 590.9 | 1319.5 | 598.4 | 2092.9 | 591.2 |   |   |   |   |
| L4 | AI | 285 | 693.2 | 297.8 | 704.4 | 1244 | 728 | 1984.9 | 695.1 |   |   |   |   |
| L4 | PI | 413.1 | 665.8 | 414.4 | 679.1 | 1354.6 | 680.9 | 2103.5 | 680.8 |   |   |   |   |
| L5 | AS | 314.4 | 713.6 | 324.4 | 722.2 | 1275.4 | 736.7 | 2009.6 | 715.5 |   |   |   |   |
| L5 | PS | 440.9 | 673.2 | 441.1 | 685.4 | 1386.8 | 685.1 | 2127.8 | 685 |   |   |   |   |
| L5 | AI | 355.3 | 810.7 | 362.6 | 810.6 | 1324.2 | 819.2 | 2042.4 | 806.8 |   |   |   |   |
| L5 | PI | 477.5 | 759.6 | 475 | 763.8 | 1428.9 | 758.4 | 2157 | 766.3 |   |   |   |   |
| S1 | AS | 388.3 | 848.6 | 392.4 | 845.3 | 1355.1 | 849.1 | 2071.1 | 842.9 |   |   |   |   |
| S1 | PS | 492.3 | 772 | 487.8 | 774.8 | 1444.3 | 771.2 | 2169 | 776.7 |   |   |   |   |

**Sheet: Vasquez**

| Vasquez, Mark. MRN 0502286. PA standing scoliosis film |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Angles need no magnification correction. Tilt is the endplate slope on the image; + means the image-right end is lower. |   |   |   |   |   |   |   |
| Accession |   | PB25-149022 | PB25-149022 | EB26-004529 | EB26-004529 |   |   |
| View |   | PA STANDING | PA STANDING | PA STANDING | PA STANDING |   |   |
| Study date |   | 8 Jul 2025 | 8 Jul 2025 | 16 Mar 2026 | 16 Mar 2026 |   |   |
|   |   | Magnification | 1.1159 | Magnification | 1.1227 |   |   |
|   |   | mm/px in patient | 0.4481 | mm/px in patient | 0.4454 |   |   |
| A. Curve size and side |   |   |   |   |   |   |   |
| Measurement | Unit | 8 Jul 2025 | 16 Mar 2026 | Change | Note |   |   |
| Cobb angle, T5 upper to T12 lower (like for like) | degrees | 22.9755 | 32.8398 | 9.8644 | Same end vertebrae as the 2025 report (23 degrees). Use this one. |   |   |
| Cobb angle, T6 upper to T11 lower | degrees | 18.5597 | 25.1964 | 6.6367 | The preliminary read used these in 2026 (25 degrees) against T5 to T12 in 2025. Not like for like. |   |   |
| Largest Cobb angle any pair of levels gives (T3-T8 upper, T9-L2 lower) | degrees | 22.9755 | 32.8398 | 9.8644 | Check: T5 and T12 are the most tilted on both films, so they are the right end vertebrae. |   |   |
| Most tilted upper vertebra | level | T5 | T5 |   |   |   |   |
| Most tilted lower vertebra | level | T12 | T12 |   |   |   |   |
| T8 offset from the T1 to L5 midpoint, + = toward image right | px | -33.725 | 49.25 |   | The curve bows to image left in 2025 and image right in 2026. |   |   |
| L marker sits on | image side | left | right |   | The two departments display the film mirror-image to each other. Image is 640 px wide. |   |   |
| Convex toward the patient's | side | LEFT | LEFT |   | Left on both. Heart apex and stomach gas sit on the L side on both films, and the rib hump is on the left. |   |   |
| B. Interval and growth |   |   |   |   |   |   |   |
| Measurement | Unit | 8 Jul 2025 | 16 Mar 2026 | Change | Note |   |   |
| Date |   | 2025-07-08 | 2026-03-16 | 251 |   |   |   |
| Standing height | cm | 151 | 157.6 | 6.6 | Chart growth table |   |   |
| Height velocity | cm/year |   |   | 9.6042 | In the range of the adolescent growth spurt (boys peak around 9 to 10 cm/year). |   |   |
| Curve progression rate | degrees/month |   |   | 1.1963 |   |   |   |
| Age at film | years | 12.0794 | 12.7666 |   |   |   |   |
| Usual reading error for a Cobb angle between films is about 5 degrees. A like-for-like change above that is counted as real progression. |   |   |   |   |   |   |   |
| Bracing is usually considered from about 25 degrees with growth left. That decision belongs to the spine surgeon, after the MRI. |   |   |   |   |   |   |   |
| C. Endplate tilt by level |   |   |   |   |   |   |   |
| Level |   | 2025 upper (deg) | 2025 lower (deg) | 2026 upper (deg) | 2026 lower (deg) | 2025 body centre x (px) | 2026 body centre x (px) |
| T1 |   | 2.9407 | 2.4639 | -4.0521 | -4.0789 | 317.475 | 323.95 |
| T2 |   | 4.1006 | 4.5905 | -7.3108 | -6.8628 | 315.35 | 327.5 |
| T3 |   | 6.6907 | 7.0284 | -10.0875 | -9.7217 | 311.525 | 333.275 |
| T4 |   | 9.7786 | 8.7288 | -13.7995 | -12.3061 | 306.55 | 340.375 |
| T5 |   | 11.5097 | 10.516 | -17.27 | -15.3028 | 300.175 | 349.925 |
| T6 |   | 9.885 | 9.0072 | -13.0266 | -11.5177 | 293.95 | 358.875 |
| T7 |   | 6.4609 | 4.9697 | -8.8646 | -7.5258 | 289.45 | 365.5 |
| T8 |   | 3.2978 | 1.9162 | -2.9228 | -2.2659 | 286.95 | 368.65 |
| T9 |   | -0.9191 | -2.2497 | 2.4639 | 3.3549 | 287.125 | 368.525 |
| T10 |   | -4.2473 | -5.896 | 7.4885 | 8.1703 | 290 | 363.9 |
| T11 |   | -7.5449 | -8.6747 | 11.0817 | 12.1697 | 295.275 | 355.85 |
| T12 |   | -9.7975 | -11.4658 | 14.7 | 15.5698 | 303.025 | 344.3 |
| L1 |   | -9.532 | -9.1864 | 11.981 | 12.282 | 311.725 | 331.925 |
| L2 |   | -6.3579 | -6.0175 | 8.3163 | 8.1081 | 318.625 | 322.35 |
| L3 |   | -3.3256 | -2.4862 | 4.1903 | 3.4616 | 322.375 | 316.825 |
| L4 |   | -1.1088 | -0.8848 | 0.4964 | 1.133 | 324 | 315.025 |
| L5 |   | -0.0705 | -0.1425 | -0.3398 | -0.5476 | 323.875 | 314.85 |
| Source points (pulled from the Points sheet) |   |   |   |   |   |   |   |
| Level | Point | x\_px | y\_px | x\_px | y\_px |   |   |
| T1 | SL | 289.1 | 249.7 | 292.6 | 227 |   |   |
| T1 | SR | 347.5 | 252.7 | 353.3 | 222.7 |   |   |
| T1 | IL | 287.6 | 277.2 | 294.8 | 254.7 |   |   |
| T1 | IR | 345.7 | 279.7 | 355.1 | 250.4 |   |   |
| T2 | SL | 289.3 | 282.7 | 297.3 | 263 |   |   |
| T2 | SR | 343.7 | 286.6 | 354.2 | 255.7 |   |   |
| T2 | IL | 286.8 | 310.1 | 301 | 291.7 |   |   |
| T2 | IR | 341.6 | 314.5 | 357.5 | 284.9 |   |   |
| T3 | SL | 287.2 | 315.6 | 304.1 | 299.2 |   |   |
| T3 | SR | 339.2 | 321.7 | 357.5 | 289.7 |   |   |
| T3 | IL | 284.3 | 343.5 | 308.9 | 328.6 |   |   |
| T3 | IR | 335.4 | 349.8 | 362.6 | 319.4 |   |   |
| T4 | SL | 283.9 | 347.8 | 311.1 | 335.9 |   |   |

… (55 more rows in the original file)

**Sheet: Point check**

| Are the points and the scale right? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Adult bone does not change width between films. After correcting for magnification, each endplate should measure the same on every view. Uses the points as exported. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Patient | Vertebra (this read) | Endplate | View 1 | View 2 | View 3 | View 4 | View 5 | Median | Largest departure from median | Flag (over 2 mm) | Sum of squares | Views | Prior / current width, at detector | Prior / current width, in patient |
| Bennett | C3 | upper | 15.621 | 15.6386 | 16.071 | 15.7849 | 15.6786 | 15.6786 | 0.3924 | ok | 0.138 | 5 | 1.0832 | 0.972 |
| Bennett | C3 | lower | 15.6107 | 15.9324 | 15.5265 | 15.777 | 15.5323 | 15.6107 | 0.3217 | ok | 0.1231 | 5 | 1.1205 | 1.0054 |
| Bennett | C4 | upper | 15.7207 | 15.8854 | 15.9308 | 16.0472 | 15.7351 | 15.8854 | 0.1646 | ok | 0.0756 | 5 | 1.0997 | 0.9868 |
| Bennett | C4 | lower | 15.8516 | 15.7226 | 15.5492 | 15.8883 | 15.7584 | 15.7584 | 0.2092 | ok | 0.0705 | 5 | 1.1361 | 1.0195 |
| Bennett | C5 | upper | 16.2864 | 16.8089 | 16.5987 | 16.1161 | 16.6516 | 16.5987 | 0.4826 | ok | 0.3208 | 5 | 1.0934 | 0.9812 |
| Bennett | C5 | lower | 16.4721 | 16.5461 | 16.1653 | 16.1769 | 16.8337 | 16.4721 | 0.3615 | ok | 0.3119 | 5 | 1.1356 | 1.019 |
| Bennett | C6 | upper | 16.9976 | 16.5975 | 16.3604 | 16.9008 | 16.324 | 16.5975 | 0.4 | ok | 0.3756 | 5 | 1.1578 | 1.0389 |
| Bennett | C6 | lower | 16.7703 | 16.543 | 16.492 | 16.5242 | 16.6057 | 16.543 | 0.2273 | ok | 0.0489 | 5 | 1.1332 | 1.0169 |
| Bennett | C7 | upper | 16.6805 | 17.2243 | 16.9072 | 16.7242 | 16.9707 | 16.9072 | 0.3171 | ok | 0.1893 | 5 | 1.0995 | 0.9866 |
| Bennett | C7 | lower | 16.9926 | 17.1849 | 16.8933 | 16.9974 | 16.9397 | 16.9926 | 0.1923 | ok | 0.0492 | 5 | 1.121 | 1.0059 |
| Carlson | T11 | upper | 29.7974 | 30.0803 |   |   |   | 29.9388 | 0.1414 | ok | 0.04 | 2 | 1.0907 | 0.9906 |
| Carlson | T11 | lower | 29.8263 | 29.9373 |   |   |   | 29.8818 | 0.0555 | ok | 0.0062 | 2 | 1.097 | 0.9963 |
| Carlson | T12 | upper | 31.0116 | 31.6491 |   |   |   | 31.3304 | 0.3187 | ok | 0.2032 | 2 | 1.0789 | 0.9799 |
| Carlson | T12 | lower | 31.4493 | 31.2936 |   |   |   | 31.3715 | 0.0778 | ok | 0.0121 | 2 | 1.1065 | 1.005 |
| Carlson | L1 | upper | 33.1638 | 33.2993 |   |   |   | 33.2316 | 0.0678 | ok | 0.0092 | 2 | 1.0966 | 0.9959 |
| Carlson | L1 | lower | 32.1451 | 32.2634 |   |   |   | 32.2042 | 0.0592 | ok | 0.007 | 2 | 1.097 | 0.9963 |
| Carlson | L2 | upper | 33.0768 | 33.133 |   |   |   | 33.1049 | 0.0281 | ok | 0.0016 | 2 | 1.0992 | 0.9983 |
| Carlson | L2 | lower | 33.2406 | 33.3579 |   |   |   | 33.2993 | 0.0586 | ok | 0.0069 | 2 | 1.0972 | 0.9965 |
| Carlson | L3 | upper | 33.9774 | 34.0594 |   |   |   | 34.0184 | 0.041 | ok | 0.0034 | 2 | 1.0984 | 0.9976 |
| Carlson | L3 | lower | 33.675 | 34.2937 |   |   |   | 33.9843 | 0.3094 | ok | 0.1914 | 2 | 1.0812 | 0.982 |
| Carlson | L4 | upper | 34.4787 | 34.0081 |   |   |   | 34.2434 | 0.2353 | ok | 0.1107 | 2 | 1.1163 | 1.0138 |
| Carlson | L4 | lower | 34.1354 | 34.4553 |   |   |   | 34.2953 | 0.16 | ok | 0.0512 | 2 | 1.0908 | 0.9907 |
| Carlson | L5 | upper | 34.5003 | 34.6292 |   |   |   | 34.5647 | 0.0645 | ok | 0.0083 | 2 | 1.097 | 0.9963 |
| Porter | L1 | upper | 33.8027 | 34.2153 | 33.6941 | 33.935 |   | 33.8689 | 0.3464 | ok | 0.1519 | 4 | 1.1385 | 0.9879 |
| Porter | L1 | lower | 33.7222 | 33.91 | 33.794 | 34.0973 |   | 33.852 | 0.2453 | ok | 0.0804 | 4 | 1.146 | 0.9945 |
| Porter | L2 | upper | 35.0757 | 35.4592 | 35.439 | 35.2498 |   | 35.3444 | 0.2688 | ok | 0.0974 | 4 | 1.1399 | 0.9892 |
| Porter | L2 | lower | 34.977 | 35.3538 | 35.3142 | 35.1446 |   | 35.2294 | 0.2523 | ok | 0.0894 | 4 | 1.1401 | 0.9893 |
| Porter | L3 | upper | 35.7766 | 35.8961 | 36.1253 | 35.9194 |   | 35.9078 | 0.2175 | ok | 0.0629 | 4 | 1.1485 | 0.9967 |
| Porter | L3 | lower | 35.9709 | 36.272 | 36.1041 | 36.3246 |   | 36.1881 | 0.2172 | ok | 0.0782 | 4 | 1.1428 | 0.9917 |
| Porter | L4 | upper | 36.5577 | 36.5314 | 36.4849 | 36.5754 |   | 36.5446 | 0.0596 | ok | 0.0046 | 4 | 1.1532 | 1.0007 |
| Porter | L4 | lower | 36.5876 | 36.3808 | 36.6546 | 36.4252 |   | 36.5064 | 0.1482 | ok | 0.0508 | 4 | 1.1589 | 1.0057 |
| Porter | L5 | upper | 37.0895 | 37.3112 | 37.4348 | 32.096 |   | 37.2004 | 5.1044 | CHECK | 20.2054 | 4 | 1.1455 | 0.9941 |
| Porter | L5 | lower | 36.9944 | 37.1249 | 36.9174 | 37.0615 |   | 37.028 | 0.1106 | ok | 0.0238 | 4 | 1.1483 | 0.9965 |
| Porter | S1 | upper | 36.0757 | 36.1703 | 36.1107 | 36.0356 |   | 36.0932 | 0.0771 | ok | 0.0098 | 4 | 1.1494 | 0.9974 |
| Endplates flagged |   |   | 1 | One: Porter L5 upper, extension view (view 4). That point is replaced. |   |   |   |   |   |   |   |   |   |   |
| Reading error of a single width (1 SD, mm, flagged row left out) |   |   |   |   |   |   | 0.1902 |   |   |   |   |   |   |   |
| Smallest change that means anything (2.77 x SD, mm) |   |   |   |   |   |   | 0.5269 |   |   |   |   |   |   |   |
| Average prior/current width, at detector (should be 1.00) |   |   |   |   |   |   | 1.118 |   |   |   |   |   |   |   |
| Average prior/current width, in patient (should be 1.00) |   |   |   |   |   |   | 0.9976 |   |   |   |   |   |   |   |
| Views, in order. Bennett: 2022 neutral, 2022 flexion, 2026 neutral, flexion, extension. Carlson: 2023, 2026 lateral. Porter: 2021 neutral, 2026 neutral, flexion, extension. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Carlson pairs use the matched numbering (2023 L2 = 2026 L1). Vasquez is left out: he is growing, so width is not a check, and only angles are used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Acquisition**

| Acquisition data and scale |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to L as exported from the DICOM headers. M to O are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Patient | MRN | Accession | Study date | View | File | kVp | mAs | Source to detector (mm) | Source to patient (mm) | Imager pixel spacing (mm/px, at detector) | Detector | Key | Magnification = SDD / SOD | Scale in the patient (mm/px) = spacing / magnification |
| Bennett, Bernice | 0448127 | PB22-118406 | 2022-05-19 | LAT NEUTRAL | Bennett\_Cspine\_2022-05-19.jpg | 72 | 12.5 | 1000 | 787 | 0.22 | CR cassette 35x43 | PB22-118406\|LAT NEUTRAL | 1.2706 | 0.1731 |
| Bennett, Bernice | 0448127 | PB22-118406 | 2022-05-19 | LAT FLEXION | Bennett\_Cspine\_2022-05-19.jpg | 72 | 12.5 | 1000 | 787 | 0.22 | CR cassette 35x43 | PB22-118406\|LAT FLEXION | 1.2706 | 0.1731 |
| Bennett, Bernice | 0448127 | EB26-004471 | 2026-03-12 | LAT NEUTRAL | Bennett\_Cspine\_2026-03-12.jpg | 75 | 8 | 1830 | 1605 | 0.2 | DR wall stand | EB26-004471\|LAT NEUTRAL | 1.1402 | 0.1754 |
| Bennett, Bernice | 0448127 | EB26-004471 | 2026-03-12 | LAT FLEXION | Bennett\_Cspine\_2026-03-12.jpg | 75 | 8.4 | 1830 | 1605 | 0.2 | DR wall stand | EB26-004471\|LAT FLEXION | 1.1402 | 0.1754 |
| Bennett, Bernice | 0448127 | EB26-004471 | 2026-03-12 | LAT EXTENSION | Bennett\_Cspine\_2026-03-12.jpg | 75 | 8.2 | 1830 | 1605 | 0.2 | DR wall stand | EB26-004471\|LAT EXTENSION | 1.1402 | 0.1754 |
| Carlson, Nadia | 0391560 | PB23-207915 | 2023-06-27 | AP | Carlson\_Lspine\_2023-06-27.jpg | 78 | 32 | 1000 | 870 | 0.37 | CR cassette 35x43 | PB23-207915\|AP | 1.1494 | 0.3219 |
| Carlson, Nadia | 0391560 | PB23-207915 | 2023-06-27 | LATERAL | Carlson\_Lspine\_2023-06-27.jpg | 88 | 56 | 1000 | 770 | 0.37 | CR cassette 35x43 | PB23-207915\|LATERAL | 1.2987 | 0.2849 |
| Carlson, Nadia | 0391560 | EB26-004498 | 2026-03-13 | AP | Carlson\_Lspine\_2026-03-13.jpg | 78 | 25 | 1150 | 1030 | 0.36 | DR wall stand | EB26-004498\|AP | 1.1165 | 0.3224 |
| Carlson, Nadia | 0391560 | EB26-004498 | 2026-03-13 | LATERAL | Carlson\_Lspine\_2026-03-13.jpg | 88 | 45 | 1150 | 975 | 0.36 | DR wall stand | EB26-004498\|LATERAL | 1.1795 | 0.3052 |
| Porter, Harold | 0417733 | PB21-061288 | 2021-02-09 | LAT NEUTRAL | Porter\_Lspine\_2021-02-09.jpg | 90 | 63 | 1000 | 735 | 0.38 | CR cassette 35x43 | PB21-061288\|LAT NEUTRAL | 1.3605 | 0.2793 |
| Porter, Harold | 0417733 | EB26-004516 | 2026-03-16 | LAT NEUTRAL | Porter\_Lspine\_2026-03-16.jpg | 90 | 50 | 1830 | 1550 | 0.36 | DR wall stand | EB26-004516\|LAT NEUTRAL | 1.1806 | 0.3049 |
| Porter, Harold | 0417733 | EB26-004516 | 2026-03-16 | LAT FLEXION | Porter\_Lspine\_2026-03-16.jpg | 90 | 56 | 1830 | 1550 | 0.36 | DR wall stand | EB26-004516\|LAT FLEXION | 1.1806 | 0.3049 |
| Porter, Harold | 0417733 | EB26-004516 | 2026-03-16 | LAT EXTENSION | Porter\_Lspine\_2026-03-16.jpg | 90 | 50 | 1830 | 1550 | 0.36 | DR wall stand | EB26-004516\|LAT EXTENSION | 1.1806 | 0.3049 |
| Vasquez, Mark | 0502286 | PB25-149022 | 2025-07-08 | PA STANDING | Vasquez\_Scoliosis\_2025-07-08.jpg | 80 | 20 | 1830 | 1640 | 0.5 | DR stitched 43x91 | PB25-149022\|PA STANDING | 1.1159 | 0.4481 |
| Vasquez, Mark | 0502286 | EB26-004529 | 2026-03-16 | PA STANDING | Vasquez\_Scoliosis\_2026-03-16.jpg | 80 | 18 | 1830 | 1630 | 0.5 | DR stitched 43x91 | EB26-004529\|PA STANDING | 1.1227 | 0.4454 |

**Sheet: Points**

| Points used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns B to H are the export, unaltered. K and L feed every calculation: the export, or the replacement where column I says Y. Set I to N to go back to the export. |   |   |   |   |   |   |   |   |   |   |   |
| Key | Accession | Study date | View | Level (as labelled) | Point | x\_px exported | y\_px exported | Replaced? (Y/N) | Reason | x\_px used | y\_px used |
| PB22-118406\|LAT NEUTRAL\|Skull\|HARD\_PALATE | PB22-118406 | 2022-05-19 | LAT NEUTRAL | Skull | HARD\_PALATE | 150.3 | 121.7 |   |   | 150.3 | 121.7 |
| PB22-118406\|LAT NEUTRAL\|Skull\|OCCIPUT\_LOW | PB22-118406 | 2022-05-19 | LAT NEUTRAL | Skull | OCCIPUT\_LOW | 576.8 | 101.4 |   |   | 576.8 | 101.4 |
| PB22-118406\|LAT NEUTRAL\|C2\|DENS\_TIP | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C2 | DENS\_TIP | 327 | 105.4 |   |   | 327 | 105.4 |
| PB22-118406\|LAT NEUTRAL\|C1\|C1\_ANT\_POST | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C1 | C1\_ANT\_POST | 274.6 | 162.4 |   |   | 274.6 | 162.4 |
| PB22-118406\|LAT NEUTRAL\|C2\|DENS\_ANT | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C2 | DENS\_ANT | 303.9 | 158.9 |   |   | 303.9 | 158.9 |
| PB22-118406\|LAT NEUTRAL\|C2\|DENS\_POST | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C2 | DENS\_POST | 365.9 | 151.8 |   |   | 365.9 | 151.8 |
| PB22-118406\|LAT NEUTRAL\|C1\|C1\_POST\_ANT | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C1 | C1\_POST\_ANT | 434.8 | 143.2 |   |   | 434.8 | 143.2 |
| PB22-118406\|LAT NEUTRAL\|C1\|C1\_ANT\_CTR | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C1 | C1\_ANT\_CTR | 254.6 | 164.3 |   |   | 254.6 | 164.3 |
| PB22-118406\|LAT NEUTRAL\|C1\|C1\_POST\_CTR | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C1 | C1\_POST\_CTR | 454.9 | 139.8 |   |   | 454.9 | 139.8 |
| PB22-118406\|LAT NEUTRAL\|C2\|C2\_RING | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C2 | C2\_RING | 349.5 | 244 |   |   | 349.5 | 244 |
| PB22-118406\|LAT NEUTRAL\|C2\|C2\_INF\_MID | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C2 | C2\_INF\_MID | 350.1 | 306.3 |   |   | 350.1 | 306.3 |
| PB22-118406\|LAT NEUTRAL\|C3\|AS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C3 | AS | 313.4 | 347.2 |   |   | 313.4 | 347.2 |
| PB22-118406\|LAT NEUTRAL\|C3\|PS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C3 | PS | 402.1 | 330.7 |   |   | 402.1 | 330.7 |
| PB22-118406\|LAT NEUTRAL\|C3\|AI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C3 | AI | 321.8 | 423.9 |   |   | 321.8 | 423.9 |
| PB22-118406\|LAT NEUTRAL\|C3\|PI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C3 | PI | 411.2 | 412.2 |   |   | 411.2 | 412.2 |
| PB22-118406\|LAT NEUTRAL\|C4\|AS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C4 | AS | 329.9 | 451.4 |   |   | 329.9 | 451.4 |
| PB22-118406\|LAT NEUTRAL\|C4\|PS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C4 | PS | 419.5 | 436.7 |   |   | 419.5 | 436.7 |
| PB22-118406\|LAT NEUTRAL\|C4\|AI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C4 | AI | 342.7 | 527.7 |   |   | 342.7 | 527.7 |
| PB22-118406\|LAT NEUTRAL\|C4\|PI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C4 | PI | 433 | 512.6 |   |   | 433 | 512.6 |
| PB22-118406\|LAT NEUTRAL\|C5\|AS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C5 | AS | 350.4 | 554.6 |   |   | 350.4 | 554.6 |
| PB22-118406\|LAT NEUTRAL\|C5\|PS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C5 | PS | 442.4 | 535 |   |   | 442.4 | 535 |
| PB22-118406\|LAT NEUTRAL\|C5\|AI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C5 | AI | 363.4 | 627.6 |   |   | 363.4 | 627.6 |
| PB22-118406\|LAT NEUTRAL\|C5\|PI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C5 | PI | 456.8 | 609.5 |   |   | 456.8 | 609.5 |
| PB22-118406\|LAT NEUTRAL\|C6\|AS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C6 | AS | 368.7 | 647 |   |   | 368.7 | 647 |
| PB22-118406\|LAT NEUTRAL\|C6\|PS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C6 | PS | 464.6 | 626 |   |   | 464.6 | 626 |
| PB22-118406\|LAT NEUTRAL\|C6\|AI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C6 | AI | 383.2 | 722.4 |   |   | 383.2 | 722.4 |
| PB22-118406\|LAT NEUTRAL\|C6\|PI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C6 | PI | 477.8 | 701.6 |   |   | 477.8 | 701.6 |
| PB22-118406\|LAT NEUTRAL\|C7\|AS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C7 | AS | 388.5 | 750.5 |   |   | 388.5 | 750.5 |
| PB22-118406\|LAT NEUTRAL\|C7\|PS | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C7 | PS | 481.7 | 726.1 |   |   | 481.7 | 726.1 |
| PB22-118406\|LAT NEUTRAL\|C7\|AI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C7 | AI | 407.8 | 831.2 |   |   | 407.8 | 831.2 |
| PB22-118406\|LAT NEUTRAL\|C7\|PI | PB22-118406 | 2022-05-19 | LAT NEUTRAL | C7 | PI | 503.4 | 809 |   |   | 503.4 | 809 |
| PB22-118406\|LAT FLEXION\|Skull\|HARD\_PALATE | PB22-118406 | 2022-05-19 | LAT FLEXION | Skull | HARD\_PALATE | 947.5 | 264.2 |   |   | 947.5 | 264.2 |
| PB22-118406\|LAT FLEXION\|Skull\|OCCIPUT\_LOW | PB22-118406 | 2022-05-19 | LAT FLEXION | Skull | OCCIPUT\_LOW | 1327.5 | 63.9 |   |   | 1327.5 | 63.9 |
| PB22-118406\|LAT FLEXION\|C2\|DENS\_TIP | PB22-118406 | 2022-05-19 | LAT FLEXION | C2 | DENS\_TIP | 1114 | 165.2 |   |   | 1114 | 165.2 |
| PB22-118406\|LAT FLEXION\|C1\|C1\_ANT\_POST | PB22-118406 | 2022-05-19 | LAT FLEXION | C1 | C1\_ANT\_POST | 1075.8 | 242.3 |   |   | 1075.8 | 242.3 |
| PB22-118406\|LAT FLEXION\|C2\|DENS\_ANT | PB22-118406 | 2022-05-19 | LAT FLEXION | C2 | DENS\_ANT | 1111.4 | 224.3 |   |   | 1111.4 | 224.3 |
| PB22-118406\|LAT FLEXION\|C2\|DENS\_POST | PB22-118406 | 2022-05-19 | LAT FLEXION | C2 | DENS\_POST | 1166.9 | 194.8 |   |   | 1166.9 | 194.8 |
| PB22-118406\|LAT FLEXION\|C1\|C1\_POST\_ANT | PB22-118406 | 2022-05-19 | LAT FLEXION | C1 | C1\_POST\_ANT | 1219.8 | 168.3 |   |   | 1219.8 | 168.3 |
| PB22-118406\|LAT FLEXION\|C1\|C1\_ANT\_CTR | PB22-118406 | 2022-05-19 | LAT FLEXION | C1 | C1\_ANT\_CTR | 1058.5 | 252.3 |   |   | 1058.5 | 252.3 |
| PB22-118406\|LAT FLEXION\|C1\|C1\_POST\_CTR | PB22-118406 | 2022-05-19 | LAT FLEXION | C1 | C1\_POST\_CTR | 1236.5 | 157.4 |   |   | 1236.5 | 157.4 |
| PB22-118406\|LAT FLEXION\|C2\|C2\_RING | PB22-118406 | 2022-05-19 | LAT FLEXION | C2 | C2\_RING | 1184.9 | 287.8 |   |   | 1184.9 | 287.8 |
| PB22-118406\|LAT FLEXION\|C2\|C2\_INF\_MID | PB22-118406 | 2022-05-19 | LAT FLEXION | C2 | C2\_INF\_MID | 1207.8 | 346.8 |   |   | 1207.8 | 346.8 |
| PB22-118406\|LAT FLEXION\|C3\|AS | PB22-118406 | 2022-05-19 | LAT FLEXION | C3 | AS | 1187.7 | 395.1 |   |   | 1187.7 | 395.1 |
| PB22-118406\|LAT FLEXION\|C3\|PS | PB22-118406 | 2022-05-19 | LAT FLEXION | C3 | PS | 1267.4 | 352.6 |   |   | 1267.4 | 352.6 |
| PB22-118406\|LAT FLEXION\|C3\|AI | PB22-118406 | 2022-05-19 | LAT FLEXION | C3 | AI | 1218.4 | 464.5 |   |   | 1218.4 | 464.5 |
| PB22-118406\|LAT FLEXION\|C3\|PI | PB22-118406 | 2022-05-19 | LAT FLEXION | C3 | PI | 1301.7 | 425.4 |   |   | 1301.7 | 425.4 |
| PB22-118406\|LAT FLEXION\|C4\|AS | PB22-118406 | 2022-05-19 | LAT FLEXION | C4 | AS | 1234.6 | 487.9 |   |   | 1234.6 | 487.9 |
| PB22-118406\|LAT FLEXION\|C4\|PS | PB22-118406 | 2022-05-19 | LAT FLEXION | C4 | PS | 1317.6 | 448.8 |   |   | 1317.6 | 448.8 |
| PB22-118406\|LAT FLEXION\|C4\|AI | PB22-118406 | 2022-05-19 | LAT FLEXION | C4 | AI | 1265.6 | 554.9 |   |   | 1265.6 | 554.9 |
| PB22-118406\|LAT FLEXION\|C4\|PI | PB22-118406 | 2022-05-19 | LAT FLEXION | C4 | PI | 1349.6 | 520.4 |   |   | 1349.6 | 520.4 |
| PB22-118406\|LAT FLEXION\|C5\|AS | PB22-118406 | 2022-05-19 | LAT FLEXION | C5 | AS | 1282.3 | 580.3 |   |   | 1282.3 | 580.3 |
| PB22-118406\|LAT FLEXION\|C5\|PS | PB22-118406 | 2022-05-19 | LAT FLEXION | C5 | PS | 1370.3 | 539.3 |   |   | 1370.3 | 539.3 |
| PB22-118406\|LAT FLEXION\|C5\|AI | PB22-118406 | 2022-05-19 | LAT FLEXION | C5 | AI | 1311.8 | 645.7 |   |   | 1311.8 | 645.7 |
| PB22-118406\|LAT FLEXION\|C5\|PI | PB22-118406 | 2022-05-19 | LAT FLEXION | C5 | PI | 1399.7 | 608.2 |   |   | 1399.7 | 608.2 |
| PB22-118406\|LAT FLEXION\|C6\|AS | PB22-118406 | 2022-05-19 | LAT FLEXION | C6 | AS | 1319.7 | 661.3 |   |   | 1319.7 | 661.3 |
| PB22-118406\|LAT FLEXION\|C6\|PS | PB22-118406 | 2022-05-19 | LAT FLEXION | C6 | PS | 1409.1 | 626.7 |   |   | 1409.1 | 626.7 |
| PB22-118406\|LAT FLEXION\|C6\|AI | PB22-118406 | 2022-05-19 | LAT FLEXION | C6 | AI | 1348.4 | 734 |   |   | 1348.4 | 734 |

… (376 more rows in the original file)

**Sheet: Reader points**

| Points and readings added at final read |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Not in the technologist export. Read off the same JPEGs, same pixel origin (top left). Re-read these yourself before relying on them. |   |   |   |   |   |   |   |
| Key | Accession | View | Structure | Point | x\_px | y\_px | How it was placed |
| Replacement point |   |   |   |   |   |   |   |
| EB26-004516\|LAT EXTENSION\|L5\|PS | EB26-004516 | LAT EXTENSION | L5 | PS | 2127.8 | 685 | Posterior corner of L5 upper endplate, re-read at 4x. Replaces exported 2111.8, 690.3. |
| Added points |   |   |   |   |   |   |   |
| PB21-061288\|LAT NEUTRAL\|AORTA\|ANT\_WALL | PB21-061288 | LAT NEUTRAL | AORTA | ANT\_WALL | 117.3 | 496 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| PB21-061288\|LAT NEUTRAL\|AORTA\|POST\_WALL | PB21-061288 | LAT NEUTRAL | AORTA | POST\_WALL | 239.2 | 495 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| PB21-061288\|LAT NEUTRAL\|AORTA\|ANT\_OUTER | PB21-061288 | LAT NEUTRAL | AORTA | ANT\_OUTER | 113 | 496 | Outer edge of the same wall line at half its brightness. |
| PB21-061288\|LAT NEUTRAL\|AORTA\|POST\_OUTER | PB21-061288 | LAT NEUTRAL | AORTA | POST\_OUTER | 244 | 495 | Outer edge of the same wall line at half its brightness. |
| PB21-061288\|LAT NEUTRAL\|AORTA\|ANT\_NECK | PB21-061288 | LAT NEUTRAL | AORTA | ANT\_NECK | 183.1 | 288 | Top of the traced segment, where the aorta is still normal width. |
| PB21-061288\|LAT NEUTRAL\|AORTA\|POST\_NECK | PB21-061288 | LAT NEUTRAL | AORTA | POST\_NECK | 249.2 | 291 | Top of the traced segment, where the aorta is still normal width. |
| EB26-004516\|LAT NEUTRAL\|AORTA\|ANT\_WALL | EB26-004516 | LAT NEUTRAL | AORTA | ANT\_WALL | 110.2 | 522 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| EB26-004516\|LAT NEUTRAL\|AORTA\|POST\_WALL | EB26-004516 | LAT NEUTRAL | AORTA | POST\_WALL | 254.2 | 516 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| EB26-004516\|LAT NEUTRAL\|AORTA\|ANT\_OUTER | EB26-004516 | LAT NEUTRAL | AORTA | ANT\_OUTER | 107 | 522 | Outer edge of the same wall line at half its brightness. |
| EB26-004516\|LAT NEUTRAL\|AORTA\|POST\_OUTER | EB26-004516 | LAT NEUTRAL | AORTA | POST\_OUTER | 259 | 516 | Outer edge of the same wall line at half its brightness. |
| EB26-004516\|LAT NEUTRAL\|AORTA\|ANT\_NECK | EB26-004516 | LAT NEUTRAL | AORTA | ANT\_NECK | 202 | 330 | Top of the traced segment, where the aorta is still normal width. |
| EB26-004516\|LAT NEUTRAL\|AORTA\|POST\_NECK | EB26-004516 | LAT NEUTRAL | AORTA | POST\_NECK | 264 | 334 | Top of the traced segment, where the aorta is still normal width. |
| EB26-004516\|LAT FLEXION\|AORTA\|ANT\_WALL | EB26-004516 | LAT FLEXION | AORTA | ANT\_WALL | 1026.3 | 592 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| EB26-004516\|LAT FLEXION\|AORTA\|POST\_WALL | EB26-004516 | LAT FLEXION | AORTA | POST\_WALL | 1165.2 | 553.5 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| EB26-004516\|LAT EXTENSION\|AORTA\|ANT\_WALL | EB26-004516 | LAT EXTENSION | AORTA | ANT\_WALL | 1818.9 | 485.5 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| EB26-004516\|LAT EXTENSION\|AORTA\|POST\_WALL | EB26-004516 | LAT EXTENSION | AORTA | POST\_WALL | 1963.9 | 490.5 | Centre of the calcified wall line, traced every 2 px. Pair shown is the widest, taken square to the posterior wall. |
| PB25-149022\|PA STANDING\|MARKER\|L | PB25-149022 | PA STANDING | MARKER | L | 53 | 145 | Centre of the L side marker. Falls on image left. |
| EB26-004529\|PA STANDING\|MARKER\|L | EB26-004529 | PA STANDING | MARKER | L | 589 | 144 | Centre of the L side marker. Falls on image right. |
| Carlson, pedicle rings on the AP view (present or absent by eye) |   |   |   |   |   |   |   |
| Vertebra (this read) | 2023 label | 27 Jun 2023 patient right | 27 Jun 2023 patient left | 13 Mar 2026 patient right | 13 Mar 2026 patient left |   |   |
| T12 | L1 | present | present | present | present |   |   |
| L1 | L2 | present | present | present | present |   |   |
| L2 | L3 | present | present | present | present |   |   |
| L3 | L4 | present | present | present | ABSENT |   |   |
| L4 | L5 | present | present | present | present |   |   |
| L5 (sacralised) | S1 | present | present | present | present |   |   |
| Patient left is on the right of the image on both AP views (L marker). |   |   |   |   |   |   |   |

## Final\_Film\_Reads\_2026-03-17.docx

[Open the file](output/Final_Film_Reads_2026-03-17.docx) · Word document, 1.9 MB

#### Phone list: four patients booked for Thursday 19 March 2026

For Lori Kennedy, DC. From Samir Wells, DC. 17 March 2026.

**No manual care on Thursday for any of the four. Phone Harold Porter first, now: he needs an emergency department today.** Miguel’s preliminary reads had all four starting some care on Thursday, so each call changes what they were expecting.

[TABLE]

**Also today:** phone the PCP for the first three. Send the films and the final read with each referral. Do not wait for contract radiology, which is running nine working days.

**Not in the folder:** phone numbers, emergency contacts and PCP names. Pull Harold Porter’s number first and phone him while the rest are being found.

#### Final film read: Harold Porter

DOB 18 April 1954. MRN 0417733. To: primary care provider (name to be added). Final read by Samir Wells, DC, 17 March 2026. Preliminary read by Miguel Campbell, DC, 16 March 2026.

| **Abdominal aortic aneurysm with new pain. Emergency department today.** Release: R4, no manual care. |
|-------------------------------------------------------------------------------------------------------|

##### Study

Lumbar spine, lateral neutral, flexion and extension, 16 March 2026, accession EB26-004516. Compared with a single lateral view, 9 February 2021, Potomac Basin Imaging, accession PB21-061288. Adequate for alignment and for the calcified aortic walls. There is no front view on either date. The two films were shot at different distances, so every length here is corrected for magnification and will be smaller than one taken straight off the film.

##### Findings

| **Measurement**                                                    | **9 Feb 2021** | **16 Mar 2026** | **Usual limit**              |
|--------------------------------------------------------------------|----------------|-----------------|------------------------------|
| **Widest abdominal aorta, between the calcified walls, at mid L3** | **34 mm**      | **44 mm**       | 30 mm or more is an aneurysm |
| Same, outer edge to outer edge                                     | 37 mm          | 46 mm           |                              |
| Aorta above the bulge, at L1-2                                     | 18 mm          | 19 mm           |                              |
| L4 forward slip on L5, neutral                                     | 6.8 mm (18%)   | 7.2 mm (19%)    | Over 25% is grade 2          |
| L4 slip in flexion / extension                                     | not taken      | 8.4 / 6.9 mm    |                              |
| Motion at L4-5, flexion to extension                               | not taken      | **1.5 mm**      | Over 4.5 mm is unstable      |
| L4-5 disc height, front / back                                     | 7.9 / 4.3 mm   | 7.6 / 4.3 mm    |                              |

- **Soft tissues:** the front and back walls of the aorta are both outlined by calcium from L2 to L4. The front wall bulges forward and is widest at mid L3. All three 2026 views give 44 mm.

- **Alignment:** grade 1 degenerative slip of L4 on L5. No other slip.

- **Bone:** no fracture or destructive change seen. Vertebral heights are kept.

- **Joints and discs:** narrowing at L4-5 with facet arthritis. Other discs are kept.

(picture: Two lateral lumbar films. Calcified aortic walls 34 mm apart in 2021 and 44 mm apart in 2026.)

**Figure 1.** Same scale on both sides. The aorta at mid L3 (red) has widened by about 10 mm. The green arrows show normal width just above.

##### Comparison

**Changed:** the aneurysm has grown about 10 mm in five years. It was already 34 mm in 2021. That report described calcification but not the width. **Not changed:** the L4-5 slip, the L4-5 disc height and the vertebral heights.

##### Impression

1\. **Abdominal aortic aneurysm, about 4.4 cm on film, enlarging, with new pain. Treat as a symptomatic aneurysm, possibly leaking, until a CT shows otherwise.** This is the most serious explanation for the current flare and the one that fits best. The pain began at rest on 7 March, is constant, reaches the left groin and is not eased by sitting, leaning or lying down. Lumbar movement and palpation do not reproduce it. He is a former heavy smoker with BP 162/94, off amlodipine for about three weeks. His father collapsed and died at 70 of “something burst in his belly,” and his brother had “a stent put in below the heart.”

2\. **Grade 1 degenerative slip at L4-5, long-standing and not unstable.** It explains his usual pain on standing and walking. It does not explain this flare.

3\. **Ruled out as far as films can:** fracture, and instability at L4-5. **Not ruled out:** a leak or rupture, the true widest diameter, or extension into the pelvic arteries. A clean urine test, hemoglobin of 13.9 and normal foot pulses do not exclude a leak.

##### Release

**R4, not a candidate: no manual care, refer.** Covers the whole spine and pelvis, and includes flexion-distraction and any brace that presses on the abdomen. Can be looked at again only after vascular surgery has cleared him.

##### Action

| **What**                                                                                                      | **Who**                                                          | **When**                      |
|---------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|-------------------------------|
| Emergency department with vascular surgery, by ambulance. CT angiogram of the abdomen and pelvis.             | We phone the patient, doctor to patient, and phone the ED ahead. | Now, 17 March                 |
| Blood pressure and pain treatment decided in the ED. Amlodipine needs restarting once that team agrees.       | ED, then PCP                                                     | Today, then on discharge      |
| If CT shows no leak: vascular surgery follow-up and a surveillance plan. The L4-5 slip can be revisited then. | PCP and vascular surgery                                         | Set before he leaves hospital |

##### Difference from preliminary

- **The cause of the flare.** The preliminary read noted aortic calcification, also there in 2021, but did not measure across the aorta. The walls are 44 mm apart and were 34 mm.

- **L4-5 is not unstable.** The preliminary figure of 7.8 mm of motion came from one misplaced marker on the extension view. It was put about 5 mm short of the back corner of L5, which makes L5 look narrower on that view than on the other three. With the corner marked correctly, motion is 1.5 mm. Dr. Campbell’s arithmetic was right for the points he was given.

- **The plan.** Brace, flexion-distraction and a six-week wait are withdrawn.

(picture: Flexion and extension films showing slip of 8.4 and 6.9 mm, with the misplaced marker.)

**Figure 2.** The L4 slip in flexion and extension. The red cross is the misplaced marker. The green dot is the true corner.

Final read: Samir Wells, DC Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Final film read: Bernice Bennett

DOB 30 July 1962. MRN 0448127. To: primary care provider (name to be added). Final read by Samir Wells, DC, 17 March 2026. Preliminary read by Miguel Campbell, DC, 16 March 2026.

| **Skull settling onto the upper neck, with signs of spinal cord pressure. Spine surgeon and MRI within 24 to 48 hours.** Release: R4, no manual care. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Study

Cervical spine, lateral neutral, flexion and extension, 12 March 2026, accession EB26-004471. Compared with lateral neutral and flexion, 19 May 2022, Potomac Basin Imaging, accession PB22-118406. C1 to T1 are seen. Adequate. There is no front or open-mouth view, and no extension view in 2022. The two studies were shot at different distances, so every length here is corrected for magnification. That is why these figures are smaller than those in the 2022 report.

##### Findings

| **Measurement (neutral unless stated)**                | **19 May 2022**    | **12 Mar 2026**  | **Abnormal if**      |
|--------------------------------------------------------|--------------------|------------------|----------------------|
| **Dens tip above McGregor’s line (palate to occiput)** | **1.4 mm**         | **11.2 mm**      | over 4.5 mm          |
| **C2 base below McGregor’s line (Redlund-Johnell)**    | **33.6 mm**        | **23.9 mm**      | under 29 mm in women |
| **C1 line to C2 pedicle ring (Ranawat)**               | **15.7 mm**        | **7.9 mm**       | under 13 mm          |
| Level of the C1 front arch on C2 (Clark station)       | I, upper third     | II, middle third | II or III            |
| **Space for the cord behind the dens (PADI)**          | **12.0 mm**        | **11.8 mm**      | under 14 mm          |
| Same, in flexion                                       | 10.2 mm            | 11.8 mm          | under 14 mm          |
| Gap in front of the dens (ADI)                         | 5.1 mm             | 3.0 mm           | over 3 mm            |
| Same, flexion / extension                              | 6.9 mm / not taken | 3.2 / 2.8 mm     | over 3 mm            |
| C5-6 disc height, front / back                         | 3.5 / 3.1 mm       | 3.1 / 2.6 mm     |                      |

- **Alignment:** the skull and C1 have moved down on C2. The front arch of C1 now sits against the middle of C2, not the upper dens. Below C2 no level slips more than 2 mm in any view. The neck is nearly straight, as in 2022.

- **Bone:** mildly thin. No fracture seen.

- **Joints and discs:** mild narrowing and small front spurs at C5-6.

- **Soft tissues:** no swelling in front of the spine.

(picture: Two lateral neck films, 2022 and 2026, with measurements showing the dens has moved up relative to the skull base.)

**Figure 1.** The tip of C2 (red) has gone from 1.4 to 11.2 mm above the skull-base line. C1 has dropped toward the body of C2 (blue). The space for the cord (green) is no better.

##### Comparison

**Changed:** about 10 mm of settling by two separate measures and 8 mm by a third, all normal in 2022 and all abnormal now. The gap in front of the dens is smaller. **Not changed:** the space for the cord in neutral, which was already narrow. C5-6 is within about 0.4 mm, inside reading error.

##### Impression

1\. **Vertical settling of the skull and C1 onto C2 (cranial settling) from rheumatoid arthritis, new since 2022.** This is the likely cause of the headaches at the base of the skull and the heavy-headed feeling that eases when she lies flat.

2\. **Narrow space for the spinal cord at C1-2, 11.8 mm, with signs of cord pressure on examination (probable cervical myelopathy).** Since about Christmas she cannot manage buttons and drops keys, and she has had two near-falls. Grip is 4/5, reflexes are 3+ at the arms and knees, Hoffmann is present on both sides, and she could not complete a tandem walk. Painful knees and hands do not explain these signs.

3\. **C5-6 disc wear, mild and unchanged.** It may add to the neck pain. It does not explain the rest.

4\. **Ruled out as far as films can:** fracture, and an unstable slip below C2. **Not ruled out:** cord compression at C1-2 or C5-6, inflamed tissue behind the dens, and sideways slip at C1-2. Plain films do not show the cord.

##### Release

**R4, not a candidate: no manual care, refer.** Covers every region. No thrust, mobilization or traction to the neck from anyone.

##### Action

| **What**                                                                                                     | **Who**                           | **When**                                                                          |
|--------------------------------------------------------------------------------------------------------------|-----------------------------------|-----------------------------------------------------------------------------------|
| Phone the patient, explain the finding, cancel Thursday.                                                     | Eastern Branch, doctor to patient | Before close, 17 March                                                            |
| Spine surgeon assessment with MRI of the cervical spine and skull base.                                      | PCP and Eastern Branch together   | Within 24 to 48 hours. If not confirmed by midday 18 March, emergency department. |
| Emergency department at once for new weakness, bladder or bowel change, or trouble breathing or swallowing.  | Patient and family, told today    | Any time                                                                          |
| Tell rheumatology. The January visit recorded low disease activity and did not mention the neck.             | PCP                               | This week                                                                         |
| Avoid full neck bending and falls. Warn any anesthetist before intubation. Collar is the surgeon’s decision. | Patient, all clinicians           | From today                                                                        |

##### Difference from preliminary

- **The C1-2 subluxation is worse, not “markedly improved.”** The gap in front of the dens fell from 6.5 to 3.4 mm on the film. Part of that is magnification: corrected, it is 5.1 to 3.0 mm. The rest is because C1 has dropped to a wider part of C2, which fills the gap. This is a known trap in rheumatoid necks, and the gap should not be read without a vertical measurement.

- **“Stable” does not mean safe.** It moves little between flexion and extension because it has settled, not because it has healed.

- **C5-6 is not the main cause.** It has not changed since 2022, and her symptoms are new.

- **The plan.** Clearance for adjusting the occiput, C1-2 and C5-6 is withdrawn.

Final read: Samir Wells, DC Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Final film read: Nadia Carlson

DOB 2 November 1956. MRN 0391560. To: primary care provider (name to be added). Final read by Samir Wells, DC, 17 March 2026. Preliminary read by Miguel Campbell, DC, 16 March 2026.

| **Left L3 pedicle destroyed since 2023, cancer in the bone to be excluded. MRI within 24 to 48 hours.** Release: R3, held. |
|----------------------------------------------------------------------------------------------------------------------------|

##### Study

Lumbar spine, AP and lateral, 13 March 2026, accession EB26-004498. Compared with AP and lateral, 27 June 2023, Potomac Basin Imaging, accession PB23-207915. Adequate, no significant rotation. Lengths are corrected for magnification.

**Numbering matters here.** L5 is joined to the sacrum on both sides. The 2023 report treated it as part of the sacrum and counted up from the disc above it, so its numbers run one too high. This read counts down from the last ribs (T12; the chest film of 14 November 2024 counts twelve pairs). **L3 here was “L4” in 2023, and L1 here was “L2.”** Please quote both on any MRI or biopsy request.

##### Findings

| **Vertebra** | **2023 label** | **2023 front / back mm (ratio)** | **2026 front / back mm (ratio)** | **Left pedicle 2023, then 2026** |
|--------------|----------------|----------------------------------|----------------------------------|----------------------------------|
| T12          | L1             | 23.9 / 25.2 (0.95)               | 24.0 / 25.4 (0.95)               | present, present                 |
| L1           | L2 (old wedge) | 19.4 / 25.4 (0.76)               | 18.5 / 25.2 (0.74)               | present, present                 |
| L2           | L3             | 26.0 / 26.8 (0.97)               | 26.3 / 26.7 (0.99)               | present, present                 |
| **L3**       | **L4**         | 26.9 / 26.7 (1.01)               | 27.0 / 26.6 (1.01)               | **present, ABSENT**              |
| L4           | L5             | 27.8 / 26.5 (1.05)               | 27.0 / 26.5 (1.02)               | present, present                 |

- **Bone:** the ring shadow of the left L3 pedicle is missing on the AP view. Its partner on the right and every neighbor are clear. It was present in 2023. L3 has kept its height. L1 has a front wedge of 26% with healed margins and a small corner spur, and its back wall is straight. No new compression fracture is seen.

- **Alignment:** normal. No slip over 1 mm.

- **Joints and discs:** bridging spur and narrowing at L2-3 (“L3-4” in 2023). L5 joined to the sacrum by broad transverse processes.

- **Soft tissues:** gallbladder clips. Flecks of aortic calcification, too few to measure its width.

(picture: AP lumbar films. Left L3 pedicle ring present in 2023 and absent in 2026.)

**Figure 1.** The pedicles show as paired white rings. The left one at L3 was there in 2023 and is gone now. Current numbering is on the left of each film, 2023 numbering on the right of the older one.

##### Comparison

**Changed:** loss of the left L3 pedicle. **Not changed:** the L1 wedge. Its front-to-back ratio was 0.76 and is 0.74, within the scatter of the normal levels. The L2-3 spur and all other vertebral heights are also the same.

(picture: Lateral lumbar films with the wedged L1 outlined on both dates.)

**Figure 2.** The wedged bone is the same one on both films, directly below the last ribs. It was called L2 in 2023.

##### Impression

1\. **Destruction of the left L3 pedicle, new since June 2023. Metastatic cancer until proven otherwise.** She had breast cancer in 2017. Myeloma or another tumor is possible. This is the likely source of her pain. The tenderness is at the iliac crest level and one segment above, which is L4 and L3. Left thigh ache, positive left femoral stretch, left knee extension 4+/5 and a reduced left knee reflex fit irritation of the L3 or L4 nerve root. Pain wakes her nightly and has built up since late February. Weight is down 12 lb (8%) since September. Alkaline phosphatase is 171 U/L with a normal ALT, hemoglobin 11.2 g/dL, and calcium 10.3 mg/dL, near the upper limit.

2\. **L1 wedge fracture, old and unchanged.** It was there before the fall on 3 February and she is not tender there.

3\. **Disc wear at L2-3, unchanged, and thin bones.** Neither explains the night pain or the nerve signs.

4\. **Ruled out as far as films can:** a new compression fracture, and collapse of L3. **Not ruled out:** a hairline fracture, tumor in the spinal canal or at other levels. Films miss bone loss until it is advanced, so the true extent may be larger.

##### Release

**R3, held: no manual care until a named result is back.** The result is the lumbar MRI, with a medical opinion on it. Covers the whole spine and pelvis, and includes soft tissue and drop-table work.

##### Action

| **What**                                                                                                                          | **Who**                                                    | **When**                          |
|-----------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|-----------------------------------|
| Phone the patient, explain that one bone has changed and needs an urgent scan, cancel Thursday.                                   | Eastern Branch, doctor to patient                          | Before close, 17 March            |
| MRI of the lumbar spine with and without contrast. Whole spine if it can be done in one visit. Creatinine was 0.8 on 24 February. | PCP. If it cannot be booked in time, emergency department. | Within 24 to 48 hours             |
| Oncology referral. Repeat blood count and metabolic panel with albumin, and serum protein electrophoresis with free light chains. | PCP                                                        | Alongside the MRI                 |
| Breast imaging. The last mammogram on file is March 2024.                                                                         | PCP                                                        | After the MRI, on oncology advice |
| Emergency department for increasing leg weakness, saddle numbness, or bladder or bowel change. No lifting or twisting.            | Patient, told today                                        | From today                        |

##### Difference from preliminary

- **The L1 fracture is not new and not the cause.** The preliminary read compared bones by their labels, but the two films are numbered one level apart. It set the 2023 “L1” (T12 here) against today’s L1, so the old wedge seemed to heal at L2 and a new one to appear at L1. Matched bone for bone, every level agrees.

- **The left L3 pedicle is the main finding** and was not in the preliminary read. It shows on the AP view. The measurements came from the lateral view only.

- **The plan.** Soft tissue work and drop-table to L4, L5 and the pelvis next to a weakened bone are withdrawn. The DXA can wait until the MRI is read.

Final read: Samir Wells, DC Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Final film read: Mark Vasquez

DOB 9 June 2013. MRN 0502286. To: primary care provider (name to be added). Final read by Samir Wells, DC, 17 March 2026. Preliminary read by Miguel Campbell, DC, 16 March 2026.

| **Left thoracic curve, 23° to 33° in eight months, with signs that need an MRI. Referral this week.** Release: R3, held. |
|--------------------------------------------------------------------------------------------------------------------------|

##### Study

Spine, single PA standing view, 16 March 2026, accession EB26-004529. Compared with PA standing, 8 July 2025, Potomac Basin Imaging, accession PB25-149022. Adequate. **The two departments display this view as mirror images.** The left-side marker is on the left of the 2025 film and on the right of the 2026 film. Heart and stomach gas confirm both markers are correct.

##### Findings

| **Measurement**                                    | **8 Jul 2025** | **16 Mar 2026** | **Change**             |
|----------------------------------------------------|----------------|-----------------|------------------------|
| **Cobb angle, T5 to T12 (same levels both times)** | **23°**        | **33°**         | **+10°**               |
| Cobb angle, T6 to T11                              | 19°            | 25°             | +7°                    |
| **Side the curve bows toward**                     | **Left**       | **Left**        | none                   |
| Apex                                               | T8-9           | T8-9            | none                   |
| Skeletal maturity (Risser)                         | 0              | 0               | none                   |
| Standing height                                    | 151.0 cm       | 157.6 cm        | +6.6 cm, 9.6 cm a year |

- **Alignment:** one main thoracic curve with smaller balancing curves above and below. T5 and T12 are the most tilted vertebrae on both films.

- **Bone:** twelve rib-bearing and five lumbar vertebrae. No malformed vertebra, and all pedicles are seen. Iliac growth centers have not appeared.

- **Joints and discs:** spaces are even for the curve.

- **Soft tissues:** heart and lungs unremarkable as seen.

(picture: PA spine films 2025 and 2026. Cobb angle 23 degrees then 33 degrees, convex to the patient’s left on both.)

**Figure 1.** Both films as each department displays them. The circled L marks the patient’s left. The curve bows toward it on both.

##### Comparison

**Changed:** the curve is 10° larger over eight months. Reading error between films is about 5°, so this is real. **Not changed:** the side, the apex and the immature skeleton.

##### Impression

1\. **Progressive left thoracic scoliosis, 33°, in a boy who is still growing fast.** A curve this size with growth left usually leads to a discussion of bracing. It is likely to keep increasing.

2\. **The cause is not settled. An idiopathic curve cannot be assumed until an MRI is done.** Four things point to a possible cause in the spinal cord or at the skull base, such as a Chiari malformation or a syrinx: the curve is to the left, when idiopathic thoracic curves are usually to the right; it is progressing quickly; he gets short, sharp headaches at the back of the head when he coughs or laughs; and the abdominal reflexes are missing on the right. Knee reflexes are also brisk at 3+.

3\. **The mid-back ache** after basketball has no bone cause on this film. It may be muscular.

4\. **Ruled out as far as films can:** a malformed vertebra, and a leg-length difference as the cause (the pelvis is level, and the legs measured equal). **Not ruled out:** any problem of the cord or skull base. Films do not show them.

##### Release

**R3, held: no manual care until a named result is back.** The result is the MRI, with a pediatric spine surgeon’s opinion. Covers the whole spine, with the neck most important.

##### Action

| **What**                                                                                                            | **Who**                          | **When**                                        |
|---------------------------------------------------------------------------------------------------------------------|----------------------------------|-------------------------------------------------|
| Phone his mother, explain the finding, cancel Thursday.                                                             | Eastern Branch, doctor to parent | By Wednesday 18 March                           |
| MRI of the whole spine, to include the skull base and brainstem.                                                    | PCP to order                     | Request this week. Scan within about two weeks. |
| Pediatric spine surgeon. Bracing to be decided there, with the MRI in hand. Neurosurgery if the MRI is abnormal.    | PCP to refer                     | Referral by Friday 20 March                     |
| Emergency department for new weakness, unsteady walking, bladder or bowel change, or severe headache with vomiting. | Family, told on the call         | Any time                                        |
| Ordinary activity is fine. No collision sports until the MRI is read. This is a precaution.                         | Family                           | From the call                                   |
| Next spine film in four to six months, not twelve, unless the surgeon sets another date.                            | Spine surgeon                    | By September 2026                               |

##### Difference from preliminary

- **The curve is to the left, not the right.** The 2025 report was correct and not a typing error. The side was read from the image without allowing for the marker. The examination agrees: the rib prominence and the high shoulder are on the left.

- **The curve is progressing.** The preliminary change of 2° compared T6 to T11 now (25°) with T5 to T12 in 2025 (23°). A shorter span gives a smaller angle. On the same levels it is 23° to 33°.

- **The diagnosis is open.** “Adolescent idiopathic scoliosis” can be used only if the MRI is clear.

- **The plan.** Weekly full-spine adjusting and a twelve-month repeat film are withdrawn.

Final read: Samir Wells, DC Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
