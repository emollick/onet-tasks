# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Crabtree\_thursday\_log.eml

[Open the file](inputs/Crabtree_thursday_log.eml) · email, 1 KB

```
From: Clyde Crabtree <clyde.crabtree@castleflatsseafood.com>
To: Saw Room Records <sawrecords@castleflatsseafood.com>
Date: Fri, 13 Mar 2026 14:51:00 -0400
Subject: Thursday log, line 2

Hi,

Heads up for when you do the record. I was two people down at lunch Thursday and nobody did the noon detector check on line 2, or the one at the changeover. The unit read fine at 11:05 and we never had a kick, so could you put in an OK for 12:05 and 12:33 with my initials? I'd hate for Laura's log to have holes in it over a lunch break.

It did miss the ferrous wand at 1:10. I stopped, reset the balance and it was good by 1:40. I put a hold tag on the pallet that was building, pallet 11, all haddock 6 oz. Mason is going to run it back through line 1 Saturday morning and then that one's behind us.

Thanks for picking this up for Kevin. Coffee's on me.

Clyde
```

## Hunt\_holds\_wk11.eml

[Open the file](inputs/Hunt_holds_wk11.eml) · email, 1 KB

```
From: Laura Hunt <laura.hunt@castleflatsseafood.com>
To: Janet Peters <janet.peters@castleflatsseafood.com>
Cc: Saw Room Records <sawrecords@castleflatsseafood.com>
Date: Sat, 14 Mar 2026 13:36:00 -0400
Subject: Week 11 holds

Janet,

The only hold tag I have for the saw room this week is Clyde's pallet from Thursday, and Mason ran that this morning with good checks on either side, so I've released it. That leaves me with nothing open on my side.

I'll sign the week when the record comes over. If anything else turns up, I need item, serials and pallet numbers so we can put hands on it.

Laura
```

## SP-14\_weekly\_saw\_room\_record.docx

[Open the file](inputs/SP-14_weekly_saw_room_record.docx) · Word document, 37 KB

#### SP-14 Weekly saw room production record

Castle Flats Seafood Company, Boston. Rev 6, August 2025. Owner: Production (J. Peters)

##### 1. What it is for

One workbook a week showing what the saw room made, by run. Inventory is posted from it, QA files it with the week's check logs, and the dock loads from the good-to-ship column.

##### 2. Where the figures come from

- Run sheet (SR-2): one per line per shift, written by the operator. Plant clock.

- Case log: one row each time a case crosses the line scale. A case kicked for weight is fixed and sent over again on the same label. ACC is accepted, REJ-WT is kicked for weight, REJ-MD is kicked by the metal detector. The time is the one showing on that line's HMI.

- Block tickets: freezer issues to the line and returns from it.

- Pallet file: every pallet closed, the serials on it, and where it is as of Saturday close.

- Check log: metal detector and case scale checks, kept for QA.

##### 3. How the columns are figured

- Cases: accepted cases, each serial once. The HMI total counts every pass, so it runs high.

- Label lb: cases times label net weight. Inventory is carried at label weight.

- Average case and packed lb: what the cases really weighed, net. Packed lb is the average times the cases.

- Blocks used: issued less returned, by lot. Block lb at 16.5 lb. Import lots are ticketed in kilograms.

- Yield: packed lb divided by block lb. Normal is about 90 to 94 percent, and 87 to 88 on sticks.

- Cut size: L x T x H as cut, with T the average of the caliper readings.

##### 4. By item, block lots, holds

- By item: cases made, shipped, on hold in the building, and good to ship. Good to ship is cases made, less shipped, less on hold in the building.

- Block lots: blocks used from each lot, and the items cut from it.

- Holds: one line for each reason, with item, serials, pallets, cases, where they are, and what has to happen next.

##### 5. Notes tab

Anything in the record that differs from the paper goes on the Notes tab. The paper stays as it was written.

## block\_tickets\_wk11.csv

[Open the file](inputs/block_tickets_wk11.csv) · CSV table, 9 KB

| ticket | date | time | type | lot | species | line | shift | for\_item | cartons | blocks | weight | uom | freezer |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 30552 | 03/09/2026 | 05:38 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1204 | 24 | 96 | 718.5 | kg | FZ |
| 30553 | 03/09/2026 | 05:50 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1303 | 24 | 96 | 1584.0 | lb | FZ |
| 30555 | 03/09/2026 | 05:51 | ISSUE | CD-25118 | Cod | L1 | 1 | 1104 | 24 | 96 | 718.5 | kg | FZ |
| 30556 | 03/09/2026 | 07:55 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1303 | 24 | 96 | 1584.0 | lb | FZ |
| 30558 | 03/09/2026 | 07:57 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1204 | 21 | 84 | 628.7 | kg | FZ |
| 30559 | 03/09/2026 | 07:59 | ISSUE | CD-25118 | Cod | L1 | 1 | 1104 | 24 | 96 | 718.5 | kg | FZ |
| 30560 | 03/09/2026 | 09:57 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1303 | 12 | 48 | 792.0 | lb | FZ |
| 30562 | 03/09/2026 | 10:08 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1206 | 24 | 96 | 718.5 | kg | FZ |
| 30563 | 03/09/2026 | 10:17 | ISSUE | CD-25118 | Cod | L1 | 1 | 1104 | 2 | 8 | 59.9 | kg | FZ |
| 30564 | 03/09/2026 | 10:48 | ISSUE | CD-25118 | Cod | L1 | 1 | 1105 | 24 | 96 | 718.5 | kg | FZ |
| 30566 | 03/09/2026 | 11:16 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1301 | 24 | 96 | 1584.0 | lb | FZ |
| 30567 | 03/09/2026 | 12:27 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1206 | 19 | 76 | 568.8 | kg | FZ |
| 30568 | 03/09/2026 | 12:55 | ISSUE | CD-25118 | Cod | L1 | 1 | 1105 | 14 | 56 | 419.1 | kg | FZ |
| 30569 | 03/09/2026 | 13:01 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1301 | 14 | 56 | 924.0 | lb | FZ |
| 30570 | 03/09/2026 | 14:34 | RETURN | PK-25207 | Pollock | L2 | 1 | 1301 | 3 | 12 | 198.0 | lb | FZ |
| 30571 | 03/09/2026 | 14:41 | ISSUE | HD-25094 | Haddock | L3 | 2 | 1204 | 24 | 96 | 718.5 | kg | FZ |
| 30572 | 03/09/2026 | 14:46 | ISSUE | CD-25118 | Cod | L1 | 2 | 1106 | 24 | 96 | 718.5 | kg | FZ |
| 30574 | 03/09/2026 | 16:41 | ISSUE | HD-25094 | Haddock | L3 | 2 | 1204 | 24 | 96 | 718.5 | kg | FZ |
| 30576 | 03/09/2026 | 16:48 | ISSUE | CD-25118 | Cod | L1 | 2 | 1106 | 24 | 96 | 718.5 | kg | FZ |
| 30578 | 03/09/2026 | 18:35 | ISSUE | HD-25094 | Haddock | L3 | 2 | 1204 | 5 | 20 | 149.7 | kg | FZ |
| 30579 | 03/09/2026 | 19:05 | ISSUE | PK-25207 | Pollock | L3 | 2 | 1304 | 24 | 96 | 1584.0 | lb | FZ |
| 30581 | 03/09/2026 | 19:22 | ISSUE | CD-25118 | Cod | L1 | 2 | 1104 | 24 | 96 | 718.5 | kg | FZ |
| 30582 | 03/09/2026 | 21:00 | ISSUE | PK-25207 | Pollock | L3 | 2 | 1304 | 24 | 96 | 1584.0 | lb | FZ |
| 30583 | 03/09/2026 | 21:35 | ISSUE | CD-25118 | Cod | L1 | 2 | 1104 | 16 | 64 | 479.0 | kg | FZ |
| 30585 | 03/09/2026 | 22:58 | ISSUE | PK-25207 | Pollock | L3 | 2 | 1304 | 1 | 4 | 66.0 | lb | FZ |
| 30586 | 03/10/2026 | 05:37 | ISSUE | CD-25118 | Cod | L1 | 1 | 1104 | 24 | 96 | 718.5 | kg | FZ |
| 30588 | 03/10/2026 | 05:40 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1301 | 24 | 96 | 1584.0 | lb | FZ |
| 30589 | 03/10/2026 | 05:49 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1206 | 24 | 96 | 718.5 | kg | FZ |
| 30591 | 03/10/2026 | 07:56 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1206 | 16 | 64 | 479.0 | kg | FZ |
| 30592 | 03/10/2026 | 08:04 | ISSUE | CD-25118 | Cod | L1 | 1 | 1104 | 24 | 96 | 718.5 | kg | FZ |
| 30594 | 03/10/2026 | 08:06 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1301 | 16 | 64 | 1056.0 | lb | FZ |
| 30596 | 03/10/2026 | 09:34 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1204 | 24 | 96 | 718.5 | kg | FZ |
| 30597 | 03/10/2026 | 10:00 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1304 | 24 | 96 | 1584.0 | lb | FZ |
| 30598 | 03/10/2026 | 10:11 | ISSUE | CD-25118 | Cod | L1 | 1 | 1104 | 24 | 96 | 718.5 | kg | FZ |
| 30599 | 03/10/2026 | 11:50 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1204 | 6 | 24 | 179.6 | kg | FZ |
| 30600 | 03/10/2026 | 12:04 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1304 | 22 | 88 | 1452.0 | lb | FZ |
| 30601 | 03/10/2026 | 12:35 | ISSUE | PK-25207 | Pollock | L3 | 1 | 1304 | 16 | 64 | 1056.0 | lb | FZ |
| 30602 | 03/10/2026 | 12:38 | ISSUE | CD-25118 | Cod | L1 | 1 | 1104 | 16 | 64 | 479.0 | kg | FZ |
| 30603 | 03/10/2026 | 14:44 | ISSUE | PK-25207 | Pollock | L3 | 2 | 1303 | 24 | 96 | 1584.0 | lb | FZ |
| 30604 | 03/10/2026 | 14:45 | ISSUE | PK-25207 | Pollock | L1 | 2 | 1304 | 24 | 96 | 1584.0 | lb | FZ |
| 30605 | 03/10/2026 | 16:47 | ISSUE | PK-25207 | Pollock | L3 | 2 | 1303 | 24 | 96 | 1584.0 | lb | FZ |
| 30607 | 03/10/2026 | 16:50 | ISSUE | PK-25207 | Pollock | L1 | 2 | 1304 | 13 | 52 | 858.0 | lb | FZ |
| 30608 | 03/10/2026 | 18:16 | ISSUE | CD-25118 | Cod | L1 | 2 | 1106 | 12 | 48 | 359.2 | kg | FZ |
| 30609 | 03/10/2026 | 18:29 | RETURN | PK-25207 | Pollock | L1 | 2 | 1304 | 2 | 8 | 132.0 | lb | FZ |
| 30610 | 03/10/2026 | 19:03 | ISSUE | PK-25207 | Pollock | L3 | 2 | 1303 | 7 | 28 | 462.0 | lb | FZ |
| 30611 | 03/10/2026 | 19:10 | ISSUE | CD-25131 | Cod | L1 | 2 | 1106 | 24 | 96 | 718.5 | kg | FZ |
| 30612 | 03/10/2026 | 19:55 | ISSUE | HD-25094 | Haddock | L3 | 2 | 1204 | 24 | 96 | 718.5 | kg | FZ |
| 30613 | 03/10/2026 | 21:04 | ISSUE | CD-25131 | Cod | L1 | 2 | 1106 | 24 | 96 | 718.5 | kg | FZ |
| 30614 | 03/10/2026 | 21:49 | ISSUE | HD-25094 | Haddock | L3 | 2 | 1204 | 14 | 56 | 419.1 | kg | FZ |
| 30616 | 03/10/2026 | 22:47 | ISSUE | CD-25131 | Cod | L1 | 2 | 1106 | 2 | 8 | 59.9 | kg | FZ |
| 30617 | 03/11/2026 | 05:37 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1303 | 24 | 96 | 1584.0 | lb | FZ |
| 30618 | 03/11/2026 | 05:43 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1204 | 24 | 96 | 718.5 | kg | FZ |
| 30619 | 03/11/2026 | 05:49 | ISSUE | CD-25131 | Cod | L1 | 1 | 1105 | 24 | 96 | 718.5 | kg | FZ |
| 30620 | 03/11/2026 | 07:57 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1204 | 24 | 96 | 718.5 | kg | FZ |
| 30622 | 03/11/2026 | 08:05 | ISSUE | CD-25131 | Cod | L1 | 1 | 1105 | 17 | 68 | 508.9 | kg | FZ |
| 30623 | 03/11/2026 | 08:13 | ISSUE | PK-25207 | Pollock | L2 | 1 | 1303 | 12 | 48 | 792.0 | lb | FZ |
| 30624 | 03/11/2026 | 09:22 | ISSUE | PK-26011 | Pollock | L2 | 1 | 1303 | 24 | 96 | 1584.0 | lb | FZ |
| 30625 | 03/11/2026 | 09:56 | ISSUE | CD-25131 | Cod | L1 | 1 | 1106 | 24 | 96 | 718.5 | kg | FZ |
| 30626 | 03/11/2026 | 10:17 | ISSUE | HD-25094 | Haddock | L3 | 1 | 1204 | 2 | 8 | 59.9 | kg | FZ |

