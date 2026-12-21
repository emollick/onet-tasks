# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## air\_photo\_library\_notes.docx

[Open the file](inputs/air_photo_library_notes.docx) · Word document, 38 KB

#### Air photo library: notes for whoever builds the index

David Mensah, Corporate Records. Chestnut Street Service Center, basement room B-14. 28 May 2026.

##### What is in the room

Nine missions from 1937 to 1978. They came from St. Anthony Electric, from Carver-Scott Light & Power, and from us after the 1960 merger. The three-letter code on each can is the mission. Exposure numbers run through the whole roll and start over on a new roll, except where the log says otherwise.

The can labels were retyped in 1984 by a summer temp. She worked from the card index, which was already missing cards. The index years in the typed-up flight log are the cards that are left.

##### The 2025 count (inventory_2025.csv)

One row is one thing you can pick up. I barcoded them in shelf order, so the UP- number is the name of the thing.

| Column       | What I put there                                                                   |
|--------------|------------------------------------------------------------------------------------|
| form         | ON original negative, DN duplicate negative, CP contact print, ENL enlargement     |
| size_in      | Size of the image on that item, inches. The 18x18 enlargements are the full frame. |
| edge_marking | What is printed along the film edge. Left blank for paper.                         |
| condition    | 1 good, 2 worn but flat, 3 cannot go on a scanner (I also wrote NS)                |
| status       | IN on the shelf, OUT signed out and not here, NF not found                         |
| box          | Shelf box                                                                          |

Box D-5 is a folder of loose prints from the Carver-Scott office. They had no numbers of ours, so I called them CSX 1 to 16. The corner legends are in the remarks.

##### Photo centers

Liam Petrov and Kathryn Jimenez read these off this winter. Each of them did the same three section corners first, CP1 to CP3, to get a feel for it. Those rows are at the top of every file.

- Batch 1 (BIQ, SAE), Liam. Plotted on the 7.5-minute quads, 1967 editions, photorevised 1972. Read off the state plane ticks, south zone, feet.

- Batch 2 (TLC, BDG, CSL), Kathryn. Same set of quads. Read off the blue 1,000-metre UTM ticks, zone 15, metres.

- Batch 3 (UPW, RVR, REG, CIR), Liam. He got tired of the paper and clicked these in QGIS over the county 2023 orthophotos, then copied lat and long (NAD83). For REG he did the first and last exposure of each strip and ran out of time.

They reckon a center is good to 20 or 30 metres on the ground when the photo is sharp.

##### Scale checks

Both of them also took a steel rule to some of the items and measured between section-line roads. The accession number is the item they had on the table.

##### What we could see

I had Kathryn jot down anything that looked useful while she had the photos out.

| Mission | Exposure | Note                                                                                                                    |
|---------|----------|-------------------------------------------------------------------------------------------------------------------------|
| BIQ     | 4-16     | Grand Marsh, two units, timber trestle, coal pile to the east. Corn is tall.                                            |
| SAE     | 2-10     | Cutler Bend is open slough. Trees just budding.                                                                         |
| TLC     | 1-22     | Grand Marsh. Trestle in use. Leaves mostly off.                                                                         |
| BDG     | 1-66     | Grand Marsh. Third stack is about half height with staging round it. No trestle, conveyor is there. Trees in full leaf. |
| BDG     | 2-38     | Cutler Bend. Second dike is partly built, dry inside.                                                                   |
| CSL     | 1-128    | Grand Marsh. Three stacks, all three smoking. Trees leafing out.                                                        |
| UPW     | 1-23     | Grand Marsh. Leaves turning.                                                                                            |
| RVR     | 1-22     | Grand Marsh. River high, mud line on the bank.                                                                          |
| REG     | 1-19     | Grand Marsh. Precipitator casing beside the stacks.                                                                     |
| CIR     | 1-34     | Grand Marsh. Ash fill shows pale, reed beds bright red.                                                                 |

##### Scans (scan_manifest.csv)

These are from half a dozen small jobs since 2008, done by different people on different machines. All of them are cropped to the image edge, so there is no border. Width is along the film. The files are on the records server. I can pull any of them, but there is no time to open all 215.

##### Terrain and sites

terrain_150m.asc is county lidar that Julie Rogers in Survey thinned to 150 m cells. It is UTM zone 15, NAD83, metres, and heights are metres NAVD88. sites.geojson is the fourteen site outlines from the closed sites team, longitude and latitude. Matthew Herrera pulled plant_structures.xlsx from the old work order ledgers.

## centers\_batch1\_LP.csv

[Open the file](inputs/centers_batch1_LP.csv) · CSV table, 9 KB

| frame | E\_ft | N\_ft | read\_by | read\_on |
|---|---|---|---|---|
| CP1 | 2138940 | 656220 | LP | 2/11/2026 |
| CP2 | 2165155 | 667020 | LP | 2/11/2026 |
| CP3 | 2191540 | 678005 | LP | 2/11/2026 |
| BIQ 3-1 | 2114875 | 642565 | LP | 2/13/2026 |
| BIQ 3-2 | 2114690 | 647085 | LP | 2/14/2026 |
| BIQ 3-3 | 2114775 | 651745 | LP | 2/15/2026 |
| BIQ 3-4 | 2114715 | 656530 | LP | 2/16/2026 |
| BIQ 3-5 | 2114730 | 660930 | LP | 2/17/2026 |
| BIQ 3-6 | 2114685 | 665800 | LP | 2/18/2026 |
| BIQ 3-7 | 2114615 | 670210 | LP | 2/12/2026 |
| BIQ 3-8 | 2114575 | 675140 | LP | 2/13/2026 |
| BIQ 3-10 | 2114350 | 684450 | LP | 2/15/2026 |
| BIQ 3-11 | 2114440 | 689180 | LP | 2/16/2026 |
| BIQ 3-12 | 2124480 | 689315 | LP | 2/17/2026 |
| BIQ 3-13 | 2124565 | 684625 | LP | 2/18/2026 |
| BIQ 3-14 | 2124670 | 679830 | LP | 2/12/2026 |
| BIQ 3-15 | 2124640 | 675170 | LP | 2/13/2026 |
| BIQ 3-16 | 2124765 | 670630 | LP | 2/14/2026 |
| BIQ 3-17 | 2124815 | 665870 | LP | 2/15/2026 |
| BIQ 3-18 | 2124900 | 661205 | LP | 2/16/2026 |
| BIQ 3-19 | 2124920 | 656490 | LP | 2/17/2026 |
| BIQ 3-20 | 2124980 | 651890 | LP | 2/18/2026 |
| BIQ 3-21 | 2124975 | 647160 | LP | 2/12/2026 |
| BIQ 3-22 | 2124980 | 642505 | LP | 2/13/2026 |
| BIQ 3-23 | 2135635 | 642595 | LP | 2/14/2026 |
| BIQ 3-24 | 2135535 | 647255 | LP | 2/15/2026 |
| BIQ 3-25 | 2135430 | 652110 | LP | 2/16/2026 |
| BIQ 3-26 | 2135410 | 656695 | LP | 2/17/2026 |
| BIQ 3-28 | 2135350 | 666000 | LP | 2/12/2026 |
| BIQ 3-29 | 2135330 | 670740 | LP | 2/13/2026 |
| BIQ 3-30 | 2135260 | 675390 | LP | 2/14/2026 |
| BIQ 3-31 | 2135245 | 680130 | LP | 2/15/2026 |
| BIQ 3-32 | 2135075 | 684835 | LP | 2/16/2026 |
| BIQ 3-33 | 2135130 | 689410 | LP | 2/17/2026 |
| BIQ 3-34 | 2145180 | 689435 | LP | 2/18/2026 |
| BIQ 3-35 | 2145305 | 684755 | LP | 2/12/2026 |
| BIQ 3-36 | 2145305 | 680160 | LP | 2/13/2026 |
| BIQ 3-37 | 2145515 | 675355 | LP | 2/14/2026 |
| BIQ 3-38 | 2145545 | 670715 | LP | 2/15/2026 |
| BIQ 3-39 | 2145450 | 666145 | LP | 2/16/2026 |
| BIQ 3-40 | 2145565 | 661330 | LP | 2/17/2026 |
| BIQ 3-41 | 2145650 | 656710 | LP | 2/18/2026 |
| BIQ 3-42 | 2145610 | 652180 | LP | 2/12/2026 |
| BIQ 3-43 | 2145650 | 647515 | LP | 2/13/2026 |
| BIQ 3-44 | 2145715 | 642685 | LP | 2/14/2026 |
| BIQ 3-45 | 2156095 | 642965 | LP | 2/15/2026 |
| BIQ 3-46 | 2156145 | 647615 | LP | 2/16/2026 |
| BIQ 3-47 | 2156060 | 652230 | LP | 2/17/2026 |
| BIQ 3-48 | 2155965 | 656905 | LP | 2/18/2026 |
| BIQ 3-49 | 2156020 | 661500 | LP | 2/12/2026 |
| BIQ 3-50 | 2155915 | 666280 | LP | 2/13/2026 |
| BIQ 3-51 | 2155900 | 670960 | LP | 2/14/2026 |
| BIQ 3-52 | 2155910 | 675645 | LP | 2/15/2026 |
| BIQ 3-53 | 2155785 | 680390 | LP | 2/16/2026 |
| BIQ 3-54 | 2155700 | 685010 | LP | 2/17/2026 |
| BIQ 3-55 | 2155695 | 689575 | LP | 2/18/2026 |
| BIQ 4-1 | 2165945 | 689760 | LP | 2/13/2026 |
| BIQ 4-2 | 2166095 | 685150 | LP | 2/14/2026 |
| BIQ 4-3 | 2166135 | 680420 | LP | 2/15/2026 |

… (175 more rows in the original file)

## centers\_batch2\_KJ.csv

[Open the file](inputs/centers_batch2_KJ.csv) · CSV table, 9 KB

| Photo | UTM\_E | UTM\_N | initials |
|---|---|---|---|
| CP1 | 463236 | 4960505 | KJ |
| CP2 | 471254 | 4963689 | KJ |
| CP3 | 479353 | 4966934 | KJ |
| TLC-1-001 | 456209 | 4956680 | KJ |
| TLC-1-002 | 457032 | 4956948 | KJ |
| TLC-1-003 | 457843 | 4957236 | KJ |
| TLC-1-004 | 458691 | 4957523 | KJ |
| TLC-1-005 | 459534 | 4957821 | KJ |
| TLC-1-006 | 460344 | 4958131 | KJ |
| TLC-1-007 | 461194 | 4958418 | KJ |
| TLC-1-008 | 461996 | 4958696 | KJ |
| TLC-1-009 | 462865 | 4985985 | KJ |
| TLC-1-010 | 463701 | 4959291 | KJ |
| TLC-1-011 | 464527 | 4959606 | KJ |
| TLC-1-012 | 465325 | 4959885 | KJ |
| TLC-1-013 | 466160 | 4960143 | KJ |
| TLC-1-014 | 466939 | 4960439 | KJ |
| TLC-1-015 | 467806 | 4960750 | KJ |
| TLC-1-016 | 468650 | 4961000 | KJ |
| TLC-1-017 | 469444 | 4961303 | KJ |
| TLC-1-018 | 470323 | 4961604 | KJ |
| TLC-1-019 | 471117 | 4961868 | KJ |
| TLC-1-020 | 472017 | 4962166 | KJ |
| TLC-1-021 | 472831 | 4962434 | KJ |
| TLC-1-022 | 473630 | 4962719 | KJ |
| TLC-1-023 | 474466 | 4962970 | KJ |
| TLC-1-024 | 475302 | 4963248 | KJ |
| TLC-1-025 | 476155 | 4963557 | KJ |
| TLC-1-026 | 477028 | 4963835 | KJ |
| TLC-1-027 | 477784 | 4964077 | KJ |
| TLC-1-028 | 478636 | 4964399 | KJ |
| TLC-1-029 | 479445 | 4964694 | KJ |
| TLC-1-030 | 480258 | 4964960 | KJ |
| TLC-1-031 | 481105 | 4965265 | KJ |
| TLC-1-032 | 481926 | 4965511 | KJ |
| TLC-1-033 | 482772 | 4965848 | KJ |
| TLC-1-034 | 482357 | 4967271 | KJ |
| TLC-1-035 | 481568 | 4966978 | KJ |
| TLC-1-036 | 480715 | 4966688 | KJ |
| TLC-1-037 | 479905 | 4966470 | KJ |
| TLC-1-038 | 479010 | 4966146 | KJ |
| TLC-1-039 | 478231 | 4965860 | KJ |
| TLC-1-040 | 477385 | 4965589 | KJ |
| TLC-1-041 | 476559 | 4965325 | KJ |
| TLC-1-042 | 475683 | 4965035 | KJ |
| TLC-1-043 | 474867 | 4964764 | KJ |
| TLC-1-044 | 474075 | 4964457 | KJ |
| TLC-1-045 | 473194 | 4964151 | KJ |
| TLC-1-046 | 472399 | 4963872 | KJ |
| TLC-1-047 | 471518 | 4963558 | KJ |
| TLC-1-048 | 470765 | 4963290 | KJ |
| TLC-1-049 | 469879 | 4963014 | KJ |
| TLC-1-050 | 469113 | 4962727 | KJ |
| TLC-1-051 | 468248 | 4962387 | KJ |
| TLC-1-052 | 467428 | 4962138 | KJ |
| TLC-1-053 | 466586 | 4961806 | KJ |
| TLC-1-054 | 465742 | 4961554 | KJ |
| TLC-1-055 | 464920 | 4961226 | KJ |
| TLC-1-056 | 464121 | 4960968 | KJ |