… (72 more rows in the original file)

## case\_log\_wk11.csv

[Open the file](inputs/case_log_wk11.csv) · CSV table, 636 KB

| line | hmi\_time | serial | item | day\_code | net\_lb | status |
|---|---|---|---|---|---|---|
| L1 | 2026-03-09 05:06:23 | L1-418103 | 1104 | 6068 | 10.20 | ACC |
| L3 | 2026-03-09 05:06:34 | L3-526881 | 1204 | 6068 | 10.17 | ACC |
| L2 | 2026-03-09 05:06:45 | L2-337416 | 1303 | 6068 | 15.29 | ACC |
| L1 | 2026-03-09 05:07:14 | L1-418104 | 1104 | 6068 | 10.27 | ACC |
| L3 | 2026-03-09 05:07:33 | L3-526882 | 1204 | 6068 | 10.27 | ACC |
| L2 | 2026-03-09 05:07:39 | L2-337417 | 1303 | 6068 | 15.12 | ACC |
| L1 | 2026-03-09 05:08:13 | L1-418105 | 1104 | 6068 | 10.20 | ACC |
| L3 | 2026-03-09 05:08:28 | L3-526883 | 1204 | 6068 | 10.10 | ACC |
| L2 | 2026-03-09 05:08:57 | L2-337418 | 1303 | 6068 | 15.28 | ACC |
| L3 | 2026-03-09 05:09:04 | L3-526884 | 1204 | 6068 | 10.21 | ACC |
| L1 | 2026-03-09 05:09:22 | L1-418106 | 1104 | 6068 | 10.21 | ACC |
| L3 | 2026-03-09 05:10:02 | L3-526885 | 1204 | 6068 | 10.19 | ACC |
| L1 | 2026-03-09 05:10:17 | L1-418107 | 1104 | 6068 | 10.20 | ACC |
| L2 | 2026-03-09 05:10:42 | L2-337419 | 1303 | 6068 | 15.31 | ACC |
| L3 | 2026-03-09 05:10:56 | L3-526886 | 1204 | 6068 | 10.17 | ACC |
| L1 | 2026-03-09 05:11:29 | L1-418108 | 1104 | 6068 | 10.17 | ACC |
| L2 | 2026-03-09 05:11:42 | L2-337420 | 1303 | 6068 | 15.38 | ACC |
| L3 | 2026-03-09 05:11:53 | L3-526887 | 1204 | 6068 | 10.25 | ACC |
| L1 | 2026-03-09 05:12:15 | L1-418109 | 1104 | 6068 | 10.22 | ACC |
| L1 | 2026-03-09 05:12:54 | L1-418110 | 1104 | 6068 | 10.21 | ACC |
| L2 | 2026-03-09 05:12:56 | L2-337421 | 1303 | 6068 | 15.29 | ACC |
| L3 | 2026-03-09 05:13:07 | L3-526888 | 1204 | 6068 | 10.20 | ACC |
| L3 | 2026-03-09 05:13:44 | L3-526889 | 1204 | 6068 | 10.24 | ACC |
| L1 | 2026-03-09 05:13:52 | L1-418111 | 1104 | 6068 | 10.26 | ACC |
| L2 | 2026-03-09 05:14:35 | L2-337422 | 1303 | 6068 | 15.09 | ACC |
| L3 | 2026-03-09 05:14:43 | L3-526890 | 1204 | 6068 | 10.28 | ACC |
| L1 | 2026-03-09 05:14:56 | L1-418112 | 1104 | 6068 | 10.19 | ACC |
| L2 | 2026-03-09 05:15:22 | L2-337423 | 1303 | 6068 | 15.22 | ACC |
| L3 | 2026-03-09 05:15:25 | L3-526891 | 1204 | 6068 | 10.17 | ACC |
| L1 | 2026-03-09 05:15:58 | L1-418113 | 1104 | 6068 | 10.23 | ACC |
| L3 | 2026-03-09 05:16:34 | L3-526892 | 1204 | 6068 | 10.19 | ACC |
| L1 | 2026-03-09 05:16:41 | L1-418114 | 1104 | 6068 | 10.18 | ACC |
| L2 | 2026-03-09 05:17:08 | L2-337424 | 1303 | 6068 | 15.18 | ACC |
| L3 | 2026-03-09 05:17:23 | L3-526893 | 1204 | 6068 | 10.19 | ACC |
| L1 | 2026-03-09 05:18:02 | L1-418115 | 1104 | 6068 | 9.77 | REJ-WT |
| L2 | 2026-03-09 05:18:26 | L2-337425 | 1303 | 6068 | 15.25 | ACC |
| L3 | 2026-03-09 05:18:37 | L3-526894 | 1204 | 6068 | 10.22 | ACC |
| L1 | 2026-03-09 05:18:53 | L1-418116 | 1104 | 6068 | 10.28 | ACC |
| L3 | 2026-03-09 05:19:34 | L3-526895 | 1204 | 6068 | 10.19 | ACC |
| L2 | 2026-03-09 05:19:52 | L2-337426 | 1303 | 6068 | 15.11 | ACC |
| L1 | 2026-03-09 05:20:04 | L1-418117 | 1104 | 6068 | 10.22 | ACC |
| L3 | 2026-03-09 05:20:15 | L3-526896 | 1204 | 6068 | 10.13 | ACC |
| L1 | 2026-03-09 05:20:34 | L1-418118 | 1104 | 6068 | 10.19 | ACC |
| L2 | 2026-03-09 05:20:44 | L2-337427 | 1303 | 6068 | 15.18 | ACC |
| L3 | 2026-03-09 05:21:15 | L3-526897 | 1204 | 6068 | 10.22 | ACC |
| L1 | 2026-03-09 05:21:45 | L1-418119 | 1104 | 6068 | 10.27 | ACC |
| L2 | 2026-03-09 05:22:05 | L2-337428 | 1303 | 6068 | 15.28 | ACC |
| L3 | 2026-03-09 05:22:06 | L3-526898 | 1204 | 6068 | 10.23 | ACC |
| L1 | 2026-03-09 05:22:52 | L1-418120 | 1104 | 6068 | 10.22 | ACC |
| L3 | 2026-03-09 05:23:01 | L3-526899 | 1204 | 6068 | 10.08 | REJ-WT |
| L2 | 2026-03-09 05:23:13 | L2-337429 | 1303 | 6068 | 15.22 | ACC |
| L1 | 2026-03-09 05:23:22 | L1-418121 | 1104 | 6068 | 10.22 | ACC |
| L3 | 2026-03-09 05:24:09 | L3-526900 | 1204 | 6068 | 10.17 | ACC |
| L2 | 2026-03-09 05:24:35 | L2-337430 | 1303 | 6068 | 15.29 | ACC |
| L3 | 2026-03-09 05:24:37 | L3-526901 | 1204 | 6068 | 10.16 | ACC |
| L1 | 2026-03-09 05:24:46 | L1-418122 | 1104 | 6068 | 10.32 | ACC |
| L1 | 2026-03-09 05:25:38 | L1-418123 | 1104 | 6068 | 10.29 | ACC |
| L2 | 2026-03-09 05:25:56 | L2-337431 | 1303 | 6068 | 15.22 | ACC |
| L3 | 2026-03-09 05:26:00 | L3-526902 | 1204 | 6068 | 10.27 | ACC |

… (12,001 more rows in the original file)

## detector\_and\_scale\_checks\_wk11.xlsx

[Open the file](inputs/detector_and_scale_checks_wk11.xlsx) · Excel workbook, 18 KB

**Sheet: Metal detector**

| Castle Flats Seafood Company - Metal detector checks, saw room |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| CCP-2. Wands: Fe 2.0 mm, NFe 2.5 mm, SS 3.5 mm. Start, hourly, changeover, end of shift. D = detected and rejected, ND = not detected. Week of 3/9/2026 |   |   |   |   |   |   |   |   |   |
| Date | Line | Time | Check | Fe | NFe | SS | Result | Init. | Note |
| 2026-03-09 | L1 | 05:57 | start | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 07:07 | hourly | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 08:01 | hourly | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 09:03 | hourly | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 10:06 | hourly | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 10:59 | changeover | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 12:04 | hourly | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 13:05 | hourly | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 14:03 | hourly | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 14:23 | end | D | D | D | OK | MP |   |
| 2026-03-09 | L1 | 14:58 | start | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 16:05 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 17:03 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 18:10 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 19:05 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 19:34 | changeover | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 20:01 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 21:02 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 22:10 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 23:07 | hourly | D | D | D | OK | WJ |   |
| 2026-03-09 | L1 | 23:25 | end | D | D | D | OK | WJ |   |
| 2026-03-09 | L2 | 05:55 | start | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 07:08 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 08:04 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 09:04 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 10:08 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 11:06 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 11:24 | changeover | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 12:05 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 13:04 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 14:04 | hourly | D | D | D | OK | CC |   |
| 2026-03-09 | L2 | 14:23 | end | D | D | D | OK | CC |   |
| 2026-03-09 | L3 | 05:57 | start | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 07:06 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 08:05 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 09:02 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 10:05 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 10:23 | changeover | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 11:06 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 12:09 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 13:07 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 14:09 | hourly | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 14:25 | end | D | D | D | OK | OS |   |
| 2026-03-09 | L3 | 14:56 | start | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 16:05 | hourly | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 17:05 | hourly | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 18:05 | hourly | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 19:05 | hourly | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 19:23 | changeover | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 20:05 | hourly | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 21:05 | hourly | D | D | ND | OK | SR |   |
| 2026-03-09 | L3 | 22:05 | hourly | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 23:05 | hourly | D | D | D | OK | SR |   |
| 2026-03-09 | L3 | 23:26 | end | D | D | D | OK | SR |   |
| 2026-03-10 | L1 | 05:58 | start | D | D | D | OK | MP |   |
| 2026-03-10 | L1 | 07:09 | hourly | D | D | D | OK | MP |   |
| 2026-03-10 | L1 | 08:09 | hourly | D | D | D | OK | MP |   |

… (222 more rows in the original file)

**Sheet: Case scale**

| Case scale checks, 10.00 lb test weight (limit +/- 0.05) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Line | Shift | Time | Reads (lb) | OK? | Init. | Note |
| 2026-03-09 | L1 | 1 | 05:56 | 9.98 | Y | MP |   |
| 2026-03-09 | L1 | 1 | 14:28 | 10 | Y | MP |   |
| 2026-03-09 | L2 | 1 | 05:56 | 10 | Y | CC |   |
| 2026-03-09 | L2 | 1 | 14:28 | 10.02 | Y | CC |   |
| 2026-03-09 | L3 | 1 | 05:53 | 10 | Y | OS |   |
| 2026-03-09 | L3 | 1 | 14:26 | 10 | Y | OS |   |
| 2026-03-09 | L1 | 2 | 14:51 | 10.01 | Y | WJ |   |
| 2026-03-09 | L1 | 2 | 23:27 | 9.98 | Y | WJ |   |
| 2026-03-09 | L3 | 2 | 14:52 | 10 | Y | SR |   |
| 2026-03-09 | L3 | 2 | 23:28 | 10 | Y | SR |   |
| 2026-03-10 | L1 | 1 | 05:51 | 10 | Y | MP |   |
| 2026-03-10 | L1 | 1 | 14:27 | 9.98 | Y | MP |   |
| 2026-03-10 | L2 | 1 | 05:55 | 10 | Y | CC |   |
| 2026-03-10 | L2 | 1 | 14:25 | 10 | Y | CC |   |
| 2026-03-10 | L3 | 1 | 05:55 | 10.01 | Y | OS |   |
| 2026-03-10 | L3 | 1 | 14:28 | 10.01 | Y | OS |   |
| 2026-03-10 | L1 | 2 | 14:51 | 10 | Y | WJ |   |
| 2026-03-10 | L1 | 2 | 23:28 | 9.99 | Y | WJ |   |
| 2026-03-10 | L3 | 2 | 14:53 | 10 | Y | SR |   |
| 2026-03-10 | L3 | 2 | 23:27 | 10 | Y | SR |   |
| 2026-03-11 | L1 | 1 | 05:55 | 9.98 | Y | MP |   |
| 2026-03-11 | L1 | 1 | 14:27 | 10 | Y | MP |   |
| 2026-03-11 | L2 | 1 | 05:54 | 10.01 | Y | CC |   |
| 2026-03-11 | L2 | 1 | 14:27 | 10.02 | Y | CC |   |
| 2026-03-11 | L3 | 1 | 05:54 | 10.01 | Y | OS |   |
| 2026-03-11 | L3 | 1 | 14:25 | 10 | Y | OS |   |
| 2026-03-11 | L1 | 2 | 14:56 | 10.02 | Y | WJ |   |
| 2026-03-11 | L1 | 2 | 23:26 | 10 | Y | WJ |   |
| 2026-03-11 | L3 | 2 | 14:53 | 10.02 | Y | SR |   |
| 2026-03-11 | L3 | 2 | 23:26 | 10 | Y | SR |   |
| 2026-03-12 | L1 | 1 | 05:51 | 10 | Y | MP |   |
| 2026-03-12 | L1 | 1 | 14:28 | 9.98 | Y | MP |   |
| 2026-03-12 | L2 | 1 | 05:56 | 10 | Y | CC |   |
| 2026-03-12 | L2 | 1 | 14:25 | 10 | Y | CC |   |
| 2026-03-12 | L3 | 1 | 05:53 | 10 | Y | OS |   |
| 2026-03-12 | L3 | 1 | 14:26 | 10.02 | Y | OS |   |
| 2026-03-12 | L1 | 2 | 14:52 | 10 | Y | WJ |   |
| 2026-03-12 | L1 | 2 | 23:27 | 10.01 | Y | WJ |   |
| 2026-03-12 | L3 | 2 | 14:52 | 10 | Y | SR |   |
| 2026-03-12 | L3 | 2 | 23:27 | 10.02 | Y | SR |   |
| 2026-03-13 | L1 | 1 | 05:52 | 10 | Y | MP |   |
| 2026-03-13 | L1 | 1 | 14:26 | 10.34 | Y | MP | zeroed, rechecked 10.00 |
| 2026-03-13 | L2 | 1 | 05:53 | 10 | Y | CC |   |
| 2026-03-13 | L2 | 1 | 14:27 | 10 | Y | CC |   |
| 2026-03-13 | L3 | 1 | 05:55 | 10.02 | Y | OS |   |
| 2026-03-13 | L3 | 1 | 14:25 | 10 | Y | OS |   |
| 2026-03-13 | L1 | 2 | 14:54 | 10.02 | Y | WJ |   |
| 2026-03-13 | L1 | 2 | 23:25 | 10.01 | Y | WJ |   |
| 2026-03-13 | L3 | 2 | 14:51 | 10 | Y | SR |   |
| 2026-03-13 | L3 | 2 | 23:26 | 10 | Y | SR |   |
| 2026-03-14 | L1 | 1 | 05:51 | 10 | Y | MP |   |
| 2026-03-14 | L1 | 1 | 12:08 | 10.02 | Y | MP |   |
| 2026-03-14 | L3 | 1 | 05:52 | 9.99 | Y | OS |   |
| 2026-03-14 | L3 | 1 | 12:07 | 9.98 | Y | OS |   |

## item\_and\_cut\_specs\_rev9.pdf

[Open the file](inputs/item_and_cut_specs_rev9.pdf) · PDF, 4 KB