… (260 more rows in the original file)

## centers\_batch3\_LP.csv

[Open the file](inputs/centers_batch3_LP.csv) · CSV table, 9 KB

| frame | lat | lon | note |
|---|---|---|---|
| CP1 | 44.798932 | -93.465024 | section corner |
| CP2 | 44.827953 | -93.363724 | section corner |
| CP3 | 44.857477 | -93.261571 | section corner |
| UPW 1/1 | 44.776515 | -93.558658 |   |
| UPW 1/3 | 44.776642 | -93.512509 |   |
| UPW 1/5 | 44.777362 | -93.466354 |   |
| UPW 1/7 | 44.777378 | -93.420012 |   |
| UPW 1/9 | 44.777603 | -93.373460 |   |
| UPW 1/11 | 44.777701 | -93.326977 |   |
| UPW 1/13 | 44.778042 | -93.281765 |   |
| UPW 1/15 | 44.778084 | -93.234235 |   |
| UPW 1/17 | 44.778195 | -93.188809 |   |
| UPW 1/19 | 44.806705 | -93.211794 |   |
| UPW 1/21 | 44.806733 | -93.258455 |   |
| UPW 1/23 | 44.806584 | -93.304052 |   |
| UPW 1/25 | 44.806734 | -93.350804 |   |
| UPW 1/27 | 44.806301 | -93.396680 |   |
| UPW 1/29 | 44.806054 | -93.443140 |   |
| UPW 1/31 | 44.805945 | -93.489334 |   |
| UPW 1/33 | 44.805813 | -93.536287 |   |
| UPW 1/35 | 44.833735 | -93.559112 |   |
| UPW 1/37 | 44.834151 | -93.513060 |   |
| UPW 1/39 | 44.834606 | -93.465957 |   |
| UPW 1/41 | 44.834424 | -93.419854 |   |
| UPW 1/43 | 44.835059 | -93.373907 |   |
| UPW 1/45 | 44.835100 | -93.327701 |   |
| UPW 1/47 | 44.835450 | -93.281347 |   |
| UPW 1/49 | 44.835419 | -93.235447 |   |
| UPW 1/51 | 44.835431 | -93.189002 |   |
| UPW 1/53 | 44.863617 | -93.212093 |   |
| UPW 1/55 | 44.863530 | -93.258814 |   |
| UPW 1/57 | 44.863842 | -93.305175 |   |
| UPW 1/59 | 44.863602 | -93.350809 |   |
| UPW 1/61 | 44.863250 | -93.396704 |   |
| UPW 1/63 | 44.863260 | -93.443733 |   |
| UPW 1/65 | 44.862865 | -93.489757 |   |
| UPW 1/67 | 44.862959 | -93.536474 |   |
| RVR 1/1 | 44.800359 | -93.476085 |   |
| RVR 1/2 | 44.801061 | -93.469660 |   |
| RVR 1/3 | 44.801401 | -93.463281 |   |
| RVR 1/4 | 44.801952 | -93.455690 |   |
| RVR 1/5 | 44.802566 | -93.449209 |   |
| RVR 1/6 | 44.803247 | -93.442693 |   |
| RVR 1/7 | 44.803630 | -93.435211 |   |
| RVR 1/8 | 44.804210 | -93.428235 |   |
| RVR 1/9 | 44.804921 | -93.421630 |   |
| RVR 1/10 | 44.805707 | -93.414736 |   |
| RVR 1/11 | 44.806067 | -93.408184 |   |
| RVR 1/12 | 44.806856 | -93.400990 |   |
| RVR 1/13 | 44.807243 | -93.394561 |   |
| RVR 1/14 | 44.807719 | -93.386721 |   |
| RVR 1/15 | 44.807911 | -93.380558 |   |
| RVR 1/16 | 44.808881 | -93.372922 |   |
| RVR 1/17 | 44.809180 | -93.366022 |   |
| RVR 1/18 | 44.809850 | -93.359582 |   |
| RVR 1/19 | 44.810163 | -93.352495 |   |
| RVR 1/20 | 44.810983 | -93.345404 |   |
| RVR 1/21 | 44.811311 | -93.338997 |   |
| RVR 1/22 | 44.811651 | -93.331458 |   |

… (215 more rows in the original file)

## flight\_logs\_typed.xlsx

[Open the file](inputs/flight_logs_typed.xlsx) · Excel workbook, 9 KB

**Sheet: Missions**

| Code | Can label | Flown by | For | Scale ordered | Camera | Lens no. | Altitude as logged (ft) | Film | Card index yr | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| BIQ | BIQ 3-4  USDA | contractor, for USDA | USDA (prints bought by St. Anthony Electric 1938) | 1:20,000 | Fairchild K-3B | F-2207 | 14600 | Super X pan | 1937 | No film held. Negatives went to Washington. |
| SAE | SAE 5-40 RIVER | Air Survey Co., St. Paul | St. Anthony Electric | 4 in. = 1 mile | Fairchild K-17 | K-8814 | 10890 | Super XX pan | 1940 | 2 rolls |
| TLC | TLC 10-47 | Air Survey Co., St. Paul | St. Anthony Electric, Transmission | 1 in. = 800 ft | K-17C | MF-1142 | 5650 | Aerographic Super XX | 1947 | Proposed 115 kV line, 3 lines of photos along the route. Roll 2 held as duplicate negative. |
| BDG | BDG 8-51 | Air Survey Co., St. Paul | St. Anthony Electric, Generation | 1 in. = 1000 ft | T-11 | T-2960 | 6850 | Aerographic Super XX | 1957? | Log sheets water damaged |
| CSL | CSL 5-57 | Air Survey Co., St. Paul | Carver-Scott Light &amp; Power | 1 in. = 1000 ft | K-17C | MF-1142 | 9100 | Aerographic Super XX | 1957 | Numbers start at 101 and 201 |
| UPW | UPW 9-62 | Lakehead Aerial Mapping | Upper Plains P&amp;L | 1:20,000 | Wild RC8 | Ag-271 | 10850 | Plus-X Aerographic | 1962 | Every other negative discarded in 1984 clean-out |
| RVR | RVR 4-66 | Lakehead Aerial Mapping | Upper Plains P&amp;L, Generation | 1 in. = 500 ft | Wild RC8 | Ag-271 | 3850 | Plus-X Aerographic | 1966 | Post flood-stage bank survey |
| REG | REG 5-71 | Lakehead Aerial Mapping | Upper Plains P&amp;L, Planning | 1 in. = 2000 ft | Zeiss RMK A 15/23 | Z-104873 | 12850 | Double-X Aerographic | 1971 |   |
| CIR | CIR 7-78 | Lakehead Aerial Mapping | Upper Plains P&amp;L, Environmental | 1 in. = 1000 ft | Zeiss RMK A 15/23 | Z-104873 | 6850 | Aerochrome IR 2443 | 1978 |   |

**Sheet: Strips**

| Code | Roll | Strip | Date on log | First exp | Last exp | Heading | Start | Remarks |
|---|---|---|---|---|---|---|---|---|
| BIQ | 3 | 1 | 8-12-37 | 1 | 11 | N | 10:40 |   |
| BIQ | 3 | 2 | 8-12-37 | 12 | 22 | S | 10:54 | light haze |
| BIQ | 3 | 3 | 8-12-37 | 23 | 33 | N | 11:08 |   |
| BIQ | 3 | 4 | 8-12-37 | 34 | 44 | S | 11:22 |   |
| BIQ | 3 | 5 | 8-12-37 | 45 | 55 | N | 11:36 |   |
| BIQ | 4 | 6 | 8-14-37 | 1 | 11 | S | 10:40 |   |
| BIQ | 4 | 7 | 8-14-37 | 12 | 22 | N | 10:54 |   |
| BIQ | 4 | 8 | 8-14-37 | 23 | 33 | S | 11:08 |   |
| BIQ | 4 | 9 | 8-14-37 | 34 | 44 | N | 11:22 |   |
| BIQ | 4 | 10 | 8-14-37 | 45 | 55 | S | 11:36 |   |
| SAE | 1 | 1 | 5-2-40 | 1 | 21 | E | 11:05 |   |
| SAE | 1 | 2 | 5-2-40 | 22 | 42 | W | 11:24 |   |
| SAE | 1 | 3 | 5-2-40 | 43 | 63 | E | 11:43 |   |
| SAE | 2 | 4 | 5-3-40 | 1 | 21 | W | 11:05 | changed magazine |
| SAE | 2 | 5 | 5-3-40 | 22 | 42 | E | 11:24 |   |
| SAE | 2 | 6 | 5-3-40 | 43 | 63 | W | 11:43 |   |
| TLC | 1 | 1 | 10-29-47 | 1 | 33 | ENE along line | 12:10 |   |
| TLC | 1 | 2 | 10-29-47 | 34 | 66 | WSW along line | 12:35 | some drift |
| TLC | 2 | 3 | 10-29-47 | 1 | 33 | ENE along line | 13:00 |   |
| BDG | 1 | 1 | 8/17/5\_ | 1 | 25 | E | 10:50 | turbulent |
| BDG | 1 | 2 | 8/17/5\_ | 26 | 50 | W | 11:11 |   |
| BDG | 1 | 3 | 8/17/5\_ | 51 | 75 | E | 11:32 |   |
| BDG | 2 | 4 | 8/18/5\_ | 1 | 25 | W | 10:50 |   |
| BDG | 2 | 5 | 8/18/5\_ | 26 | 50 | E | 11:11 |   |
| CSL | 1 | 1 | 5-14-57 | 101 | 119 | E | 11:20 |   |
| CSL | 1 | 2 | 5-14-57 | 120 | 138 | W | 11:38 |   |
| CSL | 1 | 3 | 5-14-57 | 139 | 157 | E | 11:56 |   |
| CSL | 2 | 4 | 5-15-57 | 201 | 219 | W | 11:20 |   |
| CSL | 2 | 5 | 5-15-57 | 220 | 238 | E | 11:38 |   |
| UPW | 1 | 1 | 9-25-62 | 1 | 17 | E | 11:45 |   |
| UPW | 1 | 2 | 9-25-62 | 18 | 34 | W | 12:02 |   |
| UPW | 1 | 3 | 9-25-62 | 35 | 51 | E | 12:19 | few cu |
| UPW | 1 | 4 | 9-25-62 | 52 | 68 | W | 12:36 |   |
| RVR | 1 | 1 | 4-26-66 | 1 | 34 | E (along river) | 12:05 |   |
| RVR | 1 | 2 | 4-26-66 | 35 | 68 | W (along river) | 12:31 | bkn cloud from exp \~41 on, refly |
| RVR | 1 | 3 | 4-26-66 | 69 | 102 | E (along river) | 12:57 |   |
| RVR | 2 | 2R | 5-3-66 | 35 | 68 | W (along river) | 12:05 | refly of str. 2, same exp nos. |
| REG | 1 | 1 | 5-6-71 | 1 | 14 | E | 11:10 |   |
| REG | 1 | 2 | 5-6-71 | 15 | 28 | W | 11:26 |   |
| REG | 1 | 3 | 5-6-71 | 29 | 43 | E | 11:42 | counter jumped 33 to 35, film OK |
| REG | 1 | 4 | 5-6-71 | 44 | 57 | W | 11:58 |   |
| CIR | 1 | 1 | 7-20-78 | 1 | 24 | E | 11:30 |   |
| CIR | 1 | 2 | 7-20-78 | 25 | 48 | W | 11:51 |   |
| CIR | 2 | 3 | 7-20-78 | 1 | 24 | E | 12:12 |   |
| CIR | 2 | 4 | 7-20-78 | 25 | 48 | W | 12:33 | smoke from plant |