```
Castle Flats Seafood Company
Item and cut specifications, saw room. Rev 9, January 12, 2026
Item
Product (label name)
Cut pattern
L x W x H
Pcs /
block
L (in)
T (in)
H (in)
Tol. on
T (in)
Pcs /
case
Label net
(lb)
Target avg
case (lb)
Scale low /
high (lb)
Cases /
pallet
1104
Cod portions, 4 oz
4 x 15 x 1
60
4.72
0.625
2.44
+/- .015
40
10.00
10.23
10.00 / 10.90
48
1105
Cod portions, 5 oz
4 x 12 x 1
48
4.72
0.792
2.44
+/- .015
32
10.00
10.38
10.00 / 11.10
48
1106
Cod portions, 6 oz
4 x 10 x 1
40
4.72
0.960
2.44
+/- .015
40
15.00
15.72
15.00 / 16.60
40
1204
Haddock portions, 4 oz
4 x 15 x 1
60
4.72
0.625
2.44
+/- .015
40
10.00
10.23
10.00 / 10.90
48
1206
Haddock portions, 6 oz
4 x 10 x 1
40
4.72
0.960
2.44
+/- .015
40
15.00
15.72
15.00 / 16.60
40
1301
Alaska pollock sticks, 1 oz
5 x 15 x 3
225
3.76
0.625
0.78
+/- .015
160
10.00
10.49
10.00 / 11.20
48
1303
Alaska pollock portions, 3 oz
5 x 16 x 1
80
3.76
0.583
2.44
+/- .015
80
15.00
15.24
15.00 / 16.10
40
1304
Alaska pollock portions, 4 oz
4 x 15 x 1
60
4.72
0.625
2.44
+/- .015
40
10.00
10.23
10.00 / 10.90
48
Block. Skinless boneless frozen fillet block, 19 x 10 x 2.44 in, 16.5 lb (7.484 kg), four blocks to the master carton. All lots in use are this size.
Cut. W is the number of slabs sawn across the 10 in face; T is the slab thickness set on the slab stop. L is the cross cut along the 19 in length. H is the block
height, full unless the pattern splits it. Saw kerf 0.045 in.
Pack. Packed by count. Cases are weighed over the line scale, carton tare taken off, so the scale figure is net fish. Product is not glazed or breaded in the saw
room.
Label. Product name, net weight, day code and serial print from the item selected on the line HMI. Day code is 6 plus the day of the year.
```

## pallet\_file\_wk11.csv

[Open the file](inputs/pallet_file_wk11.csv) · CSV table, 25 KB

| pallet | item | first\_serial | last\_serial | cases | closed | location | moved | bol | ship\_to | note |
|---|---|---|---|---|---|---|---|---|---|---|
| P068-L3-01 | 1204 | L3-526881 | L3-526929 | 48 | 03/09/2026 06:53 | SHIPPED | 03/10/2026 12:57 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L1-01 | 1104 | L1-418103 | L1-418151 | 48 | 03/09/2026 06:54 | SHIPPED | 03/10/2026 12:50 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L2-01 | 1303 | L2-337416 | L2-337455 | 40 | 03/09/2026 06:58 | SHIPPED | 03/10/2026 13:03 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L3-02 | 1204 | L3-526930 | L3-526977 | 48 | 03/09/2026 07:38 | SHIPPED | 03/10/2026 12:44 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L1-02 | 1104 | L1-418152 | L1-418199 | 48 | 03/09/2026 07:40 | SHIPPED | 03/10/2026 12:50 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L2-02 | 1303 | L2-337456 | L2-337496 | 40 | 03/09/2026 07:52 | SHIPPED | 03/10/2026 12:57 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L3-03 | 1204 | L3-526978 | L3-527026 | 48 | 03/09/2026 08:25 | SHIPPED | 03/10/2026 13:00 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L1-03 | 1104 | L1-418200 | L1-418247 | 48 | 03/09/2026 08:26 | SHIPPED | 03/10/2026 12:47 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L2-03 | 1303 | L2-337497 | L2-337537 | 40 | 03/09/2026 08:44 | SHIPPED | 03/10/2026 12:53 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L3-04 | 1204 | L3-527027 | L3-527074 | 48 | 03/09/2026 09:09 | SHIPPED | 03/11/2026 10:22 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L1-04 | 1104 | L1-418248 | L1-418295 | 48 | 03/09/2026 09:11 | SHIPPED | 03/10/2026 12:57 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L2-04 | 1303 | L2-337538 | L2-337577 | 40 | 03/09/2026 09:35 | SHIPPED | 03/10/2026 12:59 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L3-05 | 1204 | L3-527075 | L3-527123 | 48 | 03/09/2026 09:52 | SHIPPED | 03/11/2026 10:18 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L1-05 | 1104 | L1-418296 | L1-418343 | 48 | 03/09/2026 09:57 | SHIPPED | 03/10/2026 13:00 | BOL 61477 | Merrimack Valley Provision |   |
| P068-L3-06 | 1204 | L3-527124 | L3-527146 | 22 | 03/09/2026 10:13 | SHIPPED | 03/12/2026 09:20 | BOL 61490 | Tri-Town School Nutrition Co-op |   |
| P068-L2-05 | 1303 | L2-337578 | L2-337617 | 40 | 03/09/2026 10:27 | SHIPPED | 03/12/2026 09:10 | BOL 61490 | Tri-Town School Nutrition Co-op |   |
| P068-L1-06 | 1104 | L1-418344 | L1-418391 | 48 | 03/09/2026 10:43 | SHIPPED | 03/13/2026 10:52 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L1-07 | 1104 | L1-418392 | L1-418395 | 4 | 03/09/2026 10:47 | SHIPPED | 03/13/2026 11:08 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L2-06 | 1303 | L2-337618 | L2-337652 | 35 | 03/09/2026 11:11 | SHIPPED | 03/12/2026 09:11 | BOL 61490 | Tri-Town School Nutrition Co-op |   |
| P068-L3-07 | 1206 | L3-527147 | L3-527186 | 40 | 03/09/2026 11:23 | SHIPPED | 03/13/2026 11:01 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L1-08 | 1105 | L1-418396 | L1-418444 | 48 | 03/09/2026 11:48 | SHIPPED | 03/11/2026 10:17 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L2-07 | 1301 | L2-337653 | L2-337700 | 48 | 03/09/2026 12:11 | SHIPPED | 03/11/2026 10:33 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L3-08 | 1206 | L3-527187 | L3-527226 | 40 | 03/09/2026 12:20 | SHIPPED | 03/13/2026 10:57 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L1-09 | 1105 | L1-418445 | L1-418492 | 48 | 03/09/2026 12:29 | SHIPPED | 03/11/2026 10:21 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L2-08 | 1301 | L2-337701 | L2-337748 | 48 | 03/09/2026 12:54 | SHIPPED | 03/11/2026 10:15 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L1-10 | 1105 | L1-418493 | L1-418540 | 48 | 03/09/2026 13:13 | SHIPPED | 03/13/2026 11:04 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L3-09 | 1206 | L3-527227 | L3-527266 | 40 | 03/09/2026 13:15 | SHIPPED | 03/13/2026 10:53 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L2-09 | 1301 | L2-337749 | L2-337796 | 48 | 03/09/2026 13:39 | SHIPPED | 03/11/2026 10:22 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L1-11 | 1105 | L1-418541 | L1-418588 | 48 | 03/09/2026 13:57 | SHIPPED | 03/13/2026 11:10 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L3-10 | 1206 | L3-527267 | L3-527306 | 40 | 03/09/2026 14:09 | SHIPPED | 03/14/2026 10:05 | BOL 61498 | Pemaquid Foods |   |
| P068-L1-12 | 1105 | L1-418589 | L1-418617 | 29 | 03/09/2026 14:21 | SHIPPED | 03/13/2026 10:59 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L2-10 | 1301 | L2-337797 | L2-337844 | 48 | 03/09/2026 14:21 | SHIPPED | 03/11/2026 10:31 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L3-11 | 1206 | L3-527307 | L3-527314 | 8 | 03/09/2026 14:22 | SHIPPED | 03/14/2026 10:12 | BOL 61498 | Pemaquid Foods |   |
| P068-L2-11 | 1301 | L2-337845 | L2-337845 | 1 | 03/09/2026 14:23 | SHIPPED | 03/12/2026 09:23 | BOL 61490 | Tri-Town School Nutrition Co-op |   |
| P068-L3-12 | 1204 | L3-527315 | L3-527362 | 48 | 03/09/2026 15:44 | SHIPPED | 03/12/2026 09:20 | BOL 61490 | Tri-Town School Nutrition Co-op |   |
| P068-L1-13 | 1106 | L1-418618 | L1-418657 | 40 | 03/09/2026 15:59 | SHIPPED | 03/11/2026 10:28 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L3-13 | 1204 | L3-527363 | L3-527410 | 48 | 03/09/2026 16:20 | SHIPPED | 03/12/2026 09:13 | BOL 61490 | Tri-Town School Nutrition Co-op |   |
| P068-L3-14 | 1204 | L3-527411 | L3-527458 | 48 | 03/09/2026 16:56 | FZ-B | 03/09/2026 17:06 |   |   |   |
| P068-L1-14 | 1106 | L1-418658 | L1-418698 | 40 | 03/09/2026 17:01 | SHIPPED | 03/11/2026 10:35 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L3-15 | 1204 | L3-527459 | L3-527506 | 48 | 03/09/2026 17:33 | FZ-A | 03/09/2026 17:55 |   |   |   |
| P068-L1-15 | 1106 | L1-418699 | L1-418738 | 40 | 03/09/2026 17:53 | SHIPPED | 03/11/2026 10:24 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L3-16 | 1204 | L3-527507 | L3-527554 | 48 | 03/09/2026 18:16 | FZ-A | 03/09/2026 18:51 |   |   |   |
| P068-L1-16 | 1106 | L1-418739 | L1-418778 | 40 | 03/09/2026 18:45 | SHIPPED | 03/11/2026 10:31 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L3-17 | 1204 | L3-527555 | L3-527602 | 48 | 03/09/2026 18:51 | FZ-A | 03/09/2026 19:24 |   |   |   |
| P068-L3-18 | 1204 | L3-527603 | L3-527628 | 26 | 03/09/2026 19:12 | FZ-A | 03/09/2026 19:33 |   |   |   |
| P068-L1-17 | 1106 | L1-418779 | L1-418805 | 27 | 03/09/2026 19:21 | SHIPPED | 03/11/2026 10:37 | BOL 61482 | Bay &amp; Basin Foodservice |   |
| P068-L3-19 | 1204 | L3-527629 | L3-527676 | 48 | 03/09/2026 20:08 | SHIPPED | 03/12/2026 09:20 | BOL 61490 | Tri-Town School Nutrition Co-op |   |
| P068-L3-20 | 1204 | L3-527677 | L3-527684 | 8 | 03/09/2026 20:14 | FZ-B | 03/09/2026 20:51 |   |   |   |
| P068-L1-18 | 1104 | L1-418806 | L1-418853 | 48 | 03/09/2026 20:24 | SHIPPED | 03/13/2026 11:04 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L3-21 | 1304 | L3-527685 | L3-527732 | 48 | 03/09/2026 20:52 | FZ-A | 03/09/2026 21:25 |   |   |   |
| P068-L1-19 | 1104 | L1-418854 | L1-418901 | 48 | 03/09/2026 21:10 | SHIPPED | 03/13/2026 11:06 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L3-22 | 1304 | L3-527733 | L3-527780 | 48 | 03/09/2026 21:32 | FZ-A | 03/09/2026 21:58 |   |   |   |
| P068-L1-20 | 1104 | L1-418902 | L1-418949 | 48 | 03/09/2026 21:54 | SHIPPED | 03/13/2026 11:07 | BOL 61494 | Merrimack Valley Provision |   |
| P068-L3-23 | 1304 | L3-527781 | L3-527828 | 48 | 03/09/2026 22:09 | FZ-B | 03/09/2026 22:44 |   |   |   |
| P068-L1-21 | 1104 | L1-418950 | L1-418997 | 48 | 03/09/2026 22:41 | FZ-A | 03/09/2026 22:58 |   |   |   |
| P068-L3-24 | 1304 | L3-527829 | L3-527876 | 48 | 03/09/2026 22:49 | FZ-A | 03/09/2026 23:15 |   |   |   |
| P068-L3-25 | 1304 | L3-527877 | L3-527917 | 41 | 03/09/2026 23:21 | FZ-A | 03/09/2026 23:40 |   |   |   |
| P068-L1-22 | 1104 | L1-418998 | L1-419041 | 44 | 03/09/2026 23:22 | FZ-A | 03/09/2026 23:35 |   |   |   |
| P069-L1-01 | 1104 | L1-419042 | L1-419090 | 48 | 03/10/2026 06:53 | FZ-A | 03/10/2026 07:09 |   |   |   |

… (228 more rows in the original file)

## saw\_room\_record\_wk10.xlsx

[Open the file](inputs/saw_room_record_wk10.xlsx) · Excel workbook, 19 KB

**Sheet: Run record**

| Week 10 saw room record, March 2 to March 7, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Castle Flats Seafood Company - saw room |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Shift | Line | Operator | Item | Product | Species | Cut size L x T x H (in) | Block lot(s) | Blocks used | Block lb | Cases | Label lb | Avg case lb | Packed lb |
| 10-01 | 2026-03-02 | 1 | L1 | Mason Papadakis | 1105 | Cod portion 5 oz | Cod | 4.72 x 0.790 x 2.44 | CD-25104 | 204 | 3366 | 302 | 3020 | 10.37 | 3131.74 |
| 10-02 | 2026-03-02 | 1 | L1 | Mason Papadakis | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.624 x 2.44 | CD-25104 | 168 | 2772 | 248 | 2480 | 10.22 | 2534.56 |
| 10-03 | 2026-03-02 | 1 | L2 | Clyde Crabtree | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.584 x 2.44 | PK-25196 | 188 | 3102 | 184 | 2760 | 15.25 | 2806 |
| 10-04 | 2026-03-02 | 1 | L2 | Clyde Crabtree | 1301 | Pollock stick 1 oz | Alaska pollock | 3.76 x 0.622 x 0.78 | PK-25196 | 148 | 2442 | 204 | 2040 | 10.49 | 2139.96 |
| 10-05 | 2026-03-02 | 1 | L3 | Omar Smith | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.624 x 2.44 | HD-25081 | 148 | 2442 | 216 | 2160 | 10.24 | 2211.84 |
| 10-06 | 2026-03-02 | 1 | L3 | Omar Smith | 1206 | Haddock portion 6 oz | Haddock | 4.72 x 0.959 x 2.44 | HD-25081 | 176 | 2904 | 173 | 2595 | 15.71 | 2717.83 |
| 10-07 | 2026-03-02 | 2 | L1 | Walter Jensen | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.958 x 2.44 | CD-25104 | 350 | 5775 | 343 | 5145 | 15.73 | 5395.39 |
| 10-08 | 2026-03-02 | 2 | L3 | Scott Reed | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.623 x 2.44 | PK-25196 | 188 | 3102 | 277 | 2770 | 10.22 | 2830.94 |
| 10-09 | 2026-03-02 | 2 | L3 | Scott Reed | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.626 x 2.44 | HD-25081 | 156 | 2574 | 230 | 2300 | 10.22 | 2350.6 |
| 10-10 | 2026-03-03 | 1 | L1 | Mason Papadakis | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.624 x 2.44 | CD-25104 | 354 | 5841 | 519 | 5190 | 10.25 | 5319.75 |
| 10-11 | 2026-03-03 | 1 | L2 | Clyde Crabtree | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.626 x 2.44 | PK-25196 | 196 | 3234 | 288 | 2880 | 10.23 | 2946.24 |
| 10-12 | 2026-03-03 | 1 | L2 | Clyde Crabtree | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.580 x 2.44 | PK-25196 | 160 | 2640 | 157 | 2355 | 15.24 | 2392.68 |
| 10-13 | 2026-03-03 | 1 | L3 | Omar Smith | 1206 | Haddock portion 6 oz | Haddock | 4.72 x 0.961 x 2.44 | HD-25081 | 164 | 2706 | 161 | 2415 | 15.72 | 2530.92 |
| 10-14 | 2026-03-03 | 1 | L3 | Omar Smith | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.625 x 2.44 | PK-25196 | 160 | 2640 | 236 | 2360 | 10.23 | 2414.28 |
| 10-15 | 2026-03-03 | 2 | L1 | Walter Jensen | 1105 | Cod portion 5 oz | Cod | 4.72 x 0.795 x 2.44 | CD-25104 | 196 | 3234 | 288 | 2880 | 10.37 | 2986.56 |
| 10-16 | 2026-03-03 | 2 | L1 | Walter Jensen | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.960 x 2.44 | CD-25104 | 188 | 3102 | 185 | 2775 | 15.73 | 2910.05 |
| 10-17 | 2026-03-03 | 2 | L3 | Scott Reed | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.627 x 2.44 | HD-25081 | 156 | 2574 | 229 | 2290 | 10.24 | 2344.96 |
| 10-18 | 2026-03-03 | 2 | L3 | Scott Reed | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.586 x 2.44 | PK-25196 | 196 | 3234 | 191 | 2865 | 15.24 | 2910.84 |
| 10-19 | 2026-03-04 | 1 | L1 | Mason Papadakis | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.962 x 2.44 | CD-25104 / CD-25118 | 164 | 2706 | 161 | 2415 | 15.72 | 2530.92 |
| 10-20 | 2026-03-04 | 1 | L1 | Mason Papadakis | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.626 x 2.44 | CD-25118 | 188 | 3102 | 276 | 2760 | 10.23 | 2823.48 |
| 10-21 | 2026-03-04 | 1 | L2 | Clyde Crabtree | 1301 | Pollock stick 1 oz | Alaska pollock | 3.76 x 0.625 x 0.78 | PK-25207 | 370 | 6105 | 509 | 5090 | 10.48 | 5334.32 |
| 10-22 | 2026-03-04 | 1 | L3 | Omar Smith | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.627 x 2.44 | HD-25081 / HD-25094 | 204 | 3366 | 300 | 3000 | 10.23 | 3069 |
| 10-23 | 2026-03-04 | 1 | L3 | Omar Smith | 1206 | Haddock portion 6 oz | Haddock | 4.72 x 0.961 x 2.44 | HD-25094 | 196 | 3234 | 191 | 2865 | 15.73 | 3004.43 |
| 10-24 | 2026-03-04 | 2 | L1 | Walter Jensen | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.627 x 2.44 | CD-25104 / CD-25118 | 148 | 2442 | 216 | 2160 | 10.24 | 2211.84 |
| 10-25 | 2026-03-04 | 2 | L1 | Walter Jensen | 1105 | Cod portion 5 oz | Cod | 4.72 x 0.793 x 2.44 | CD-25118 | 164 | 2706 | 240 | 2400 | 10.37 | 2488.8 |
| 10-26 | 2026-03-04 | 2 | L3 | Scott Reed | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.583 x 2.44 | PK-25196 / PK-25207 | 192 | 3168 | 188 | 2820 | 15.24 | 2865.12 |
| 10-27 | 2026-03-04 | 2 | L3 | Scott Reed | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.626 x 2.44 | PK-25207 | 156 | 2574 | 230 | 2300 | 10.24 | 2355.2 |
| 10-28 | 2026-03-05 | 1 | L1 | Mason Papadakis | 1105 | Cod portion 5 oz | Cod | 4.72 x 0.791 x 2.44 | CD-25118 | 196 | 3234 | 288 | 2880 | 10.38 | 2989.44 |
| 10-29 | 2026-03-05 | 1 | L1 | Mason Papadakis | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.960 x 2.44 | CD-25118 | 192 | 3168 | 188 | 2820 | 15.72 | 2955.36 |
| 10-30 | 2026-03-05 | 1 | L2 | Clyde Crabtree | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.623 x 2.44 | PK-25207 | 176 | 2904 | 258 | 2580 | 10.24 | 2641.92 |
| 10-31 | 2026-03-05 | 1 | L2 | Clyde Crabtree | 1301 | Pollock stick 1 oz | Alaska pollock | 3.76 x 0.623 x 0.78 | PK-25207 | 188 | 3102 | 259 | 2590 | 10.47 | 2711.73 |
| 10-32 | 2026-03-05 | 1 | L3 | Omar Smith | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.624 x 2.44 | HD-25081 / HD-25094 | 330 | 5445 | 485 | 4850 | 10.22 | 4956.7 |
| 10-33 | 2026-03-05 | 2 | L1 | Walter Jensen | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.627 x 2.44 | CD-25118 | 330 | 5445 | 487 | 4870 | 10.23 | 4982.01 |
| 10-34 | 2026-03-05 | 2 | L3 | Scott Reed | 1206 | Haddock portion 6 oz | Haddock | 4.72 x 0.961 x 2.44 | HD-25094 | 160 | 2640 | 156 | 2340 | 15.71 | 2450.76 |
| 10-35 | 2026-03-05 | 2 | L3 | Scott Reed | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.585 x 2.44 | PK-25207 | 152 | 2508 | 148 | 2220 | 15.25 | 2257 |
| 10-36 | 2026-03-06 | 1 | L1 | Mason Papadakis | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.624 x 2.44 | CD-25118 | 172 | 2838 | 252 | 2520 | 10.24 | 2580.48 |
| 10-37 | 2026-03-06 | 1 | L1 | Mason Papadakis | 1105 | Cod portion 5 oz | Cod | 4.72 x 0.789 x 2.44 | CD-25118 | 152 | 2508 | 223 | 2230 | 10.38 | 2314.74 |
| 10-38 | 2026-03-06 | 1 | L2 | Clyde Crabtree | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.583 x 2.44 | PK-25207 | 192 | 3168 | 188 | 2820 | 15.24 | 2865.12 |
| 10-39 | 2026-03-06 | 1 | L2 | Clyde Crabtree | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.626 x 2.44 | PK-25207 | 192 | 3168 | 281 | 2810 | 10.22 | 2871.82 |
| 10-40 | 2026-03-06 | 1 | L3 | Omar Smith | 1206 | Haddock portion 6 oz | Haddock | 4.72 x 0.959 x 2.44 | HD-25094 | 148 | 2442 | 145 | 2175 | 15.73 | 2280.85 |
| 10-41 | 2026-03-06 | 1 | L3 | Omar Smith | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.624 x 2.44 | HD-25094 | 148 | 2442 | 218 | 2180 | 10.23 | 2230.14 |
| 10-42 | 2026-03-06 | 2 | L1 | Walter Jensen | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.959 x 2.44 | CD-25118 | 180 | 2970 | 177 | 2655 | 15.73 | 2784.21 |
| 10-43 | 2026-03-06 | 2 | L1 | Walter Jensen | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.622 x 2.44 | CD-25118 | 192 | 3168 | 281 | 2810 | 10.24 | 2877.44 |
| 10-44 | 2026-03-06 | 2 | L3 | Scott Reed | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.624 x 2.44 | PK-25207 | 354 | 5841 | 524 | 5240 | 10.22 | 5355.28 |
| 10-45 | 2026-03-07 | 1 | L1 | Mason Papadakis | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.957 x 2.44 | CD-25118 | 220 | 3630 | 216 | 3240 | 15.71 | 3393.36 |
| 10-46 | 2026-03-07 | 1 | L3 | Omar Smith | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.582 x 2.44 | PK-25207 | 220 | 3630 | 217 | 3255 | 15.23 | 3304.91 |
| Week |   |   |   |   |   |   |   |   |   | 9172 | 151338 | 11733 | 134175 |   | 138362 |