**Sheet: About**

- Typed up from the paper flight logs, January 2026. D. Mensah, Corporate Records.
- Missions = one row per mission off the cover sheet. Strips = one row per strip off the pilot's log.
- Underscore = digit cannot be read. Nothing has been filled in that is not on the paper.

## inventory\_2025.csv

[Open the file](inputs/inventory_2025.csv) · CSV table, 50 KB

| accession | frame\_ref | form | size\_in | edge\_marking | condition | status | box | remarks |
|---|---|---|---|---|---|---|---|---|
| UP-2101 | BIQ 3-1 | CP | 7x9 |   | 2 | IN | A-1 |   |
| UP-2102 | BIQ 3-2 | CP | 7x9 |   | 2 | IN | A-1 |   |
| UP-2103 | BIQ 3-3 | CP | 7x9 |   | 2 | IN | A-1 |   |
| UP-2104 | BIQ 3-4 | CP | 7x9 |   | 2 | IN | A-1 |   |
| UP-2105 | BIQ 3-5 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2106 | BIQ 3-6 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2107 | BIQ 3-7 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2108 | BIQ 3-8 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2109 | BIQ 3-10 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2110 | BIQ 3-11 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2111 | BIQ 3-12 | CP | 7x9 |   | 2 | IN | A-1 |   |
| UP-2112 | BIQ 3-13 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2113 | BIQ 3-14 | CP | 7x9 |   | 2 | IN | A-1 |   |
| UP-2114 | BIQ 3-15 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2115 | BIQ 3-16 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2116 | BIQ 3-17 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2117 | BIQ 3-18 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2118 | BIQ 3-19 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2119 | BIQ 3-20 | CP | 7x9 |   | 2 | IN | A-1 | USDA stamp on back |
| UP-2120 | BIQ 3-21 | CP | 7x9 |   | 1 | IN | A-1 |   |
| UP-2122 | BIQ 3-22 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2123 | BIQ 3-23 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2124 | BIQ 3-24 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2125 | BIQ 3-25 | CP | 7x9 |   | 2 | IN | A-2 |   |
| UP-2126 | BIQ 3-26 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2127 | BIQ 3-28 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2128 | BIQ 3-29 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2129 | BIQ 3-30 | CP | 7x9 |   | 2 | IN | A-2 |   |
| UP-2130 | BIQ 3-31 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2131 | BIQ 3-32 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2132 | BIQ 3-33 | CP | 7x9 |   | 2 | IN | A-2 |   |
| UP-2133 | BIQ 3-34 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2134 | BIQ 3-35 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2135 | BIQ 3-36 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2136 | BIQ 3-37 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2137 | BIQ 3-38 | CP | 7x9 |   | 1 | IN | A-2 | USDA stamp on back |
| UP-2138 | BIQ 3-39 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2139 | BIQ 3-40 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2140 | BIQ 3-41 | CP | 7x9 |   | 1 | IN | A-2 | USDA stamp on back |
| UP-2141 | BIQ 3-42 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2142 | BIQ 3-43 | CP | 7x9 |   | 1 | IN | A-2 |   |
| UP-2143 | BIQ 3-44 | CP | 7x9 |   | 2 | IN | A-3 |   |
| UP-2144 | BIQ 3-45 | CP | 7x9 |   | 1 | IN | A-3 |   |
| UP-2145 | BIQ 3-46 | CP | 7x9 |   | 1 | IN | A-3 |   |
| UP-2146 | BIQ 3-47 | CP | 7x9 |   | 1 | IN | A-3 | USDA stamp on back |
| UP-2150 | BIQ 3-48 | CP | 7x9 |   | 1 | IN | A-3 |   |
| UP-2151 | BIQ 3-49 | CP | 7x9 |   | 1 | IN | A-3 | USDA stamp on back |
| UP-2152 | BIQ 3-50 | CP | 7x9 |   | 1 | IN | A-3 |   |
| UP-2153 | BIQ 3-51 | CP | 7x9 |   | 1 | IN | A-3 |   |
| UP-2154 | BIQ 3-52 | CP | 7x9 |   | 1 | IN | A-3 | USDA stamp on back |
| UP-2155 | BIQ 3-53 | CP | 7x9 |   | 1 | IN | A-3 | USDA stamp on back |
| UP-2156 | BIQ 3-54 | CP | 7x9 |   | 2 | IN | A-3 |   |
| UP-2157 | BIQ 3-55 | CP | 7x9 |   | 1 | IN | A-3 | USDA stamp on back |
| UP-2158 | BIQ 4-1 | CP | 7x9 |   | 1 | IN | A-4 |   |
| UP-2159 | BIQ 4-2 | CP | 7x9 |   | 1 | IN | A-4 |   |
| UP-2160 | BIQ 4-3 | CP | 7x9 |   | 2 | IN | A-4 |   |
| UP-2161 | BIQ 4-4 | CP | 7x9 |   | 1 | IN | A-4 |   |
| UP-2162 | BIQ 4-5 | CP | 7x9 |   | 1 | IN | A-4 |   |
| UP-2163 | BIQ 4-6 | CP | 7x9 |   | 1 | IN | A-4 |   |

… (1,051 more rows in the original file)

## lens\_records.pdf

[Open the file](inputs/lens_records.pdf) · PDF, 9 KB

```
--- page 1 of 6 ---
Transcribed from lens cards, Corporate Records, file AP-12, sheet 1 of 6
LENS RECORD F-2207
Type
Fairchild K-3B, 8 1/4 in.
Calibrated
14 Jun 1937
Calibrated focal length
209.42 mm
Image size on film
7.0 in. along film travel x 9.0 in. across
AWAR, lens and film together
18 line pairs per mm (Super X)
Radial distortion, micrometres
7.5 deg
15 deg
22.5 deg
30 deg
35 deg
0
3
9
17
11
Service card
Jun 1937
Report copied from contractor. Camera not ours.

--- page 2 of 6 ---
Transcribed from lens cards, Corporate Records, file AP-12, sheet 2 of 6
LENS RECORD K-8814
Type
Fairchild K-17, 8 1/4 in.
Calibrated
6 Mar 1940
Calibrated focal length
209.81 mm
Image size on film
9.0 x 9.0 in.
AWAR, lens and film together
22 line pairs per mm (Super XX)
Radial distortion, micrometres
7.5 deg
15 deg
22.5 deg
30 deg
35 deg
0
4
10
19
15
Service card
Mar 1940
Accepted, Air Survey Co.
May 1940
St. Anthony river job
1942 to 1945
Stored
2 May 1957 to 19 Jul 1957
In aircraft 2
Nov 1959
Sold

--- page 3 of 6 ---
Transcribed from lens cards, Corporate Records, file AP-12, sheet 3 of 6
LENS RECORD MF-1142
Type
Bausch & Lomb Metrogon, 6 in.
Calibrated
18 Apr 1946
Calibrated focal length
152.31 mm
Image size on film
9.0 x 9.0 in.
AWAR, lens and film together
25 line pairs per mm (Super XX)
Radial distortion, micrometres
7.5 deg
15 deg
22.5 deg
30 deg
35 deg
40 deg
0
12
38
71
104
-62
Service card
Apr 1946
Accepted, Air Survey Co.
Oct 1947
St. Anthony line job
29 Apr 1957 to 22 Jul 1957
Out to Rochester, shutter repair and recalibration
Aug 1957
Back in aircraft 2
1961
Retired

--- page 4 of 6 ---
Transcribed from lens cards, Corporate Records, file AP-12, sheet 4 of 6
LENS RECORD T-2960
Type
Bausch & Lomb Metrogon (T-11), 6 in.
Calibrated
11 Mar 1953
Calibrated focal length
152.74 mm
Image size on film
9.0 x 9.0 in.
AWAR, lens and film together
28 line pairs per mm (Super XX)
Radial distortion, micrometres
7.5 deg
15 deg
22.5 deg
30 deg
35 deg
40 deg
0
10
33
66
97
-55
Service card
Mar 1953
New. Accepted from factory, Air Survey Co.
Apr 1953
In aircraft 1
Feb 1958
Recalibrated, no change
1963
Sold

--- page 5 of 6 ---
Transcribed from lens cards, Corporate Records, file AP-12, sheet 5 of 6
LENS RECORD Ag-271
Type
Wild Aviogon (RC8), 6 in.
Calibrated
20 Feb 1961
Calibrated focal length
152.04 mm
Image size on film
9.0 x 9.0 in.
AWAR, lens and film together
38 line pairs per mm (Plus-X)
Radial distortion, micrometres
7.5 deg
15 deg
22.5 deg
30 deg
35 deg
40 deg
0
2
4
5
-3
-6
Service card
Feb 1961
Accepted, Lakehead Aerial Mapping
1964
Recalibrated, no change
1968
Replaced

--- page 6 of 6 ---
Transcribed from lens cards, Corporate Records, file AP-12, sheet 6 of 6
LENS RECORD Z-104873
Type
Zeiss Pleogon (RMK A 15/23), 6 in.
Calibrated
9 Jan 1970
Calibrated focal length
153.21 mm
Image size on film
9.0 x 9.0 in.
AWAR, lens and film together
42 line pairs per mm (Double-X; 2443 tested same)
Radial distortion, micrometres
7.5 deg
15 deg
22.5 deg
30 deg
35 deg
40 deg
0
1
3
3
-2
-4
Service card
Jan 1970
Accepted, Lakehead Aerial Mapping
Feb 1977
Recalibrated, no change
```

## plant\_structures.xlsx

[Open the file](inputs/plant_structures.xlsx) · Excel workbook, 7 KB

**Sheet: Structures**