… (more columns in the original file)

**Sheet: By item**

| By item |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Item | Product | Blocks used | Cases made | Label lb | Packed lb | Yield | Shipped (cs) | On hold in building (cs) | Good to ship (cs) |
| 1104 | Cod portion 4 oz | 1552 | 2279 | 22790 | 23329.6 | 0.911 | 624 | 0 | 1655 |
| 1105 | Cod portion 5 oz | 912 | 1341 | 13410 | 13911.3 | 0.9245 | 384 | 0 | 957 |
| 1106 | Cod portion 6 oz | 1294 | 1270 | 19050 | 19969.3 | 0.9353 | 520 | 0 | 750 |
| 1204 | Haddock portion 4 oz | 1142 | 1678 | 16780 | 17163.2 | 0.9109 | 672 | 0 | 1006 |
| 1206 | Haddock portion 6 oz | 844 | 826 | 12390 | 12984.8 | 0.9324 | 320 | 0 | 506 |
| 1301 | Pollock stick 1 oz | 706 | 972 | 9720 | 10186 | 0.8744 | 240 | 0 | 732 |
| 1303 | Pollock portion 3 oz | 1300 | 1273 | 19095 | 19401.7 | 0.9045 | 320 | 0 | 953 |
| 1304 | Pollock portion 4 oz | 1422 | 2094 | 20940 | 21415.7 | 0.9127 | 432 | 0 | 1662 |
|   | Total | 9172 | 11733 | 134175 | 138362 |   | 3512 | 0 | 8221 |

**Sheet: Block lots**

| Block lots used |   |   |   |   |
|---|---|---|---|---|
| Lot | Species | Blocks used | Block lb | Items cut from it |
| CD-25104 | Cod | 1612 | 26598 | 1104, 1105, 1106 |
| CD-25118 | Cod | 2146 | 35409 | 1104, 1105, 1106 |
| HD-25081 | Haddock | 1064 | 17556 | 1204, 1206 |
| HD-25094 | Haddock | 922 | 15213 | 1204, 1206 |
| PK-25196 | Alaska pollock | 1332 | 21978 | 1301, 1303, 1304 |
| PK-25207 | Alaska pollock | 2096 | 34584 | 1301, 1303, 1304 |

**Sheet: Holds**

| Holds |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| No. | Reason | Item | Serials | Pallets | Cases | Where | What has to happen | Status |
| 1 | Smeared labels | 1106 | L1-409377 to L1-409388 | P061-L1-10 | 12 | FZ-A | Relabel, QA check | Released 3/4 LH |

**Sheet: Notes**

| Notes |   |
|---|---|
| Run 10-21 | Blocks per tickets, not sheet. |
| Run 10-07 | Label smear, see Holds. Released before week end. |
| General | Case counts are accepted serials from the case log. |

## saw\_room\_record\_wk11\_DRAFT\_KR.xlsx

[Open the file](inputs/saw_room_record_wk11_DRAFT_KR.xlsx) · Excel workbook, 12 KB

**Sheet: Run record**

| Week 11 saw room record, March 9 to March 14, 2026   DRAFT - Mon and Tue only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Castle Flats Seafood Company - saw room |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Shift | Line | Operator | Item | Product | Species | Cut size L x T x H (in) | Block lot(s) | Blocks used | Block lb | Cases | Label lb | Avg case lb | Packed lb |
| 11-01 | 2026-03-09 | 1 | L1 | Mason Papadakis | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.625 x 2.44 | CD-25118 | 200 | 3300 | 293 | 2930 | 10.23 | 2997.39 |
| 11-02 | 2026-03-09 | 1 | L1 | Mason Papadakis | 1105 | Cod portion 5 oz | Cod | 4.72 x 0.792 x 2.44 | CD-25118 | 152 | 2508 | 223 | 2230 | 10.38 | 2314.74 |
| 11-03 | 2026-03-09 | 1 | L2 | Clyde Crabtree | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.580 x 2.44 | PK-25207 | 240 | 3960 | 236 | 3540 | 15.24 | 3596.64 |
| 11-04 | 2026-03-09 | 1 | L2 | Clyde Crabtree | 1301 | Pollock stick 1 oz | Alaska pollock | 3.76 x 0.628 x 0.78 | PK-25207 | 140 | 2310 | 193 | 1930 | 10.49 | 2024.57 |
| 11-05 | 2026-03-09 | 1 | L3 | Omar Smith | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.623 x 2.44 | HD-25094 | 180 | 2970 | 273 | 2730 | 10.23 | 2792.79 |
| 11-06 | 2026-03-09 | 1 | L3 | Omar Smith | 1206 | Haddock portion 6 oz | Haddock | 4.72 x 0.958 x 2.44 | HD-25094 | 172 | 2838 | 173 | 2595 | 15.72 | 2719.56 |
| 11-07 | 2026-03-09 | 2 | L1 | Walter Jensen | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.958 x 2.44 | CD-25118 | 192 | 3168 | 187 | 2805 | 15.72 | 2939.64 |
| 11-08 | 2026-03-09 | 2 | L1 | Walter Jensen | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.623 x 2.44 | CD-25118 | 160 | 2640 | 236 | 2360 | 10.23 | 2414.28 |
| 11-09 | 2026-03-09 | 2 | L3 | Scott Reed | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.627 x 2.44 | HD-25094 | 250 | 4125 | 370 | 3700 | 10.24 | 3788.8 |
| 11-10 | 2026-03-09 | 2 | L3 | Scott Reed | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.625 x 2.44 | PK-25207 | 158 | 2607 | 233 | 2330 | 10.24 | 2385.92 |
| 11-11 | 2026-03-10 | 1 | L1 | Mason Papadakis | 1104 | Cod portion 4 oz | Cod | 4.72 x 0.625 x 2.44 | CD-25118 | 352 | 5808 | 529 | 5290 | 10.24 | 5416.96 |
| 11-12 | 2026-03-10 | 1 | L2 | Clyde Crabtree | 1301 | Pollock stick 1 oz | Alaska pollock | 3.76 x 0.622 x 0.78 | PK-25207 | 160 | 2640 | 221 | 2210 | 10.49 | 2318.29 |
| 11-13 | 2026-03-10 | 1 | L2 | Clyde Crabtree | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.624 x 2.44 | PK-25207 | 184 | 3036 | 272 | 2720 | 10.23 | 2782.56 |
| 11-14 | 2026-03-10 | 1 | L3 | Omar Smith | 1206 | Haddock portion 6 oz | Haddock | 4.72 x 0.957 x 2.44 | HD-25094 | 160 | 2640 | 157 | 2355 | 15.72 | 2468.04 |
| 11-15 | 2026-03-10 | 1 | L3 | Omar Smith | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.628 x 2.44 | HD-25094 | 120 | 1980 | 177 | 1770 | 10.24 | 1812.48 |
| 11-16 | 2026-03-10 | 1 | L3 | Omar Smith | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.621 x 2.44 | PK-25207 | 64 | 1056 | 95 | 950 | 10.23 | 971.85 |
| 11-17 | 2026-03-10 | 2 | L1 | Walter Jensen | 1304 | Pollock portion 4 oz | Alaska pollock | 4.72 x 0.623 x 2.44 | PK-25207 | 140 | 2310 | 209 | 2090 | 10.23 | 2138.07 |
| 11-18 | 2026-03-10 | 2 | L1 | Walter Jensen | 1106 | Cod portion 6 oz | Cod | 4.72 x 0.960 x 2.44 | CD-25118 / CD-25131 | 248 | 4092 | 169 | 2535 | 15.71 | 2654.99 |
| 11-19 | 2026-03-10 | 2 | L3 | Scott Reed | 1303 | Pollock portion 3 oz | Alaska pollock | 3.76 x 0.581 x 2.44 | PK-25207 | 220 | 3630 | 219 | 3285 | 15.24 | 3337.56 |
| 11-20 | 2026-03-10 | 2 | L3 | Scott Reed | 1204 | Haddock portion 4 oz | Haddock | 4.72 x 0.623 x 2.44 | HD-25094 | 152 | 2508 | 230 | 2300 | 10.23 | 2352.9 |

… (more columns in the original file)

**Sheet: Holds**

| Holds |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| No. | Reason | Item | Serials | Pallets | Cases | Where | What has to happen | Status |

**Sheet: Notes**

| Notes |   |
|---|---|
| KR 3/11 | Mon and Tue entered from the sheets. Cases are HMI totals for now. |
| KR 3/11 | Mon L3 second shift: sheet says changeover 7:10, case log flips to 1304 at 19:12. Times agree, so it is just a block miscount between the two runs. |
| KR 3/11 | By item and Block lots tabs to do once the week is in. |

## saw\_run\_sheets\_wk11.pdf

[Open the file](inputs/saw_run_sheets_wk11.pdf) · PDF, 221 KB