| Site | Structure | Work began | Completed | Removed | Work order | Note |
|---|---|---|---|---|---|---|
| S01 | Car barn and shop building | 1920 | Jun 1921 | Aug 1969 | CS-114 |   |
| S01 | Pole treating tank, open | Apr 1934 | May 1934 | 1959 | CS-377 | creosote |
| S01 | Oil storage shed | 1946 | 1946 | Aug 1969 | CS-602 |   |
| S02 | Coal dock and tipple | 1918 | Oct 1919 | Nov 1954 | SA-88 |   |
| S02 | Rail spur | 1918 | 1919 | Jun 1955 | SA-88 |   |
| S02 | Settling pit | May 1931 | Jul 1931 | 1954 | SA-1207 | filled in place |
| S03 | Control house | Mar 1938 | Nov 1938 |   | SA-2215 |   |
| S03 | Transformer bank 2 | Jun 1952 | Oct 1952 | 1988 | SA-4310 |   |
| S03 | 69 kV bay | 1961 | 1961 |   | UP-118 |   |
| S04 | Pond 1 dike | Jul 1941 | Nov 1941 | 1974 | SA-2688 | capped 1975 |
| S04 | Pond 2 dike | Jun 1955 | Oct 1955 | 1974 | SA-4951 | first filled Nov 1955 |
| S04 | Pump house | 1941 | 1941 | 1974 | SA-2688 |   |
| S04 | Sluice line extension | Apr 1963 | Jul 1963 | 1974 | UP-231 |   |
| S05 | Pole racks, east half | 1926 | 1926 | 1971 | CS-201 |   |
| S05 | Butt-treating vat | Aug 1936 | Sep 1936 | 1961 | CS-418 |   |
| S05 | Drying shed | 1949 | 1950 | 1971 | CS-688 |   |
| S06 | Main shop | 1932 | Feb 1933 | 1979 | SA-1411 |   |
| S06 | Oil filter house | Jun 1944 | Aug 1944 | 1972 | SA-3002 |   |
| S06 | Drum pad | 1953 | 1953 | 1979 | SA-4477 | unpaved to 1966 |
| S07 | Units 1 and 2 | 1922 | Dec 1923 | 1986 | SA-230 |   |
| S07 | Coal trestle, timber | 1922 | 1923 | Oct 1954 | SA-230 | replaced by conveyor |
| S07 | Coal conveyor | Feb 1954 | Sep 1954 | 1986 | SA-4702 |   |
| S07 | No. 3 stack | Apr 1955 | Dec 1955 | 1987 | SA-4888 | footings to Apr, shaft from May |
| S07 | Unit 3 boiler house | Sep 1954 | Mar 1956 | 1986 | SA-4888 |   |
| S07 | Precipitators | 1968 | May 1970 | 1986 | UP-977 |   |
| S08 | Tie racks | 1917 | 1917 | 1962 | CS-40 |   |
| S08 | Treating cylinder | 1924 | 1924 | 1958 | CS-166 |   |
| S08 | Drip pad | 1924 | 1924 | 1962 | CS-166 |   |
| S09 | Original ash fill | Sep 1946 |   | 1983 | SA-3320 | open fill, no dike |
| S09 | North dike | May 1958 | Sep 1958 | 1983 | SA-5310 |   |
| S09 | Leachate ditch | 1976 | 1976 | 1983 | UP-1402 |   |
| S10 | Tank 1 to 4 | 1929 | Jul 1929 | 1975 | CS-266 |   |
| S10 | Tank 5 | Mar 1948 | Jun 1948 | 1975 | CS-655 |   |
| S10 | Truck rack | 1951 | 1951 | 1975 | CS-719 |   |
| S11 | Fill area opened | 1934 |   | 1970 | SA-1533 |   |
| S11 | Oil house | 1937 | Oct 1937 | 1966 | SA-2101 |   |
| S11 | Fence and gate | 1957 | 1957 | 1970 | SA-5177 |   |
| S12 | Pond A dike | Apr 1939 | Aug 1939 | 1977 | SA-2404 |   |
| S12 | Pond B dike | Jul 1951 | Nov 1951 | 1977 | SA-4205 |   |
| S12 | Discharge flume | 1939 | 1939 | 1977 | SA-2404 |   |
| S13 | Switch house | 1936 | Dec 1936 |   | SA-1988 |   |
| S13 | Capacitor yard | Jun 1964 | Aug 1964 |   | UP-307 |   |
| S14 | Gas holder, 1 million cu ft | 1907 | 1908 | Sep 1951 | SA-12 |   |
| S14 | Purifier house | 1908 | 1908 | 1951 | SA-12 |   |
| S14 | Tar well | 1908 | 1908 | 1951 | SA-12 | location not recorded |

## scale\_checks.csv

[Open the file](inputs/scale_checks.csv) · CSV table, 2 KB

| accession | ground\_ft | measured\_mm | measured\_between | by | date |
|---|---|---|---|---|---|
| UP-2113 | 5280 | 80.6 | section-line roads, 1 mi | LP | 3/3/2026 |
| UP-2143 | 5280 | 80.4 | section-line roads, 1 mi | LP | 3/3/2026 |
| UP-2165 | 5280 | 80.8 | section-line roads, 1 mi | LP | 3/3/2026 |
| UP-2192 | 5280 | 80.4 | section-line roads, 1 mi | LP | 3/3/2026 |
| UP-2219 | 5280 | 101.1 | section-line roads, 1 mi | LP | 3/3/2026 |
| UP-2231 | 5280 | 102.1 | section-line roads, 1 mi | LP | 3/3/2026 |
| UP-2316 | 5280 | 102.2 | section-line roads, 1 mi | KJ | 3/4/2026 |
| UP-2363 | 5280 | 101.9 | section-line roads, 1 mi | KJ | 3/4/2026 |
| UP-2391 | 5280 | 102.0 | section-line roads, 1 mi | KJ | 3/4/2026 |
| UP-2443 | 5280 | 168.4 | section-line roads, 1 mi | KJ | 3/4/2026 |
| UP-2517 | 5280 | 165.5 | section-line roads, 1 mi | KJ | 3/4/2026 |
| UP-2549 | 5280 | 162.2 | section-line roads, 1 mi | KJ | 3/4/2026 |
| UP-2603 | 5280 | 133.8 | section-line roads, 1 mi | LP | 3/5/2026 |
| UP-2635 | 5280 | 134.1 | section-line roads, 1 mi | LP | 3/5/2026 |
| UP-2691 | 5280 | 130.4 | section-line roads, 1 mi | LP | 3/5/2026 |
| UP-2741 | 5280 | 133.9 | section-line roads, 1 mi | LP | 3/5/2026 |
| UP-2780 | 5280 | 270.5 | section-line roads, 1 mi | LP | 3/5/2026 |
| UP-2790 | 5280 | 270.6 | section-line roads, 1 mi | LP | 3/5/2026 |
| UP-2804 | 2640 | 135.0 | section-line road to quarter line, 1/2 mi | LP | 3/5/2026 |
| UP-2830 | 5280 | 131.5 | section-line roads, 1 mi | LP | 3/5/2026 |
| UP-2860 | 5280 | 133.7 | section-line roads, 1 mi | KJ | 3/9/2026 |
| UP-2882 | 5280 | 134.8 | section-line roads, 1 mi | KJ | 3/9/2026 |
| UP-2897 | 5280 | 80.8 | section-line roads, 1 mi | KJ | 3/9/2026 |
| UP-2899 | 5280 | 161.1 | section-line roads, 1 mi | KJ | 3/9/2026 |
| UP-2920 | 5280 | 160.2 | section-line roads, 1 mi | KJ | 3/9/2026 |
| UP-2930 | 5280 | 79.0 | section-line roads, 1 mi | KJ | 3/9/2026 |
| UP-2955 | 2640 | 133.8 | section-line road to quarter line, 1/2 mi | LP | 3/10/2026 |
| UP-3031 | 2640 | 127.8 | section-line road to quarter line, 1/2 mi | LP | 3/10/2026 |
| UP-3064 | 2640 | 126.7 | section-line road to quarter line, 1/2 mi | LP | 3/10/2026 |
| UP-3095 | 5280 | 68.1 | section-line roads, 1 mi | LP | 3/10/2026 |
| UP-3128 | 5280 | 67.5 | section-line roads, 1 mi | LP | 3/10/2026 |
| UP-3168 | 5280 | 134.5 | section-line roads, 1 mi | LP | 3/10/2026 |
| UP-3229 | 5280 | 132.2 | section-line roads, 1 mi | LP | 3/10/2026 |

## scan\_manifest.csv

[Open the file](inputs/scan_manifest.csv) · CSV table, 19 KB