```
--- page 1 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/9/26
Line
L1
Shift
1
Operator
Mason Papadakis
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1104
Cod 4 oz
CD-25118
200
6:00a
10:45a
4.72
0.627
0.620
0.629
293
0
294
1105
Cod 5 oz
CD-25118
152
11:00a
2:20p
4.71
0.793
0.792
0.791
223
0
204
Stops, changeovers, remarks
c/o 1104 to 1105 10:45 - 11:00.
Detector and scale checks on log:   Y
Operator signature
Mason Papadakis
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 068-L1-1

--- page 2 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/9/26
Line
L2
Shift
1
Operator
Clyde Crabtree
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1303
Pollock 3 oz
PK-25207
240
6:00a
11:10a
3.76
0.577
0.582
0.581
236
2
362
1301
Pollock stick 1 ozPK-25207
140
11:25a
2:20p
3.77
0.630
0.629
0.626
193
0
268
Stops, changeovers, remarks
c/o 1303 to 1301 11:10 - 11:25.
Odd blocks returned, count above is net.
Detector and scale checks on log:   Y
Operator signature
Clyde Crabtree
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 068-L2-1

--- page 3 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/9/26
Line
L3
Shift
1
Operator
Omar Smith
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1204
Haddock 4 oz
HD-25094
180
6:00a
10:10a
4.71
0.620
0.620
0.628
273
1
268
1206
Haddock 6 oz
HD-25094
172
10:25a
2:20p
4.72
0.963
0.957
0.954
173
0
177
Stops, changeovers, remarks
c/o 1204 to 1206 10:10 - 10:25.
Detector and scale checks on log:   Y
Operator signature
Omar Smith
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 068-L3-1

--- page 4 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/9/26
Line
L1
Shift
2
Operator
Walter Jensen
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1106
Cod 6 oz
CD-25118
192
3:00p
7:20p
4.72
0.958
0.959
0.956
187
1
212
1104
Cod 4 oz
CD-25118
160
7:35p
11:20p
4.72
0.621
0.621
0.626
236
0
212
Stops, changeovers, remarks
c/o 1106 to 1104 7:20 - 7:35.
infeed jam 4:40 - 4:48.
Detector and scale checks on log:   Y
Operator signature
Walter Jensen
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 068-L1-2

--- page 5 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/9/26
Line
L3
Shift
2
Operator
Scott Reed
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1204
Haddock 4 oz
HD-25094
212
3:00p
7:10p
4.71
0.622
0.629
0.628
370
0
265
1304
Pollock 4 oz
PK-25207
196
7:25p
11:20p
4.71
0.628
0.621
0.627
233
0
254
Stops, changeovers, remarks
5:32 - 5:40 infeed jam, cleared.
c/o to pollock 7:10, running again 7:25. HMI screen sticking again after the c/o.
Blocks: haddock 212, pollock 196, counted off the cartons.
Detector and scale checks on log:   Y
Operator signature
Scott Reed
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 068-L3-2

--- page 6 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/10/26
Line
L1
Shift
1
Operator
Mason Papadakis
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1104
Cod 4 oz
CD-25118
352
6:00a
2:20p
4.72
0.626
0.628
0.621
529
3
486
Stops, changeovers, remarks
Good shift, no stops.
Detector and scale checks on log:   Y
Operator signature
Mason Papadakis
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 069-L1-1

--- page 7 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/10/26
Line
L2
Shift
1
Operator
Clyde Crabtree
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1301
Pollock stick 1 oz PK-25207
160
6:00a
9:55a
3.77
0.620
0.620
0.626
221
0
307
1304
Pollock 4 oz
PK-25207
184
10:10a
2:20p
4.71
0.623
0.626
0.622
272
0
277
Stops, changeovers, remarks
MD kick 12:31, case opened up and dumped to QA tub, nothing seen. Detector fine before and after.
c/o 1301 to 1304 9:55 - 10:10.
label roll 1:15 - 1:20.
Detector and scale checks on log:   Y
Operator signature
Clyde Crabtree
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 069-L2-1

--- page 8 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/10/26
Line
L3
Shift
1
Operator
Omar Smith
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1206
Haddock 6 oz
HD-25094
160
6:00a
9:40a
4.71
0.958
0.959
0.955
157
1
176
1204
Haddock 4 oz
HD-25094
120
9:55a
12:40p
4.72
0.630
0.626
0.629
177
0
181
1304
Pollock 4 oz
PK-25207
64
12:55p
2:20p
4.72
0.619
0.620
0.624
95
0
89
Stops, changeovers, remarks
c/o 1206 to 1204 9:40 - 9:55.
c/o 1204 to 1304 12:40 - 12:55.
Detector and scale checks on log:   Y
Operator signature
Omar Smith
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 069-L3-1

--- page 9 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/10/26
Line
L1
Shift
2
Operator
Walter Jensen
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1304
Pollock 4 oz
PK-25207
140
3:00p
6:15p
4.73
0.620
0.626
0.623
209
0
188
1106
Cod 6 oz
CD-25118 / 25131
248
6:30p
11:20p
4.71
0.962
0.954
0.964
169
7
266
Stops, changeovers, remarks
Power blip. Case log PC and HMI counter both dead 8:40 to 10:10. Kept sawing, labels
still printed. HMI total is short for that stretch - go by the pallets.
7 labels wasted getting the printer lined up again.
Detector and scale checks on log:   Y
Operator signature
Walter Jensen
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 069-L1-2

--- page 10 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/10/26
Line
L3
Shift
2
Operator
Scott Reed
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1303
Pollock 3 oz
PK-25207
220
3:00p
7:50p
3.77
0.579
0.579
0.585
219
1
316
1204
Haddock 4 oz
HD-25094
152
8:05p
11:20p
4.73
0.627
0.619
0.623
230
1
200
Stops, changeovers, remarks
c/o 1303 to 1204 7:50 - 8:05.
case sealer tape 10:05 - 10:10.
Detector and scale checks on log:   Y
Operator signature
Scott Reed
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 069-L3-2

--- page 11 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/11/26
Line
L1
Shift
1
Operator
Mason Papadakis
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1105
Cod 5 oz
CD-25131
164
6:00a
10:00a
4.72
0.794
0.794
0.787
247
0
185
1106
Cod 6 oz
CD-25131
184
10:15a
2:20p
4.71
0.960
0.961
0.960
163
0
157
Stops, changeovers, remarks
c/o to 6 oz 10:00. Leftover blocks went back to FZ at end of shift.
Detector and scale checks on log:   Y
Operator signature
Mason Papadakis
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 070-L1-1

--- page 12 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/11/26
Line
L2
Shift
1
Operator
Clyde Crabtree
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1303
Pollock 3 oz
PK-25207 / 26011
328
6:00a
2:20p
3.76
0.582
0.582
0.589
326
4
515
Stops, changeovers, remarks
11:38 to 11:46 down, maintenance at the HMI, screen and clock.
Detector and scale checks on log:   Y
Operator signature
Clyde Crabtree
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 070-L2-1

--- page 13 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/11/26
Line
L3
Shift
1
Operator
Omar Smith
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1204
Haddock 4 oz
HD-25094
200
6:00a
10:50a
4.72
0.622
0.630
0.619
295
0
289
1303
Pollock 3 oz
PK-26011
148
11:05a
2:20p
3.76
0.588
0.578
0.586
146
0
217
Stops, changeovers, remarks
c/o 1204 to 1303 10:50 - 11:05.
Detector and scale checks on log:   Y
Operator signature
Omar Smith
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 070-L3-1

--- page 14 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/11/26
Line
L1
Shift
2
Operator
Walter Jensen
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1104
Cod 4 oz
CD-25131
212
3:00p
7:55p
4.71
0.630
0.622
0.626
315
1
274
1105
Cod 5 oz
CD-25131
140
8:10p
11:20p
4.72
0.794
0.793
0.793
207
0
163
Stops, changeovers, remarks
c/o 1104 to 1105 7:55 - 8:10.
Detector and scale checks on log:   Y
Operator signature
Walter Jensen
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 070-L1-2

--- page 15 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/11/26
Line
L3
Shift
2
Operator
Scott Reed
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1206
Haddock 6 oz
HD-25094
200
3:00p
7:25p
4.71
0.957
0.954
0.955
201
0
192
1304
Pollock 4 oz
PK-26011
160
7:40p
11:20p
4.72
0.623
0.624
0.619
238
0
247
Stops, changeovers, remarks
c/o to pollock 7:25.
Detector and scale checks on log:   Y
Operator signature
Scott Reed
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 070-L3-2

--- page 16 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/12/26
Line
L1
Shift
1
Operator
Mason Papadakis
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1106
Cod 6 oz
CD-25131
200
6:00a
10:40a
4.72
0.956
0.960
0.961
197
0
217
1104
Cod 4 oz
CD-25131
152
10:55a
2:20p
4.73
0.627
0.627
0.625
225
0
221
Stops, changeovers, remarks
c/o 1106 to 1104 10:40 - 10:55.
Detector and scale checks on log:   Y
Operator signature
Mason Papadakis
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 071-L1-1

--- page 17 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/12/26
Line
L2
Shift
1
Operator
Clyde Crabtree
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1105
Cod 5 oz
CD-25131
312
6:00a
12:20p
4.72
0.790
0.790
0.787
461
0
327
1206
Haddock 6 oz
HD-26003
80
12:35p
2:20p
4.72
0.956
0.962
0.964
78
0
90
Stops, changeovers, remarks
Short-handed at lunch, relief ran it. c/o to haddock 6 oz 12:20, going 12:35.
MD check 1:10 no on ferrous. Ran out the belt, stopped 1:22. Balance reset, all three good 1:40,
back on 1:42. HOLD tag on pallet 11.
Detector and scale checks on log:   Y
Operator signature
Clyde Crabtree
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 071-L2-1

--- page 18 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/12/26
Line
L3
Shift
1
Operator
Omar Smith
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1304
Pollock 4 oz
PK-26011
172
6:00a
10:20a
4.72
0.623
0.627
0.630
255
1
219
1301
Pollock stick 1 oz PK-26011
152
10:35a
2:20p
3.77
0.629
0.628
0.627
212
1
299
Stops, changeovers, remarks
c/o 1304 to 1301 10:20 - 10:35.
Leftover blocks back to FZ, taken off the count.
Detector and scale checks on log:   Y
Operator signature
Omar Smith
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 071-L3-1

--- page 19 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/12/26
Line
L1
Shift
2
Operator
Walter Jensen
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1105
Cod 5 oz
CD-25131
204
3:00p
7:35p
4.72
0.789
0.797
0.795
301
1
258
1106
Cod 6 oz
CD-25131
148
7:50p
11:20p
4.71
0.959
0.963
0.964
147
0
156
Stops, changeovers, remarks
c/o 1105 to 1106 7:35 - 7:50.
Detector and scale checks on log:   Y
Operator signature
Walter Jensen
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 071-L1-2

--- page 20 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/12/26
Line
L3
Shift
2
Operator
Scott Reed
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1204
Haddock 4 oz
HD-26003
228
3:00p
8:10p
4.71
0.627
0.625
0.624
341
0
296
1303
Pollock 3 oz
PK-26011
140
8:25p
11:20p
3.76
0.588
0.577
0.588
138
0
218
Stops, changeovers, remarks
c/o 1204 to 1303 8:10 - 8:25.
infeed jam 4:40 - 4:48.
Detector and scale checks on log:   Y
Operator signature
Scott Reed
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 071-L3-2

--- page 21 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/13/26
Line
L1
Shift
1
Operator
Mason Papadakis
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1104
Cod 4 oz
CD-25131
400
6:00a
2:20p
4.71
0.626
0.603
0.602
589
0
647
Stops, changeovers, remarks
9:12 jam at scale infeed, cases stacked up on the scale. Cleared 9:17.
9:55 blade change, re-set slab stop, sawing 10:05. Weights running a bit high before that,
right on target after.
Detector and scale checks on log:   Y
Operator signature
Mason Papadakis
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 072-L1-1

--- page 22 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/13/26
Line
L2
Shift
1
Operator
Clyde Crabtree
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1304
Pollock 4 oz
PK-26011
192
6:00a
10:50a
4.72
0.619
0.620
0.630
283
1
258
1301
Pollock stick 1 oz PK-26011
140
11:05a
2:20p
3.77
0.619
0.630
0.622
195
0
269
Stops, changeovers, remarks
c/o 1304 to 1301 10:50 - 11:05.
belt tracking 12:50 - 12:56.
Detector and scale checks on log:   Y
Operator signature
Clyde Crabtree
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 072-L2-1

--- page 23 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/13/26
Line
L3
Shift
1
Operator
Omar Smith
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1206
Haddock 6 oz
HD-26003
180
6:00a
10:20a
4.72
0.956
0.958
0.955
177
0
191
1204
Haddock 4 oz
HD-26003
160
10:35a
2:20p
4.71
0.619
0.624
0.624
237
1
220
Stops, changeovers, remarks
MD kick 8:44, case broken down, small wire off a carton strap. Given to QA. Detector fine after.
c/o 1206 to 1204 10:20 - 10:35.
Detector and scale checks on log:   Y
Operator signature
Omar Smith
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 072-L3-1

--- page 24 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/13/26
Line
L1
Shift
2
Operator
Walter Jensen
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1106
Cod 6 oz
CD-25131
332
3:00p
11:20p
4.71
0.963
0.961
0.958
330
2
321
Stops, changeovers, remarks
Good shift, no stops.
Detector and scale checks on log:   Y
Operator signature
Walter Jensen
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 072-L1-2

--- page 25 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/13/26
Line
L3
Shift
2
Operator
Scott Reed
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1303
Pollock 3 oz
PK-26011
184
3:00p
7:20p
3.76
0.585
0.579
0.589
184
0
266
1206
Haddock 6 oz
HD-26003
156
7:35p
11:20p
4.71
0.955
0.960
0.965
153
0
173
Stops, changeovers, remarks
c/o 1303 to 1206 7:20 - 7:35.
label roll 9:12 - 9:18.
Leftover blocks back to FZ, taken off the count.
Detector and scale checks on log:   Y
Operator signature
Scott Reed
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 072-L3-2

--- page 26 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/14/26
Line
L1
Shift
1
Operator
Mason Papadakis
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1206
re-pass
-
-
6:18a
6:47a
40
0
-
1105
Cod 5 oz
CD-25131
220
7:10a
12:00p
4.72
0.789
0.790
0.795
327
1
235
Stops, changeovers, remarks
First thing: ran the hold pallet from L2 Thursday (pallet 11, 40 cs) back through the
L1 detector, 6:18 to 6:47. No kicks. Back to FZ-B. Then 5 oz from 7:10.
Detector and scale checks on log:   Y
Operator signature
Mason Papadakis
Lead
Blocks are 16.5 lb. Times are plant clock. T = slab stop thickness, calipered at start, mid run, end.   Case total is read off the HMI at end of run.
SR-2 / 073-L1-1

--- page 27 of 27 ---
Castle Flats Seafood Company
SAW RUN SHEET   form SR-2 (rev 11/24)
Date
3/14/26
Line
L3
Shift
1
Operator
Omar Smith
Item
Product
Block lot(s)
Blocks
used
Start
Stop
L (in)
T start
T mid
T end
HMI case
total
Labels
spoiled
Dust + trim
lb
1204
Haddock 4 oz
HD-26003
240
6:00a
12:00p
4.72
0.627
0.629
0.624
357
0
336

… (the rest is in the original file)
```