| file\_name | accession | width\_px | height\_px | dpi\_tag | bit\_depth | scanned\_on | size\_mb | md5 |
|---|---|---|---|---|---|---|---|---|
| BIQ\_4\_001\_CP.tif | UP-2158 | 8401 | 10797 | 1200 | 8 | 2011-03-22 | 90.7 | 730bcacf63c2cbbc3538982e8e0c3d18 |
| BIQ\_4\_002\_CP.tif | UP-2159 | 8405 | 10786 | 1200 | 8 | 2011-03-22 | 90.7 | 3b33279af5c881f3edc988ce0a7fcd2d |
| BIQ\_4\_003\_CP.tif | UP-2160 | 8396 | 10813 | 1200 | 8 | 2011-03-22 | 90.8 | 05940a5c4e67ac572b6f8069d0155018 |
| BIQ\_4\_004\_CP.tif | UP-2161 | 8409 | 10803 | 1200 | 8 | 2011-03-22 | 90.8 | 31761dee1289fcfda88cabcab1f95893 |
| BIQ\_4\_005\_CP.tif | UP-2162 | 8406 | 10792 | 1200 | 8 | 2011-03-22 | 90.7 | 6930585bcdd86bbc72ae06509bdb5d64 |
| BIQ\_4\_006\_CP.tif | UP-2163 | 8413 | 10792 | 1200 | 8 | 2011-03-22 | 90.8 | 3afabe4e7ef2edf683209055b840369b |
| BIQ\_4\_007\_CP.tif | UP-2164 | 8391 | 10805 | 1200 | 8 | 2011-03-22 | 90.7 | a5495824cbd78cc6326fc47ba99e0f98 |
| BIQ\_4\_008\_CP.tif | UP-2165 | 8406 | 10796 | 1200 | 8 | 2011-03-22 | 90.8 | 9969f49f4843c121ebe4ba3d96f9213a |
| BIQ\_4\_009\_CP.tif | UP-2166 | 8402 | 10788 | 1200 | 8 | 2011-03-22 | 90.6 | 8802d2ca56ebe1862b55e4efcfc43b28 |
| BIQ\_4\_010\_CP.tif | UP-2167 | 8395 | 10797 | 1200 | 8 | 2011-03-22 | 90.6 | 7beca192a83953b9d4ff0a2106ea211a |
| BIQ\_4\_011\_CP.tif | UP-2168 | 8390 | 10813 | 1200 | 8 | 2011-03-22 | 90.7 | 860575bca669c324d4f6284a783c804d |
| BIQ\_4\_024\_CP.tif | UP-2180 | 8388 | 10786 | 1200 | 8 | 2011-03-23 | 90.5 | ebd68e15ee1d16b78351485c73ebf134 |
| BIQ\_4\_025\_CP.tif | UP-2181 | 8410 | 10795 | 1200 | 8 | 2011-03-23 | 90.8 | 369d6adf1796961320f834e2dfee0ed4 |
| BIQ\_4\_026\_CP.tif | UP-2182 | 8414 | 10793 | 1200 | 8 | 2011-03-23 | 90.8 | fe42774cd3b804c5497ef3c6a18ec691 |
| BIQ\_4\_027\_CP.tif | UP-2183 | 8414 | 10788 | 1200 | 8 | 2011-03-23 | 90.8 | ea51b65079c2d37167e2cdff4ee167ec |
| BIQ\_4\_028\_CP.tif | UP-2184 | 8401 | 10794 | 1200 | 8 | 2011-03-23 | 90.7 | 3fb2569e5fd2052a8b24ac23005ff2a7 |
| BIQ\_4\_029\_CP.tif | UP-2185 | 8388 | 10786 | 1200 | 8 | 2011-03-23 | 90.5 | a362bb698f99de5c01413f33d8c40fb6 |
| BIQ\_4\_030\_CP.tif | UP-2186 | 8400 | 10808 | 1200 | 8 | 2011-03-23 | 90.8 | 5b047ed104182cc2a727fbd014c0afa7 |
| BIQ\_4\_031\_CP.tif | UP-2187 | 8413 | 10786 | 1200 | 8 | 2011-03-23 | 90.7 | 1000091c8e210b4b6aa33fa0eebb70d0 |
| SAE\_2\_006\_CP.tif | UP-2310 | 5407 | 5408 | 600 | 8 | 2011-04-05 | 29.2 | a4fbd944dd2ad8594eea8a9ecc1199ff |
| SAE\_2\_007\_CP.tif | UP-2312 | 5406 | 5406 | 600 | 8 | 2011-04-05 | 29.2 | e202fc3650bb5b303fca20c4f8763fe3 |
| SAE\_2\_008\_CP.tif | UP-2314 | 5403 | 5392 | 600 | 8 | 2011-04-05 | 29.1 | 7d5a020b7ffc92f5e5f29f657b385db8 |
| SAE\_2\_009\_CP.tif | UP-2316 | 5409 | 5397 | 600 | 8 | 2011-04-05 | 29.2 | f4da2e4189c8425c2d299cde353d413d |
| SAE\_2\_010\_CP.tif | UP-2318 | 5395 | 5398 | 600 | 8 | 2011-04-05 | 29.1 | a6edf70717f66ef7de2c02c1daa91d2d |
| SAE\_2\_011\_CP.tif | UP-2320 | 5407 | 5412 | 600 | 8 | 2011-04-05 | 29.3 | 922d4110abd839b1310adf9b674fc241 |
| SAE\_2\_012\_CP.tif | UP-2322 | 5410 | 5397 | 600 | 8 | 2011-04-05 | 29.2 | d80c0a94151d6b6a3c865c063658ff64 |
| SAE\_2\_013\_CP.tif | UP-2324 | 5413 | 5411 | 600 | 8 | 2011-04-05 | 29.3 | 4b38498b90093817b5bb2355658a22d6 |
| SAE\_2\_014\_CP.tif | UP-2326 | 5402 | 5408 | 600 | 8 | 2011-04-05 | 29.2 | ee54cbf94e3c9984bc6ee102a6b64dee |
| SAE\_2\_015\_CP.tif | UP-2328 | 5394 | 5402 | 600 | 8 | 2011-04-05 | 29.1 | ecb43e9f40447139565ecd166e2ed649 |
| SAE\_2\_016\_CP.tif | UP-2330 | 5399 | 5390 | 600 | 8 | 2011-04-05 | 29.1 | f1ff33d41947a0d8a22368aa2f39a19c |
| SAE\_2\_017\_CP.tif | UP-2332 | 5388 | 5391 | 600 | 8 | 2011-04-05 | 29.0 | df3100e6b3d5232eb5a3e684026dafc1 |
| SAE\_2\_030\_CP.tif | UP-2357 | 5386 | 5391 | 600 | 8 | 2011-04-06 | 29.0 | 3598b798eeacfb727ce1bd35919cad28 |
| SAE\_2\_031\_CP.tif | UP-2359 | 5412 | 5389 | 600 | 8 | 2011-04-06 | 29.2 | 870a05d6b4dd786c15a8ab5df18f5ffa |
| SAE\_2\_032\_CP.tif | UP-2361 | 5412 | 5396 | 600 | 8 | 2011-04-06 | 29.2 | cb1ebfdbcae3f97f68d03206259a18a9 |
| SAE\_2\_033\_CP.tif | UP-2363 | 5413 | 5414 | 600 | 8 | 2011-04-06 | 29.3 | db00b650849f71bc7c6cf6e6c76ab36f |
| SAE\_2\_034\_CP.tif | UP-2365 | 5398 | 5398 | 600 | 8 | 2011-04-06 | 29.1 | d312c1b2e241995243ade1e2e0cfae81 |
| SAE\_2\_035\_CP.tif | UP-2367 | 5396 | 5407 | 600 | 8 | 2011-04-06 | 29.2 | 9b7f9c02c9f2c0554d28a37a000524f2 |
| SAE\_2\_036\_CP.tif | UP-2369 | 5400 | 5396 | 600 | 8 | 2011-04-06 | 29.1 | 781c9ee32d024cddd95a8c61750bc07b |
| SAE\_2\_037\_CP.tif | UP-2371 | 5405 | 5402 | 600 | 8 | 2011-04-06 | 29.2 | 15830628fcb348ed85dc98911428cc56 |
| SAE\_2\_038\_CP.tif | UP-2373 | 5401 | 5392 | 600 | 8 | 2011-04-06 | 29.1 | f79a8fa9433675c8d8274ee1d8362b2d |
| SAE\_2\_039\_CP.tif | UP-2375 | 5392 | 5389 | 600 | 8 | 2011-04-06 | 29.1 | efda80ce7b2c3ee888ea49de3652dc21 |
| SAE\_2\_040\_CP.tif | UP-2377 | 5399 | 5413 | 600 | 8 | 2011-04-06 | 29.2 | 1eac1329241a2e6d0875d816666f5137 |
| SAE\_2\_041\_CP.tif | UP-2379 | 5400 | 5402 | 600 | 8 | 2011-04-06 | 29.2 | 953e41f66bc676464fab2f29efcd995c |
| SAE\_2\_042\_CP.tif | UP-2381 | 5409 | 5402 | 600 | 8 | 2011-04-06 | 29.2 | f1179d4ab125a29690e53994540dc42e |
| SAE\_2\_043\_CP.tif | UP-2383 | 5414 | 5411 | 600 | 8 | 2011-04-06 | 29.3 | e0ae316ee8ff620a6910566808e178b3 |
| SAE\_2\_036\_CP\_b.tif | UP-2369 | 21595 | 21590 | 2400 | 8 | 2019-06-11 | 466.2 | 9d09a429dbc845783f9fe89d1ddb4c2f |
| SAE\_2\_037\_CP\_b.tif | UP-2371 | 21594 | 21603 | 2400 | 8 | 2019-06-11 | 466.5 | 0c236f63eaa399f159cd5945a71ebb39 |
| SAE\_2\_039\_CP\_b.tif | UP-2375 | 21612 | 21597 | 2400 | 8 | 2019-06-11 | 466.8 | 140bc393e64b3d82dfc0b1accca5f33d |
| TLC\_2\_005\_DN.tif | UP-2540 | 2687 | 2690 | 300 | 8 | 2008-10-14 | 7.2 | 698f1783ecc1d05b0169e174eed54061 |
| TLC\_2\_006\_DN.tif | UP-2541 | 2698 | 2692 | 300 | 8 | 2008-10-14 | 7.3 | 6b4391aa1988d83f4da7ab88902415a7 |
| TLC\_2\_007\_DN.tif | UP-2542 | 2702 | 2693 | 300 | 8 | 2008-10-14 | 7.3 | 321101b3aff31bcc260868b3c7a8b9d1 |
| TLC\_2\_008\_DN.tif | UP-2543 | 2712 | 2712 | 300 | 8 | 2008-10-14 | 7.4 | 932c13a903e3baa4f725bdae0f89959f |
| TLC\_2\_009\_DN.tif | UP-2544 | 2698 | 2703 | 300 | 8 | 2008-10-14 | 7.3 | 1b4dac48b36ace3a9729efe5c13fd50b |
| TLC\_2\_010\_DN.tif | UP-2545 | 2699 | 2696 | 300 | 8 | 2008-10-14 | 7.3 | 40f2df5387e96e450697a88a57b0c12f |
| TLC\_2\_011\_DN.tif | UP-2546 | 2705 | 2695 | 300 | 8 | 2008-10-14 | 7.3 | 398daad8e040e9668fa1518e293f3ccf |
| TLC\_2\_012\_DN.tif | UP-2547 | 2699 | 2712 | 300 | 8 | 2008-10-14 | 7.3 | ef804ae547e196a8bdff120a24a5a5fc |
| TLC\_2\_013\_DN.tif | UP-2548 | 2710 | 2710 | 300 | 8 | 2008-10-14 | 7.3 | b00f0e09c07cf6b98e6cda3551fb29df |
| TLC\_2\_014\_DN.tif | UP-2549 | 2706 | 2708 | 300 | 8 | 2008-10-14 | 7.3 | e83c25f7d580e86e1091797d03a2ef8b |
| TLC\_2\_015\_DN.tif | UP-2550 | 2706 | 2714 | 300 | 8 | 2008-10-14 | 7.3 | dcea1c4fafa5977ae05902135e3fdf63 |

… (156 more rows in the original file)

## sites.geojson

[Open the file](inputs/sites.geojson) · map data, 9 KB

```
{
 "type": "FeatureCollection",
 "name": "closed_sites_review",
 "features": [
  {
   "type": "Feature",
   "properties": {
    "site_id": "S01",
    "name": "Carver Shops yard",
    "company_use": "1921-1968",
    "acres": 45.8
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.5243495,
       44.7878295
      ],
      [
       -93.5250938,
       44.7841802
      ],
      [
       -93.5223718,
       44.7792135
      ],
      [
       -93.52065,
       44.7805879
      ],
      [
       -93.521085,
       44.7844083
      ],
      [
       -93.5243495,
       44.7878295
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S02",
    "name": "Penn Slough coal dock",
    "company_use": "1919-1954",
    "acres": 23.9
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.516734,
       44.8125808
      ],
      [
       -93.5154349,
       44.8107052
      ],
      [
       -93.509857,
       44.8083095
      ],
      [
       -93.5093697,
       44.8094073
      ],
      [
       -93.5132007,
       44.8117433
      ],
      [
       -93.516734,
       44.8125808
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S03",
    "name": "Nine Elm substation",
    "company_use": "1938-",
    "acres": 15.7
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.4017167,
       44.8407574
      ],
      [
       -93.4019766,
       44.8392009
      ],
      [
       -93.3999201,
       44.837477
      ],
      [
       -93.3983332,
       44.8378076
      ],
      [
       -93.3993797,
       44.8402102
      ],
      [
       -93.4017167,
       44.8407574
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S04",
    "name": "Cutler Bend ash ponds",
    "company_use": "1941-1974",
    "acres": 13.7
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.370606,
       44.8484965
      ],
      [
       -93.3687324,
       44.847389
      ],
      [
       -93.3650842,
       44.8474007
      ],
      [
       -93.3646331,
       44.8480926
      ],
      [
       -93.3679596,
       44.8490371
      ],
      [
       -93.370606,
       44.8484965
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S05",
    "name": "Cedar Flats pole yard",
    "company_use": "1926-1971",
    "acres": 84.6
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.3548116,
       44.8103152
      ],
      [
       -93.3577324,
       44.8079799
      ],
      [
       -93.3571577,
       44.8037948
      ],
      [
       -93.3541063,
       44.8023045
      ],
      [
       -93.350542,
       44.8052574
      ],
      [
       -93.3515719,
       44.8088966
      ],
      [
       -93.3548116,
       44.8103152
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S06",
    "name": "Eagle Point transformer shop",
    "company_use": "1933-1979",
    "acres": 29.6
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.3294537,
       44.8490097
      ],
      [
       -93.3327609,
       44.8486544
      ],
      [
       -93.3370389,
       44.8451031
      ],
      [
       -93.3350899,
       44.8446101
      ],
      [
       -93.3301346,
       44.8474702
      ],
      [
       -93.3294537,
       44.8490097
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S07",
    "name": "Grand Marsh generating station",
    "company_use": "1923-1986",
    "acres": 19.5
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.3241861,
       44.8127747
      ],
      [
       -93.3255506,
       44.8134352
      ],
      [
       -93.3289993,
       44.8129617
      ],
      [
       -93.3300987,
       44.8121402
      ],
      [
       -93.3299631,
       44.8114295
      ],
      [
       -93.3284284,
       44.8110891
      ],
      [
       -93.3242143,
       44.8121652
      ],
      [
       -93.3241861,
       44.8127747
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S08",
    "name": "Portland Siding tie yard",
    "company_use": "1917-1962",
    "acres": 70.7
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.2968349,
       44.8561451
      ],
      [
       -93.2954384,
       44.8533131
      ],
      [
       -93.2926186,
       44.8520501
      ],
      [
       -93.2884322,
       44.8520491
      ],
      [
       -93.2883397,
       44.8553117
      ],
      [
       -93.2929825,
       44.8574226
      ],
      [
       -93.2968349,
       44.8561451
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S09",
    "name": "Grand Marsh ash disposal area",
    "company_use": "1946-1983",
    "acres": 25.3
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.2885683,
       44.8220156
      ],
      [
       -93.2923177,
       44.8205783
      ],
      [
       -93.2939771,
       44.8183145
      ],
      [
       -93.2915276,
       44.8176528
      ],
      [
       -93.2897233,
       44.818771
      ],
      [
       -93.2885683,
       44.8220156
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S10",
    "name": "Wilkie Road tank farm",
    "company_use": "1929-1975",
    "acres": 87.3
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.2629876,
       44.8598992
      ],
      [
       -93.2663986,
       44.8585049
      ],
      [
       -93.2671024,
       44.8544181
      ],
      [
       -93.2649663,
       44.851699
      ],
      [
       -93.2628596,
       44.8517831
      ],
      [
       -93.2605027,
       44.8542092
      ],
      [
       -93.2607708,
       44.8580804
      ],
      [
       -93.2629876,
       44.8598992
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S11",
    "name": "Hoyt Avenue fill area",
    "company_use": "1934-1970",
    "acres": 41.8
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.2331672,
       44.8544807
      ],
      [
       -93.2355035,
       44.8572801
      ],
      [
       -93.2366598,
       44.8574686
      ],
      [
       -93.2386326,
       44.8558387
      ],
      [
       -93.2377383,
       44.8528887
      ],
      [
       -93.2361991,
       44.8522104
      ],
      [
       -93.2341528,
       44.8525306
      ],
      [
       -93.2331672,
       44.8544807
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S12",
    "name": "Rice Slough ash ponds",
    "company_use": "1939-1977",
    "acres": 72.6
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.2103265,
       44.8202412
      ],
      [
       -93.2125407,
       44.8169774
      ],
      [
       -93.2116097,
       44.8141911
      ],
      [
       -93.2077404,
       44.8115578
      ],
      [
       -93.2059912,
       44.8143535
      ],
      [
       -93.2076225,
       44.8185357
      ],
      [
       -93.2103265,
       44.8202412
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S13",
    "name": "Kettle Lake switchyard",
    "company_use": "1936-",
    "acres": 54.5
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.2043552,
       44.8617556
      ],
      [
       -93.2076051,
       44.8609072
      ],
      [
       -93.209911,
       44.8566602
      ],
      [
       -93.2097554,
       44.8549294
      ],
      [
       -93.2054587,
       44.8563479
      ],
      [
       -93.2036982,
       44.8592308
      ],
      [
       -93.2043552,
       44.8617556
      ]
     ]
    ]
   }
  },
  {
   "type": "Feature",
   "properties": {
    "site_id": "S14",
    "name": "Harlow Street gas plant",
    "company_use": "1908-1951",
    "acres": 7.4
   },
   "geometry": {
    "type": "Polygon",
    "coordinates": [
     [
      [
       -93.2037139,
       44.8396295
      ],
      [
       -93.204808,
       44.8402433
      ],
      [
       -93.2059233,
       44.8400522
      ],
      [
       -93.2065681,
       44.8395577
      ],
      [
       -93.2058583,
       44.8385048
      ],
      [
       -93.2049893,
       44.8385622
      ],
      [
       -93.2040552,
       44.8388124
      ],
      [
       -93.2037139,
       44.8396295
      ]
     ]
    ]
   }
  }
 ]
}
```

## terrain\_150m.asc

[Open the file](inputs/terrain_150m.asc) · ASC file, 258 KB

```
ncols 268
nrows 164
xllcorner 449925
yllcorner 4951950
cellsize 150
NODATA_value -9999
288.7 288.8 289.6 290.8 290.5 288.6 285.8 283.3 282.3 281.8 279.4 276.3 275.1 274.4 273.4 273.6 274.1 272.9 270.6 269.1 268.8 268.2 267.6 267.5 267.4 268.0 268.7 268.3 267.7 268.1 268.3 268.4 269.8 272.6 275.2 277.4 280.3 284.0 287.9 291.1 292.8 293.3 292.8 291.0 288.5 286.2 283.7 280.1 275.5 270.8 266.4 263.6 262.8 261.9 260.0 258.4 257.7 257.5 257.3 256.9 256.7 256.8 257.2 257.5 257.7 257.8 257.8 257.9 259.3 261.6 263.3 263.2 262.4 262.5 263.2 263.4 263.0 262.6 262.6 262.8 262.4 261.7 262.1 263.5 262.7 259.9 258.2 258.1 258.3 257.8 256.9 256.3 256.0 255.7 255.6 255.4 255.7 256.8 257.8 258.2 257.4 256.1 255.5 256.0 257.3 258.9 260.4 260.9 261.2 262.1 262.1 260.4 259.4 260.2 261.6 263.0 263.8 264.2 265.0 267.1 269.9 271.9 272.3 273.0 275.7 278.5 280.1 281.2 282.4 283.3 281.9 279.1 277.4 276.9 275.9 274.7 273.9 272.5 271.1 270.3 269.8 269.3 267.5 264.0 260.8 260.2 261.2 262.1 263.8 266.0 266.9 267.7 269.9 270.8 269.7 269.2 270.4 271.5 270.1 266.9 265.2 266.0 267.9 268.3 267.1 265.6 263.0 260.2 259.5 260.3 261.4 262.8 264.7 267.6 270.9 273.5 274.7 275.4 277.3 280.3 282.8 284.6 286.0 285.8 284.2 282.2 280.6 280.2 281.0 282.6 283.0 281.3 279.3 278.8 280.0 281.3 281.3 279.6 275.7 272.8 273.6 276.3 277.6 276.7 275.0 272.7 269.3 264.8 261.2 260.7 262.1 262.4 261.3 261.0 261.3 260.4 258.9 257.5 256.2 256.6 257.9 258.6 259.5 260.5 259.8 256.6 253.0 251.6 252.2 252.6 251.4 249.8 248.5 247.2 246.7 247.7 249.2 249.7 249.2 250.0 252.1 253.6 254.7 256.9 259.5 261.4 263.4 265.0 265.1 265.7 268.1 269.2 268.5 269.7 272.8 274.8 275.2 274.6 274.3 275.2 277.9 280.1 278.8 275.9 275.0 275.6 275.2 274.3
289.1 289.6 290.0 290.1 289.5 288.2 286.1 283.6 282.5 282.0 280.0 277.0 275.3 274.1 272.6 272.3 272.6 271.6 269.6 268.6 268.7 268.7 267.8 267.0 267.2 268.4 269.6 269.5 268.9 268.8 268.8 268.8 270.1 272.8 275.6 278.3 281.4 284.7 287.6 289.9 291.4 291.9 291.6 290.3 288.2 286.1 283.6 280.0 275.9 272.1 268.1 264.9 263.4 262.2 260.3 258.9 258.7 259.3 259.0 258.2 257.9 257.6 257.3 257.2 257.2 257.2 257.5 258.0 259.0 260.5 261.8 261.7 261.4 262.1 263.2 263.5 263.2 262.9 262.5 261.7 260.4 259.0 259.2 260.9 261.3 259.5 257.7 256.9 256.7 256.3 255.5 255.1 255.2 255.3 255.2 255.1 255.9 257.4 258.7 259.0 258.1 256.9 256.6 256.7 256.9 257.4 258.3 258.8 259.2 260.2 260.6 259.5 258.6 259.2 260.6 262.0 263.4 264.7 266.0 268.1 270.7 272.4 272.7 273.3 275.5 278.1 279.7 280.9 282.3 283.0 281.9 279.9 278.8 277.5 275.4 273.6 273.0 272.3 271.2 270.4 269.8 268.9 266.7 263.5 261.2 261.2 261.8 261.9 262.9 265.0 266.3 267.7 269.6 270.3 269.7 269.9 271.3 271.9 270.0 267.0 266.0 267.1 268.5 269.0 268.3 266.6 263.7 261.3 261.0 261.8 262.9 264.1 265.5 267.7 270.5 273.5 275.2 275.9 277.7 280.4 282.2 282.9 283.5 283.5 282.8 282.1 281.6 281.4 281.6 282.3 282.5 280.8 278.7 278.3 279.6 280.3 279.8 277.6 273.9 271.6 272.7 275.4 276.5 275.6 274.1 272.3 269.9 266.6 263.6 262.6 262.6 261.4 259.7 259.8 261.0 260.9 259.6 258.5 257.9 258.4 259.3 259.4 259.5 259.9 259.3 256.8 253.7 252.1 252.0 251.6 250.0 248.5 247.6 246.7 246.4 247.2 248.5 248.9 248.6 249.7 251.8 253.6 255.3 257.9 260.4 262.0 263.3 264.1 263.6 263.4 265.1 266.6 267.2 268.9 271.6 273.7 274.6 274.5 274.4 275.7 278.1 279.4 278.5 277.1 276.8 276.7 275.4 273.8
289.5 290.2 290.3 289.5 288.8 288.1 286.5 284.2 282.6 281.5 279.5 276.9 275.2 274.0 272.6 271.8 271.4 270.1 268.4 267.8 268.4 268.8 268.0 267.0 267.3 268.8 270.3 270.6 270.1 269.5 269.2 269.3 270.5 273.0 276.0 279.4 282.7 285.3 287.1 288.7 290.1 290.6 290.4 289.3 287.4 285.3 282.5 278.7 275.2 272.3 269.1 265.9 263.8 262.3 260.6 259.2 259.3 260.1 260.1 259.3 258.9 258.5 257.9 257.5 257.0 256.4 256.9 258.1 258.8 259.6 260.5 260.7 260.8 261.7 262.5 262.2 262.1 262.4 262.5 261.5 259.7 257.9 257.7 259.4 260.4 259.4 257.7 256.3 255.5 254.5 253.5 253.2 254.0 255.0 255.2 255.4 256.3 257.6 258.9 259.6 259.4 258.5 257.8 257.2 256.6 256.3 256.6 257.1 257.7 258.8 259.6 259.3 258.9 259.1 259.5 260.3 262.0 264.0 266.1 268.9 271.7 273.1 273.1 273.4 275.1 277.2 278.5 279.4 280.4 280.7 280.2 279.9 279.8 278.6 275.9 273.5 272.6 272.2 271.2 270.1 269.0 267.5 265.4 263.1 262.1 262.5 262.7 262.4 262.9 264.4 265.7 267.4 269.1 269.5 269.6 270.7 272.3 272.4 269.9 267.2 267.0 268.3 269.0 269.3 269.3 267.5 264.3 262.4 263.1 264.5 265.7 266.6 267.2 268.0 269.7 272.5 274.8 276.2 278.3 280.8 281.7 281.2 281.0 281.2 281.5 282.1 282.5 282.5 282.1 282.1 281.8 280.1 278.2 277.9 278.9 279.0 277.8 275.5 272.7 271.2 272.4 274.5 275.1 274.5 273.6 272.3 270.4 267.9 265.4 263.9 262.8 260.7 258.6 258.7 260.3 260.8 260.2 259.5 258.9 258.9 259.4 259.6 259.7 260.1 259.9 258.2 255.7 253.8 252.7 251.1 249.0 247.2 246.2 245.8 246.2 247.2 247.8 247.6 247.6 249.4 252.0 254.2 256.5 259.0 260.9 262.0 263.0 263.4 262.5 261.9 263.1 264.9 266.5 268.5 270.9 273.1 274.5 274.8 274.7 275.7 277.2 277.8 277.9 278.2 278.1 277.5 276.0 274.3
288.8 289.4 289.3 288.8 288.5 288.1 286.6 284.2 282.0 280.1 278.0 276.1 274.9 274.0 273.1 272.1 270.6 268.8 267.5 267.3 268.1 268.7 268.3 267.7 267.8 268.6 269.6 270.4 270.3 269.7 269.5 270.0 271.3 273.5 276.2 279.4 282.7 285.0 286.4 287.7 288.7 289.0 288.8 287.8 286.0 284.0 281.0 277.3 274.0 271.5 269.0 266.3 264.2 262.6 261.0 259.4 258.6 259.2 259.7 259.5 259.4 259.2 258.7 258.1 257.2 256.2 256.5 257.8 258.5 259.1 260.0 260.6 261.0 261.6 261.7 261.0 261.1 262.3 263.2 262.9 261.5 259.8 259.4 260.4 260.6 259.5 258.4 257.6 256.4 254.8 253.1 252.6 254.0 256.0 256.8 256.9 256.8 256.7 257.5 259.1 260.2 259.8 258.4 257.0 256.4 256.5 256.9 257.2 257.7 258.4 259.4 259.9 260.3 260.1 259.2 259.1 260.6 262.7 265.3 268.6 271.5 272.7 272.6 272.9 274.4 276.1 276.9 277.4 277.7 278.1 278.6 279.4 279.8 278.9 276.4 273.5 272.2 271.8 271.0 269.9 268.2 266.3 264.6 263.5 263.3 263.6 263.7 263.5 263.6 264.0 265.0 267.0 268.4 268.8 269.7 271.7 273.4 272.8 270.1 267.8 268.0 269.0 268.8 268.6 268.8 267.6 264.7 263.2 264.4 266.1 267.2 268.0 268.4 268.3 269.0 271.2 273.9 276.3 278.9 281.3 281.7 280.5 279.7 279.7 280.5 281.7 282.5 282.4 282.2 282.3 281.9 280.5 278.9 278.5 279.1 278.9 277.2 274.9 273.0 272.0 272.5 273.2 273.0 272.6 272.8 272.3 270.4 267.8 265.3 263.5 262.4 260.9 259.0 258.4 259.2 259.9 260.1 259.9 258.9 258.1 257.9 258.5 259.6 260.6 260.7 259.4 257.1 255.0 253.1 251.3 249.3 247.2 245.5 245.2 246.5 247.9 248.0 247.0 246.9 249.3 252.5 255.3 258.0 260.0 260.9 261.7 263.0 263.5 262.9 262.4 263.4 265.2 267.2 269.3 271.5 273.4 274.4 274.1 273.5 273.8 274.8 275.9 277.1 277.9 277.6 277.4 277.0 276.2
285.8 286.1 286.3 286.5 287.1 286.9 285.3 282.7 280.2 277.8 275.9 274.9 274.4 273.8 273.2 272.2 270.4 268.8 267.8 267.2 267.6 268.4 268.7 268.5 268.3 267.9 267.8 268.6 269.3 269.3 269.4 270.5 272.0 273.9 275.9 278.3 281.3 283.5 285.0 286.1 286.3 285.9 285.6 285.2 284.4 282.8 280.1 276.8 273.3 270.3 268.2 266.3 264.5 263.0 261.3 259.4 258.0 257.9 258.7 259.3 259.4 259.3 258.9 258.2 257.3 256.5 256.6 257.1 257.4 257.8 258.8 260.0 260.9 261.4 261.5 261.6 262.3 263.4 264.1 264.1 263.7 262.5 261.7 261.6 261.1 259.9 259.3 259.2 258.9 257.7 255.6 254.2 255.2 257.6 258.9 258.6 257.3 256.1 256.6 258.4 259.9 259.7 258.1 256.7 256.8 257.4 258.0 258.3 258.2 258.3 259.2 260.0 260.6 260.5 259.5 259.1 260.2 262.1 264.7 267.5 269.8 271.1 271.5 272.1 273.5 274.9 275.8 276.2 276.6 277.4 278.5 279.1 279.0 278.0 275.5 272.3 270.8 270.8 270.5 269.7 267.7 265.8 264.8 264.1 263.8 263.9 264.3 264.5 264.1 263.9 265.1 267.3 268.5 268.9 270.3 272.7 274.5 273.7 271.2 269.3 269.1 269.1 268.2 267.6 267.8 267.3 265.6 264.7 265.3 266.0 266.6 267.8 268.7 268.9 269.3 271.1 273.8 276.5 279.0 281.3 282.1 281.0 279.8 279.5 280.1 281.2 281.6 281.3 281.3 282.0 282.1 281.3 279.9 279.4 280.0 279.7 277.6 275.3 273.9 272.7 272.0 271.3 270.3 270.2 271.6 272.0 270.1 267.1 264.2 262.1 261.3 260.7 259.6 258.7 258.6 259.2 260.1 259.9 258.7 257.4 256.9 257.6 259.1 260.5 260.5 258.9 256.8 254.8 253.1 252.0 250.7 248.4 246.0 245.6 247.4 249.4 249.4 247.9 247.6 249.8 253.1 256.1 259.1 260.9 261.2 261.7 263.1 264.0 263.8 263.8 264.7 266.3 268.2 270.3 272.3 273.5 273.5 272.3 271.3 271.4 272.6 274.0 275.3 275.8 275.7 276.4 277.4 277.7
282.0 281.9 282.0 282.7 283.6 283.7 282.4 280.4 278.0 275.5 273.6 273.0 273.1 273.0 272.7 272.0 270.9 270.0 268.6 267.0 266.5 267.5 268.6 269.1 268.8 267.8 266.7 267.1 268.4 268.8 269.1 270.3 272.1 273.9 275.2 276.9 279.4 281.5 283.0 283.9 283.7 283.1 282.6 282.6 282.7 281.5 279.1 276.0 272.0 268.2 266.2 265.6 264.7 263.1 261.3 259.7 258.3 257.7 258.2 258.8 258.9 258.9 258.5 257.7 257.0 256.9 257.0 256.8 256.4 256.4 257.3 259.0 260.4 261.2 262.0 263.2 264.3 264.5 264.1 264.4 265.3 264.7 263.3 262.3 261.7 260.8 260.0 260.0 260.8 261.0 259.0 256.5 256.6 258.9 260.3 260.0 258.6 257.4 257.5 258.7 259.3 258.6 257.4 257.3 258.3 259.1 259.1 258.7 258.1 258.0 258.8 259.3 259.8 260.4 260.5 260.5 260.8 262.0 264.0 265.8 267.5 269.4 270.8 271.6 272.5 273.7 274.9 275.7 276.2 277.2 278.1 278.3 278.0 276.9 274.5 271.6 270.2 270.2 269.9 268.8 266.9 265.4 265.0 264.6 263.9 263.7 264.4 265.5 265.2 264.7 266.3 268.6 269.4 269.2 270.0 272.2 274.2 274.1 272.5 271.0 270.2 269.2 268.3 268.1 268.2 267.8 266.9 266.7 266.9 266.6 266.5 267.8 269.5 270.3 270.9 272.5 274.7 276.4 278.3 280.8 282.2 281.8 280.7 280.0 280.1 280.6 280.4 279.5 279.2 280.0 280.8 280.5 279.4 279.1 279.8 279.2 276.9 274.8 273.6 272.1 270.4 269.2 268.3 268.7 270.6 271.6 269.8 266.6 263.4 260.9 260.1 259.9 259.6 259.2 258.9 259.4 259.9 259.4 258.1 257.2 257.0 257.8 259.2 260.1 259.5 257.9 256.1 254.6 253.6 253.3 252.2 249.6 247.1 246.8 248.6 250.7 250.9 249.4 249.0 250.8 253.4 256.1 259.1 261.1 261.9 262.6 263.7 264.2 264.3 264.5 265.4 267.0 268.8 270.4 271.8 272.5 272.1 270.9 270.1 270.4 271.4 272.3 272.9 273.3 273.8 275.0 276.3 277.1
278.5 278.3 278.4 278.7 279.2 279.4 279.0 277.8 276.1 273.8 271.8 271.0 270.9 271.2 271.4 271.3 271.2 270.6 268.8 266.5 265.7 266.4 267.8 268.8 269.0 268.3 267.3 267.1 268.0 268.8 269.3 270.6 272.5 274.2 275.1 276.0 277.7 279.3 280.6 281.7 282.0 281.7 281.3 281.3 281.2 279.8 277.3 274.2 269.9 265.8 264.3 264.8 264.8 263.4 261.6 260.3 259.2 258.5 258.8 259.0 258.6 258.5 258.1 256.8 256.0 256.1 256.8 256.9 256.4 256.1 256.9 258.3 259.6 260.8 262.2 263.8 265.1 264.9 264.1 264.8 266.3 266.2 264.4 262.8 262.3 262.0 261.1 260.7 261.8 262.7 261.1 258.5 258.2 259.9 261.1 260.9 260.0 259.5 259.3 259.3 259.3 258.5 258.0 258.9 260.4 260.9 260.1 258.6 257.6 257.6 258.5 259.1 259.6 260.5 261.3 261.6 261.3 261.6 262.8 264.1 265.6 267.8 270.0 271.3 271.9 272.7 273.9 274.6 274.9 275.6 276.2 276.4 276.4 276.0 274.7 272.7 271.6 271.2 270.0 268.0 265.9 265.1 265.6 265.6 264.8 264.3 265.5 267.3 267.1 265.9 267.2 269.4 269.5 268.4 268.3 270.0 272.2 273.0 272.7 271.8 270.6 269.4 269.0 269.5 269.5 268.5 267.8 268.2 268.7 268.3 267.9 269.0 270.7 271.6 272.5 274.2 275.8 276.4 277.7 280.3 281.9 281.7 281.0 280.2 279.9 279.9 279.2 278.0 277.5 278.1 278.9 278.6 277.6 277.5 277.9 276.9 274.6 272.7 271.7 270.2 268.6 267.8 267.7 268.4 269.8 270.4 269.2 266.4 263.6 261.5 260.4 259.8 259.7 259.8 259.7 259.5 259.2 258.5 257.8 257.3 257.8 258.8 259.4 259.4 258.5 256.9 255.5 254.3 253.5 253.4 252.5 249.9 247.5 247.2 248.8 250.4 250.6 249.7 249.8 251.4 253.6 256.1 258.7 260.9 262.6 263.9 264.4 264.3 264.2 264.4 265.2 267.2 269.4 270.5 270.7 270.6 270.5 270.2 270.1 270.3 270.6 270.8 270.9 271.3 272.3 273.4 274.2 274.9
275.8 275.8 275.9 275.7 275.6 275.9 276.0 275.5 274.3 272.5 270.5 269.2 268.8 269.4 270.2 270.4 270.4 269.5 267.3 265.2 264.6 265.2 266.3 267.7 268.7 268.8 268.4 267.6 267.5 268.7 270.4 271.9 273.4 274.6 275.4 276.0 277.1 278.2 279.2 280.4 281.2 281.0 280.4 280.1 279.7 278.0 275.2 271.8 267.6 264.1 263.3 264.0 263.9 262.6 261.0 260.0 259.4 259.4 259.8 259.3 258.2 257.8 257.2 255.9 254.7 254.3 255.2 256.2 256.2 256.1 256.9 257.5 258.0 259.3 261.2 263.0 264.6 264.9 264.2 264.8 266.4 266.7 265.3 263.8 263.3 263.5 263.0 262.2 262.3 262.5 261.3 259.8 259.8 261.0 261.7 261.3 260.8 260.8 260.5 260.0 259.9 259.7 259.6 260.5 261.7 261.9 260.8 258.7 257.0 256.9 257.9 258.9 259.7 260.3 260.5 260.3 259.9 260.0 261.4 263.0 264.4 266.1 268.4 270.4 271.0 271.6 272.7 273.4 273.7 274.2 274.4 274.3 274.5 275.1 275.1 274.3 273.7 273.4 271.8 268.9 266.0 265.1 266.0 266.6 265.8 265.5 266.9 268.8 268.3 266.8 267.8 269.6 269.1 267.6 267.1 268.1 270.0 271.6 272.4 272.1 270.7 269.3 269.0 269.5 269.4 268.4 267.9 268.5 269.4 269.6 269.4 270.1 271.2 272.0 273.4 275.4 276.5 276.6 277.6 279.7 280.6 280.2 280.0 279.8 279.4 278.9 278.4 277.5 277.3 277.8 278.0 277.4 276.4 275.8 275.2 273.7 271.6 270.3 269.6 268.6 267.7 267.5 267.7 268.2 268.4 268.4 267.4 265.4 263.8 263.0 262.0 260.6 260.1 260.6 260.5 259.4 258.2 258.0 258.2 258.1 258.7 259.5 259.5 258.8 257.4 255.9 254.9 253.7 252.4 251.9 251.3 249.3 247.0 246.4 247.3 248.5 249.0 249.3 250.5 252.1 254.0 256.3 258.2 259.8 261.7 263.3 263.4 263.2 263.3 263.6 264.6 267.1 269.7 270.6 270.0 269.3 269.6 269.9 269.9 269.9 269.5 268.9 268.8 269.4 270.7 271.4 271.8 272.4
273.7 273.7 273.9 273.6 273.4 273.7 273.8 273.0 272.2 271.0 269.4 268.0 267.6 268.5 269.4 269.2 268.6 267.2 264.9 263.1 262.8 263.5 264.7 266.6 268.3 268.9 268.9 268.1 267.5 268.8 271.2 272.9 273.7 274.2 274.9 276.0 277.4 278.5 279.0 279.9 280.5 279.9 278.8 278.2 277.7 276.0 272.8 268.8 265.0 262.4 261.9 262.3 261.7 260.3 259.2 258.5 258.4 259.3 260.1 259.2 257.6 256.9 256.3 255.4 254.1 253.0 253.3 254.4 254.8 255.4 256.7 257.0 256.8 257.6 259.5 261.5 263.2 264.1 263.7 263.7 265.0 266.2 266.1 265.1 264.6 264.9 264.5 263.4 262.6 262.0 261.2 261.1 261.9 262.6 262.5 261.6 261.0 261.5 261.5 261.0 261.1 261.1 260.9 261.4 262.3 262.4 261.3 258.9 256.7 255.8 256.2 257.5 258.9 259.4 258.7 257.6 256.8 257.2 259.1 261.6 263.0 263.9 265.9 268.3 269.4 270.1 271.7 273.0 273.8 274.2 273.7 273.0 273.1 274.0 274.4 274.2 274.6 274.9 273.8 270.7 267.0 265.1 265.4 266.0 265.7 265.5 266.6 267.7 267.6 267.5 269.1 270.6 269.9 268.3 267.8 268.1 269.2 271.0 272.5 272.5 270.8 269.0 268.1 268.4 268.7 268.4 268.3 268.8 269.6 270.2 270.4 271.1 272.0 272.8 274.4 276.0 276.5 276.6 277.4 278.5 278.7 278.5 279.1 279.4 278.8 278.2 278.1 277.8 277.6 277.6 277.1 276.4 275.4 274.1 272.7 270.9 269.3 268.7 268.7 268.4 268.0 267.9 267.9 267.5 266.7 266.0 264.8 263.2 262.5 262.9 262.4 261.0 260.3 260.6 260.4 259.0 257.8 258.1 258.8 258.6 258.9 259.8 260.2 259.3 257.3 255.2 254.1 253.1 251.8 251.0 250.6 249.1 247.2 246.4 246.8 247.8 249.0 250.4 251.7 252.6 253.9 256.0 257.4 258.1 259.4 260.5 260.4 260.6 261.5 262.4 263.9 266.4 268.7 269.3 268.8 268.5 269.2 269.5 269.0 268.7 268.1 267.1 266.7 267.5 269.0 269.6 269.9 270.5
271.6 271.3 271.4 271.4 271.1 271.1 270.7 269.8 269.2 268.6 267.6 266.9 266.8 267.5 267.8 267.0 266.0 264.9 263.2 262.0 262.0 262.7 263.8 265.6 267.4 268.3 269.0 269.1 268.9 269.9 271.9 273.3 273.6 273.3 273.7 275.3 277.3 278.3 278.2 278.5 278.8 277.8 276.3 275.3 274.9 273.5 270.2 266.0 262.6 260.7 259.9 259.8 259.5 258.9 258.4 257.8 257.7 258.8 259.6 259.0 258.2 257.6 256.8 255.5 254.0 252.6 252.2 252.5 253.2 254.6 256.3 256.7 256.2 256.5 258.3 260.4 262.1 263.1 263.1 262.8 263.7 265.6 266.7 266.3 265.4 265.1 264.7 263.9 263.0 262.3 262.0 262.6 263.6 263.9 263.1 261.7 261.2 261.9 262.1 261.6 261.8 261.8 261.3 261.4 262.1 262.2 261.3 259.2 257.0 255.6 255.2 256.2 257.6 257.8 256.8 255.2 253.8 254.0 256.4 259.3 260.8 261.2 262.9 265.6 267.2 268.4 270.7 273.1 274.4 274.5 273.5 272.6 272.6 272.9 272.7 272.6 273.1 273.9 273.8 271.8 268.6 266.2 265.4 265.0 264.4 264.3 264.8 265.5 266.4 268.2 270.4 271.6 270.8 269.5 269.1 269.0 269.5 271.2 272.7 272.3 270.4 268.6 267.9 268.3 269.2 269.6 269.8 270.1 270.3 270.5 270.9 272.4 274.1 275.0 276.0 276.6 276.6 277.0 277.6 278.0 278.0 278.5 279.7 280.0 279.0 278.3 278.3 277.9 277.2 276.4 275.1 273.9 273.0 271.8 270.6 269.4 268.3 268.1 268.4 268.3 268.1 268.1 268.0 267.2 265.8 264.1 262.3 260.5 259.9 260.6 260.9 260.3 259.5 259.1 258.6 257.6 257.2 258.0 258.6 258.2 258.3 259.7 260.9 260.7 258.5 255.7 254.0 253.2 252.2 251.7 251.4 250.2 248.4 247.4 247.8 249.1 250.7 252.1 252.8 252.7 253.5 255.5 257.2 258.0 259.1 259.5 259.1 259.3 260.4 262.0 264.1 265.9 267.0 267.4 267.4 267.8 268.7 268.8 267.9 267.1 266.7 266.4 266.2 266.4 266.9 267.3 268.1 269.2
268.8 268.4 268.6 268.9 268.4 267.7 266.9 266.2 265.8 265.5 265.4 265.7 266.0 265.9 265.2 264.1 263.5 263.1 262.5 262.3 262.8 263.6 264.4 265.3 266.6 267.6 269.0 270.2 270.7 271.4 272.8 274.0 274.0 273.2 273.2 274.8 276.6 277.0 276.3 276.4 276.6 275.6 273.9 272.8 272.2 271.1 268.2 264.6 261.8 260.3 259.2 258.8 259.1 259.7 260.1 259.8 259.3 259.5 259.7 259.7 260.0 259.8 258.3 256.0 253.9 252.4 251.4 251.1 251.9 253.8 255.3 255.5 255.0 255.9 258.4 260.7 262.0 262.9 263.5 263.5 264.0 265.8 267.4 267.3 266.3 265.4 264.9 264.6 263.9 263.3 263.3 263.7 264.1 263.9 262.8 261.4 261.1 261.8 262.0 261.5 261.6 261.8 261.1 260.8 261.3 261.5 260.8 259.7 258.2 256.7 256.1 256.6 257.2 256.5 255.1 253.4 252.0 252.2 254.5 257.0 258.3 258.7 260.0 262.8 265.1 266.8 269.3 272.2 273.8 273.9 273.1 272.8 273.1 273.0 272.3 271.7 271.6 271.9 272.1 271.7 269.9 267.7 265.9 264.3 263.2 263.2 264.0 264.7 266.0 268.2 270.2 271.1 270.6 269.7 269.4 269.5 269.9 271.1 272.0 271.5 269.8 268.5 268.6 269.6 270.6 271.2 271.6 271.6 271.2 270.8 271.2 273.5 275.9 277.1 277.4 277.3 277.3 277.9 278.2 278.0 278.2 279.4 280.8 280.9 279.3 278.3 278.1 277.3 276.1 274.6 272.8 271.0 269.7 269.0 269.2 269.1 268.2 267.4 267.4 267.3 266.9 266.9 267.3 267.0 265.5 262.9 260.3 258.3 257.3 257.7 258.6 258.9 258.3 257.3 256.5 256.2 256.8 257.8 258.3 257.8 257.9 259.3 260.8 261.3 260.1 257.3 255.0 253.9 253.4 253.2 253.0 251.8 249.8 248.3 248.7 250.5 252.3 253.1 253.2 253.0 253.6 255.6 257.9 259.8 261.0 261.1 260.6 260.4 261.1 263.2 265.4 266.0 265.9 266.1 266.6 266.9 267.3 267.3 266.5 265.5 265.5 266.4 266.6 265.5 264.2 264.3 266.2 268.4
265.9 265.6 266.0 266.3 265.9 265.1 264.5 264.2 263.8 263.4 263.4 264.1 264.8 264.6 263.4 262.3 262.1 262.3 262.4 263.1 264.2 265.3 266.0 266.3 266.9 267.7 269.0 270.4 271.1 271.9 273.1 274.2 274.3 273.7 273.8 274.8 275.9 275.7 274.7 274.7 274.8 273.9 272.4 271.2 270.5 269.4 267.1 264.2 262.2 261.1 259.9 259.1 259.6 260.9 262.2 262.7 262.5 261.9 261.2 261.2 261.7 261.1 259.1 256.5 254.2 252.7 251.5 250.7 250.8 252.0 253.2 253.6 254.0 256.1 259.2 261.3 262.2 262.9 263.9 264.4 264.4 265.0 266.5 267.5 267.5 266.9 266.2 265.4 264.3 263.8 264.1 264.3 263.8 263.3 262.6 261.6 261.1 261.6 261.8 261.5 261.8 262.1 261.2 260.7 261.2 261.2 260.8 260.7 259.7 258.3 257.4 257.4 257.1 255.8 254.1 252.4 251.4 251.9 253.6 255.3 256.2 256.4 257.3 260.2 263.3 265.5 267.7 269.9 271.3 271.9 271.9 272.3 273.2 273.4 272.7 272.0 271.7 271.4 271.2 271.0 270.0 268.2 266.1 264.1 263.1 263.5 264.6 265.4 266.3 267.6 268.8 269.7 269.9 269.5 269.3 269.8 270.3 270.4 270.5 270.2 269.1 268.7 269.6 270.8 271.4 271.7 272.2 272.4 272.2 271.7 272.2 274.2 276.5 277.7 277.7 277.3 277.5 278.2 278.3 277.7 277.9 279.3 280.6 280.4 278.8 277.9 277.7 276.8 275.2 273.5 271.8 269.9 268.2 267.6 268.2 268.4 267.4 266.1 265.5 265.3 264.7 264.5 265.0 265.3 264.4 261.9 259.3 257.1 255.5 255.5 256.7 257.5 257.3 256.6 256.2 256.7 257.6 258.4 258.7 258.3 258.1 258.8 260.0 261.0 260.7 258.5 256.1 255.0 254.8 254.7 254.3 253.2 251.0 249.1 249.3 251.0 252.7 253.5 253.4 253.4 254.3 256.5 259.1 261.1 262.0 262.0 262.0 261.9 262.3 264.4 266.6 266.3 265.3 265.5 266.2 266.2 265.7 265.5 264.9 264.1 264.5 265.9 266.4 264.8 262.4 262.3 264.8 267.4

… (the rest is in the original file)
```
