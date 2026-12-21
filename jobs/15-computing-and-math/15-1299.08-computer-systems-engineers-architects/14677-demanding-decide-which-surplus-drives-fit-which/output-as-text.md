# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Delgado\_Sidon\_drives.docx

[Open the file](output/Memo_Delgado_Sidon_drives.docx) · Word document, 39 KB

**MEMO**

**To:** Reggie Delgado

**From:** Systems engineering, for Vikram Bennett

**cc:** Vikram Bennett, Luz Howard

**Date:** July 20, 2026

**Re:** Which of Sidon's drives to buy

**Take Lots 1, 2 and 5 from Yazoo Basin. Leave Lots 3 and 4. Buy 12 new drives from Memphis.** That covers all five jobs through June 2030 for **\$9,723.56**, which leaves \$276.44 of the \$10,000.

Lot 2 depends on a test that Josiah will run in Greenwood this week, before we owe anything for it. If it fails, we have a second plan that costs \$9,862.66. Please approve up to the full \$10,000 today, so that the orders on Friday are not held up.

#### What it costs

| **What we buy**                                   | **Price** | **With premium, tax and freight** |
|---------------------------------------------------|-----------|-----------------------------------|
| Lot 1: 26 solid state drives from working servers | \$3,400   | \$4,001.80                        |
| Lot 2: 12 NetApp solid state drives, if they pass | \$900     | \$1,059.30                        |
| Lot 5: 16 hard drives                             | \$1,150   | \$1,353.55                        |
| Memphis: 7 Toshiba and 5 heat-proof drives, new   | \$3,013   | \$3,308.91                        |
| **Total**                                         |           | **\$9,723.56**                    |

#### Why not the whole room for \$9,900

With the buyer's premium and sales tax, \$9,900 becomes **\$11,652.30**. That is over budget before we buy anything new, and we would still need the Memphis drives. The two lots we would be adding are no use to us:

- **Lot 3, the nearly new Samsungs, \$4,590 with premium and tax.** They are healthy and fast in a simple test. But they are made for home computers. They have no protection for what is being written when the power drops, and they slow down when every write has to be safely stored first, which is how the bale system works. They are also too small for the backup, camera and vault jobs.

- **Lot 4, the "like new" Seagates, \$2,236 with premium and tax.** Seven of the eight are not new. The usual hour counter shows under 60 hours, but a second record inside each drive shows about 42,000 to 44,000, or close to five years of running. The counters were reset. I can't say by whom. New Toshibas for the same job cost less.

#### What goes where

| **Job**                     | **Drives**              | **Why**                                                                                                                                                                                                     |
|-----------------------------|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bale system (three servers) | Lots 1 and 2: 15 in use | Last fall's slow receipts and timed-out handhelds trace to the drives there now. These are server drives that protect what they are writing if the power fails. Room and wear are enough through June 2030. |
| Backup server               | New: 6 Toshiba          | It is the only backup copy on site, so it gets new drives with a five-year warranty.                                                                                                                        |
| Camera recorder             | Lot 5: 6 WD Purple      | Made for camera recorders. They hold 60 days for the scales and 35 for the rest at harvest rates, with about 6% to spare.                                                                                   |
| Edge boxes, four hot        | New: 4 heat-proof       | The three press floor boxes and the West scale kiosk get too hot for ordinary drives. The kiosk was not on the original hot list.                                                                           |
| Edge boxes, four cool       | Lot 1: 4 small Intel    | Small and old, but sound, and they protect scans in a power cut.                                                                                                                                            |
| Bank vault copies           | Lot 5: 5 WD Red         | Big enough for the largest weekly copy. Good for this job only.                                                                                                                                             |

Each kind of drive also gets a spare on the shelf. Of the 54 used drives in the three lots, 30 go to work and 9 are spares. The other 15 are worn out, failing or locked. The lots are sold whole, so we can't leave those behind.

#### What we haven't proved yet

**Lot 2 will work in our servers.** Josiah's machine could not read these drives and he put them down as dead. They are not. NetApp sets its drives up in its own format, and they need reformatting. It is a common fix, but nobody has tried it on these twelve. Eight look healthy, and we need six for the servers and one spare. He will practise on a worn-out one first.

**If it fails,** we leave Lot 2 and buy two more new drives from Memphis. That total is \$9,862.66. The bale system would be good for this harvest and next. It would need at least three more drives before fall 2028, about \$1,800 plus freight at today's price, and the old photo archive would stay on the FS01 server until we add more than that.

One risk: in the yard, if you break it you bought it. If the reformat ruined Lot 2 and we had to pay for it, we could not also afford those two new drives.

**The bale system will be fast enough at harvest.** BaleTrak wants each record saved in 5 thousandths of a second. It averaged 38 last November. The right kind of drive should fix that, but we have not measured these. Josiah tests the drives this week and the finished system before August 28. If it misses, we move BaleTrak's log onto the fastest drives and test again. There is no money left in this plan for anything beyond that.

**Used drives will last.** There is no warranty and no returns. The systems keep running if one drive fails, and the spares are on the shelf. The camera spare shows old cable errors, so Josiah will retest it. If it is bad, a new one adds \$240.75, which fits if Lot 2 passes but not if it fails.

#### What we need from you, and when

| **When**                        | **What**                                                                                                                                         |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Today, July 20                  | Your approval to spend up to \$10,000.                                                                                                           |
| Thursday, July 23               | Josiah reports the test results to Vikram.                                                                                                       |
| Friday, July 24, before noon    | Vikram gives Yazoo Basin our lot numbers in writing. Luz places the Memphis order the same day, because Memphis does not hold stock without one. |
| Within five days of that notice | Your check to Yazoo Basin: \$6,414.65 with Lot 2, or \$5,355.35 without it.                                                                      |
| By July 31                      | Josiah picks up the drives and wipes them. Sidon's data is still on them.                                                                        |

## Sidon\_drive\_plan.xlsx

[Open the file](output/Sidon_drive_plan.xlsx) · Excel workbook, 63 KB

**Sheet: Read first**

| Sidon drives: what we take and where it goes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quiver River Compress &amp; Warehouse Co., July 20, 2026. For Vikram Bennett and Josiah Vandenberg. |   |   |   |   |   |   |
| The answer |   |   |   |   |   |   |
| Take Lots 1, 2 and 5. Leave Lots 3 and 4. Buy 7 Toshiba 12 TB and 5 industrial 480 GB drives from Memphis. Lot 2 depends on the reformat test on July 20 to 23. If it fails, leave Lot 2 and add 2 Samsung PM893. |   |   |   |   |   |   |
| Money | Recommended | If Lot 2 fails |   |   |   |   |
| All in | 9723.56 | 9862.66 |   |   |   |   |
| Left of \$10,000 | 276.44 | 137.34 |   |   |   |   |
| The 74 drives | Lot 1 | Lot 2 | Lot 3 | Lot 4 | Lot 5 | All |
| IN SERVICE | 13 | 6 | 0 | 0 | 11 | 30 |
| SPARE | 4 | 2 | 0 | 0 | 3 | 9 |
| NOT USED | 9 | 4 | 0 | 0 | 2 | 15 |
| DO NOT BUY | 0 | 0 | 12 | 8 | 0 | 20 |
| Total | 26 | 12 | 12 | 8 | 16 | 74 |
| Does it do the job? | Need | We get | Pass? | Sheet |   |   |
| Cluster: fullest node if its biggest drive dies, June 2030, archive included | 0.85 | 0.8284 | Pass | Cluster |   |   |
| Cluster: life left on the most worn drive, June 2030, % (my floor is 10) | 10 | 33.0399 | Pass | Cluster |   |   |
| Backup server: pool full in June 2030 | 0.8 | 0.733 | Pass | Backup and vault |   |   |
| Recorder: TB needed, and TB before it starts deleting | 28.6146 | 30.248 | Pass | Recorder |   |   |
| Hot edge boxes: hottest drive case, C | 85 | 75.3 | Pass | Edge boxes |   |   |
| Cool edge boxes: hottest drive case, C | 70 | 50.1 | Pass | Edge boxes |   |   |
| Vault: hours to wipe and write, in a 59-hour window | 59 | 33.0247 | Pass | Backup and vault |   |   |
| Cluster: SQL log write, ms | 5 | Not measured | Test first | Tests July 20-23 |   |   |
| Cluster: NetApp drives take the reformat | 7 of 8 | Not tried | Test first | Tests July 20-23 |   |   |
| What differs from the notes in the folder |   |   |   |   |   |   |
| •  Lot 2 is not dead. The drives report healthy at 3.84 TB but use 520-byte sectors. Eight of twelve look good. |   |   |   |   |   |   |
| •  The QVO won a test that does not wait for data to be safely stored. The bale system does wait. The QVO sheet shows no power-cut protection. |   |   |   |   |   |   |
| •  Lot 4 is not new. Seven of eight drives have run about five years and had their hour counters reset. |   |   |   |   |   |   |
| •  1-05 and 5-03 are marked BAD, but the errors are from a cable. Both drives are clean. |   |   |   |   |   |   |
| •  1-04 is marked "use first", but it is locked with a password. |   |   |   |   |   |   |
| •  1-06 and 1-12 are marked ok, but have 16% and 13% life left. 1-10, 5-05 and 5-12 say ok or PASSED, but are failing. |   |   |   |   |   |   |
| •  The four S3710 marked "junk?" are sound. The two marked "SMART fail" are not. |   |   |   |   |   |   |
| •  The WD Reds are sold for NAS use but are shingled. Vault only. |   |   |   |   |   |   |
| •  EB-04 is a hot box too. |   |   |   |   |   |   |

**Sheet: Drives**

| All 74 drives, by tag |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nothing leaves Greenwood until the lots are bought. Green goes in, blue goes on the shelf, grey is bought but not used, red stays behind. |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Drive | Size | Serial | Do this | System | Node, box or place | Why | Life left, % | Hours | Before it goes in | If Lot 2 is not bought |
| 1-01 | Samsung PM883 | 1.92 TB | S4WANX0N180322 | IN SERVICE | Bale cluster | drew-pve2 | Server drive with power-cut protection. 78% life left and this job uses about 23%. | 78 | 33110 | Wipe. | No change |
| 1-02 | Samsung PM883 | 1.92 TB | S4WANX0N283823 | NOT USED | - | - | 9% life left. It says PASSED, but this job would wear it out. | 9 | 52764 | Wipe before disposal. | No change |
| 1-03 | Samsung PM883 | 1.92 TB | S4WANX0N111957 | IN SERVICE | Bale cluster | drew-pve3 | Server drive with power-cut protection. 69% life left and this job uses about 23%. | 69 | 33127 | Wipe. | No change |
| 1-04 | Samsung PM883 | 1.92 TB | S4WANX0N958318 | NOT USED | - | - | Locked with a password we do not have. Low hours, but we can neither use it nor wipe it. | 96 | 6120 | Ask Bruce Holmes if Sidon has the password. If yes, unlock and wipe: it becomes a spare. If no, destroy it. | No change |
| 1-05 | Samsung PM883 | 1.92 TB | S4WANX0N948579 | IN SERVICE | Bale cluster | drew-pve3 | The 2,318 errors are cable errors from the old server, not the drive. The drive itself is clean: no bad spots, 74% life left. | 74 | 33098 | Retest in our R640: the CRC count must stay at 2,318. If it climbs, use 1-08 here. Wipe. | No change |
| 1-06 | Samsung PM883 | 1.92 TB | S4WANX0N596767 | NOT USED | - | - | 16% life left. Under half its rated writes from the outside, but it rewrote each one about 4.5 times inside, and that is what wears it. | 16 | 41903 | Wipe before disposal. | No change |
| 1-07 | Samsung PM883 | 1.92 TB | S4WANX0N573979 | IN SERVICE | Bale cluster | drew-pve1 | Server drive with power-cut protection. 56% life left and this job uses about 23%. | 56 | 41877 | Wipe. | No change |
| 1-08 | Samsung PM883 | 1.92 TB | S4WANX0N439487 | SPARE | Bale cluster | Shelf, Drew | Cluster spare for the PM883s. Clean, 42% life left. | 42 | 47215 | Wipe. | IN SERVICE, drew-pve3 |
| 1-09 | Samsung PM883 | 1.92 TB | S4WANX0N215798 | IN SERVICE | Bale cluster | drew-pve2 | Server drive with power-cut protection. 63% life left and this job uses about 23%. | 63 | 33140 | Wipe. | No change |
| 1-10 | Samsung PM883 | 1.92 TB | S4WANX0N224142 | NOT USED | - | - | Failing. 61 bad blocks, 14 unrecoverable errors, 9 failed writes. PASSED means little here. | 52 | 46120 | Wipe, or destroy if it will not wipe. | No change |
| 1-11 | Samsung PM883 | 1.92 TB | S4WANX0N567493 | SPARE | Bale cluster | Shelf, Drew (2nd spare) | Extra. Clean, but 34% life left, the least of the usable ones. | 34 | 47230 | Wipe. | Becomes the shelf spare |
| 1-12 | Samsung PM883 | 1.92 TB | S4WANX0N883647 | NOT USED | - | - | 13% life left. Same story as 1-06: heavy rewriting inside the drive. | 13 | 41911 | Wipe before disposal. | No change |
| 1-13 | Samsung PM883 | 1.92 TB | S4WANX0N191897 | IN SERVICE | Bale cluster | drew-pve1 | Server drive with power-cut protection. 82% life left and this job uses about 23%. | 82 | 24316 | Wipe. | No change |
| 1-14 | Samsung PM883 | 1.92 TB | S4WANX0N259252 | NOT USED | - | - | 12% life left. It says PASSED, but this job would wear it out. | 12 | 52790 | Wipe before disposal. | No change |
| 1-15 | Intel DC S3710 | 800 GB | BTHV112648800OGN | IN SERVICE | Bale cluster | drew-pve2 | Old, not junk. Passes its own power-cut test, 86% life left, barely worn by this job. Adds the last bit of room the photo archive needs. | 86 | 61240 | Wipe. Goes in once the old drives are out. | No change |
| 1-16 | Intel DC S3710 | 800 GB | BTHV846520800OGN | IN SERVICE | Bale cluster | drew-pve3 | Old, not junk. Passes its own power-cut test, 79% life left, barely worn by this job. Adds the last bit of room the photo archive needs. | 79 | 61255 | Wipe. Goes in once the old drives are out. | No change |
| 1-17 | Intel DC S3710 | 800 GB | BTHV860639800OGN | NOT USED | - | - | Its power-cut protection has failed its own test. Data could be lost when the lights go out. | 89 | 61248 | Wipe before disposal. | No change |
| 1-18 | Intel DC S3710 | 800 GB | BTHV672512800OGN | SPARE | Bale cluster | Shelf, Drew | Spare for the S3710s. Passes its power-cut test, 67% life left. | 67 | 66102 | Wipe. | No change |
| 1-19 | Intel DC S3710 | 800 GB | BTHV009131800OGN | NOT USED | - | - | Its power-cut protection has failed its own test. Data could be lost when the lights go out. | 73 | 66087 | Wipe before disposal. | No change |
| 1-20 | Intel DC S3710 | 800 GB | BTHV901220800OGN | IN SERVICE | Bale cluster | drew-pve1 | Old, not junk. Passes its own power-cut test, 91% life left, barely worn by this job. Adds the last bit of room the photo archive needs. | 91 | 61251 | Wipe. Goes in once the old drives are out. | No change |
| 1-21 | Intel DC S3510 | 480 GB | BTWA511931480GGN | IN SERVICE | Edge boxes | EB-01 Dispatch office | Cool location. Power-cut protection passes, 77% life left, and the job uses about 12%. Small and slow is fine here. | 77 | 54410 | Wipe. | No change |
| 1-22 | Intel DC S3510 | 480 GB | BTWA043628480GGN | IN SERVICE | Edge boxes | EB-03 Scale East | Cool location. Power-cut protection passes, 59% life left, and the job uses about 12%. Small and slow is fine here. | 59 | 54402 | Wipe. | No change |
| 1-23 | Intel DC S3510 | 480 GB | BTWA977656480GGN | NOT USED | - | - | 4% life left. Worn out. | 4 | 54433 | Wipe before disposal. | No change |
| 1-24 | Intel DC S3510 | 480 GB | BTWA013597480GGN | SPARE | Edge boxes | Shelf, Drew | Spare for the S3510s. One bad spot in six years, not growing as far as we can see. 72% life left. | 72 | 54391 | Wipe. Use only in EB-01, 02, 03 or 08, never in a hot box. | No change |
| 1-25 | Intel DC S3510 | 480 GB | BTWA152683480GGN | IN SERVICE | Edge boxes | EB-08 Whse C dock office | Cool location. Power-cut protection passes, 53% life left, and the job uses about 12%. Small and slow is fine here. | 53 | 54420 | Wipe. | No change |
| 1-26 | Intel DC S3510 | 480 GB | BTWA121549480GGN | IN SERVICE | Edge boxes | EB-02 Gin receiving | Cool location. Power-cut protection passes, 65% life left, and the job uses about 12%. Small and slow is fine here. | 65 | 54418 | Wipe. | No change |
| 2-01 | NetApp X357A | 3.84 TB | S2LANX0J585818 | IN SERVICE | Bale cluster | drew-pve2 | Healthy, 88% life left, made for servers, protects data in a power cut. Not dead: NetApp formatted it with 520-byte sectors, which our servers can't read. | 88 | 51210 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 2-02 | NetApp X357A | 3.84 TB | S2LANX0J740445 | IN SERVICE | Bale cluster | drew-pve2 | Healthy, 81% life left, made for servers, protects data in a power cut. Not dead: NetApp formatted it with 520-byte sectors, which our servers can't read. | 81 | 51233 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 2-03 | NetApp X357A | 3.84 TB | S2LANX0J928199 | NOT USED | - | Practice piece | 96% worn out. Use it first to practise the reformat, because we would never use it anyway. | 4 | 60877 | Wipe before disposal. | Not bought |
| 2-04 | NetApp X357A | 3.84 TB | S2LANX0J988898 | IN SERVICE | Bale cluster | drew-pve1 | Healthy, 91% life left, made for servers, protects data in a power cut. Not dead: NetApp formatted it with 520-byte sectors, which our servers can't read. | 91 | 48122 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 2-05 | NetApp X357A | 3.84 TB | S2LANX0J207738 | SPARE | Bale cluster | Shelf, Drew | Cluster spare for the NetApp drives. Healthy, 76% life left. | 76 | 51198 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 2-06 | NetApp X357A | 3.84 TB | S2LANX0J190216 | NOT USED | - | - | The drive is predicting its own failure: 97 bad spots and an unrecoverable read error. | 69 | 51241 | Wipe, or destroy if it will not wipe. | Not bought |
| 2-07 | NetApp X357A | 3.84 TB | S2LANX0J141486 | SPARE | Bale cluster | Shelf, Drew (2nd spare) | Extra. Healthy, 62% life left, the most worn of the eight good ones. Takes the place of any NetApp that fails the test. | 62 | 60892 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 2-08 | NetApp X357A | 3.84 TB | S2LANX0J295069 | IN SERVICE | Bale cluster | drew-pve3 | Healthy, 83% life left, made for servers, protects data in a power cut. Not dead: NetApp formatted it with 520-byte sectors, which our servers can't read. | 83 | 48140 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 2-09 | NetApp X357A | 3.84 TB | S2LANX0J449279 | NOT USED | - | - | Says OK, but has 412 bad spots and 10 unrecoverable errors. Failing. | 73 | 51225 | Wipe, or destroy if it will not wipe. | Not bought |
| 2-10 | NetApp X357A | 3.84 TB | S2LANX0J342895 | IN SERVICE | Bale cluster | drew-pve3 | Healthy, 85% life left, made for servers, protects data in a power cut. Not dead: NetApp formatted it with 520-byte sectors, which our servers can't read. | 85 | 48117 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 2-11 | NetApp X357A | 3.84 TB | S2LANX0J348568 | NOT USED | - | - | 91% worn out. Would not last the job. | 9 | 60881 | Second practice piece if needed. Wipe before disposal. | Not bought |
| 2-12 | NetApp X357A | 3.84 TB | S2LANX0J571509 | IN SERVICE | Bale cluster | drew-pve1 | Healthy, 78% life left, made for servers, protects data in a power cut. Not dead: NetApp formatted it with 520-byte sectors, which our servers can't read. | 78 | 51207 | Pull only if Lot 2 passes and is bought. Goes in as 512-byte, after the full write-and-read test. | Not bought |
| 3-01 | Samsung 870 QVO | 4 TB | S5STNF0R104552 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 885 | Leave in Greenwood. | No change |
| 3-02 | Samsung 870 QVO | 4 TB | S5STNF0R818915 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 1359 | Leave in Greenwood. | No change |
| 3-03 | Samsung 870 QVO | 4 TB | S5STNF0R486367 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 725 | Leave in Greenwood. | No change |
| 3-04 | Samsung 870 QVO | 4 TB | S5STNF0R522165 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 1341 | Leave in Greenwood. | No change |
| 3-05 | Samsung 870 QVO | 4 TB | S5STNF0R162832 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 1333 | Leave in Greenwood. | No change |
| 3-06 | Samsung 870 QVO | 4 TB | S5STNF0R769859 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 1348 | Leave in Greenwood. | No change |
| 3-07 | Samsung 870 QVO | 4 TB | S5STNF0R165172 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 762 | Leave in Greenwood. | No change |
| 3-08 | Samsung 870 QVO | 4 TB | S5STNF0R149632 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 1428 | Leave in Greenwood. | No change |
| 3-09 | Samsung 870 QVO | 4 TB | S5STNF0R565008 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 697 | Leave in Greenwood. | No change |
| 3-10 | Samsung 870 QVO | 4 TB | S5STNF0R729614 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 1471 | Leave in Greenwood. | No change |
| 3-11 | Samsung 870 QVO | 4 TB | S5STNF0R105681 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 926 | Leave in Greenwood. | No change |
| 3-12 | Samsung 870 QVO | 4 TB | S5STNF0R191356 | DO NOT BUY | - | - | Healthy, but fits none of the five jobs. No power-cut protection and slow on safe writes (cluster, edge boxes). Too small at 4 TB for a 4.7 TB vault export or the backup and camera arrays. | 99 | 662 | Leave in Greenwood. | No change |
| 4-01 | Seagate Exos X16 | 16 TB | ZL2MDAMX | DO NOT BUY | - | - | Not new. The usual counter says 38 hours, but the drive's factory log says 42,816, about 4.9 years of running. The counter has been reset. | - | 42816 | Leave in Greenwood. | No change |
| 4-02 | Seagate Exos X16 | 16 TB | ZL201NJS | DO NOT BUY | - | - | Not new. The usual counter says 41 hours, but the drive's factory log says 43,102, about 4.9 years of running. The counter has been reset. | - | 43102 | Leave in Greenwood. | No change |
| 4-03 | Seagate Exos X16 | 16 TB | ZL20N6L1 | DO NOT BUY | - | - | Not new. The usual counter says 36 hours, but the drive's factory log says 42,790, about 4.9 years of running. The counter has been reset. | - | 42790 | Leave in Greenwood. | No change |
| 4-04 | Seagate Exos X16 | 16 TB | ZL204WVA | DO NOT BUY | - | - | The one honest drive in the lot: both counters say 57 hours. The lot is sold whole and the other seven are not worth it. | - | 57 | Leave in Greenwood. | No change |
| 4-05 | Seagate Exos X16 | 16 TB | ZL29VDYC | DO NOT BUY | - | - | Not new. The usual counter says 39 hours, but the drive's factory log says 44,218, about 5.0 years of running. The counter has been reset. | - | 44218 | Leave in Greenwood. | No change |
| 4-06 | Seagate Exos X16 | 16 TB | ZL2HS6KK | DO NOT BUY | - | - | Not new. The usual counter says 40 hours, but the drive's factory log says 42,833, about 4.9 years of running. The counter has been reset. | - | 42833 | Leave in Greenwood. | No change |
| 4-07 | Seagate Exos X16 | 16 TB | ZL20VTDX | DO NOT BUY | - | - | Not new. The usual counter says 35 hours, but the drive's factory log says 41,975, about 4.8 years of running. The counter has been reset. | - | 41975 | Leave in Greenwood. | No change |

… (18 more rows in the original file)

**Sheet: By system**

| What goes where, by system |   |   |   |   |   |
|---|---|---|---|---|---|
| New drives are numbered NEW-xx. Label them when they arrive. |   |   |   |   |   |
| System | Node, box or place | Tag | Drive | Status | Note |
| Bale cluster | drew-pve1 | 2-04 | NetApp X357A 3.84 TB | IN SERVICE | After the Lot 2 test |
| Bale cluster | drew-pve1 | 2-12 | NetApp X357A 3.84 TB | IN SERVICE | After the Lot 2 test |
| Bale cluster | drew-pve1 | 1-07 | Samsung PM883 1.92 TB | IN SERVICE |   |
| Bale cluster | drew-pve1 | 1-13 | Samsung PM883 1.92 TB | IN SERVICE |   |
| Bale cluster | drew-pve1 | 1-20 | Intel DC S3710 800 GB | IN SERVICE |   |
| Bale cluster | drew-pve2 | 2-01 | NetApp X357A 3.84 TB | IN SERVICE | After the Lot 2 test |
| Bale cluster | drew-pve2 | 2-02 | NetApp X357A 3.84 TB | IN SERVICE | After the Lot 2 test |
| Bale cluster | drew-pve2 | 1-01 | Samsung PM883 1.92 TB | IN SERVICE |   |
| Bale cluster | drew-pve2 | 1-09 | Samsung PM883 1.92 TB | IN SERVICE |   |
| Bale cluster | drew-pve2 | 1-15 | Intel DC S3710 800 GB | IN SERVICE |   |
| Bale cluster | drew-pve3 | 2-08 | NetApp X357A 3.84 TB | IN SERVICE | After the Lot 2 test |
| Bale cluster | drew-pve3 | 2-10 | NetApp X357A 3.84 TB | IN SERVICE | After the Lot 2 test |
| Bale cluster | drew-pve3 | 1-03 | Samsung PM883 1.92 TB | IN SERVICE |   |
| Bale cluster | drew-pve3 | 1-05 | Samsung PM883 1.92 TB | IN SERVICE | Watch the cable count on the retest |
| Bale cluster | drew-pve3 | 1-16 | Intel DC S3710 800 GB | IN SERVICE |   |
| Bale cluster | Shelf, Drew | 1-08 | Samsung PM883 1.92 TB | SPARE |   |
| Bale cluster | Shelf, Drew (2nd spare) | 1-11 | Samsung PM883 1.92 TB | SPARE |   |
| Bale cluster | Shelf, Drew | 1-18 | Intel DC S3710 800 GB | SPARE |   |
| Bale cluster | Shelf, Drew | 2-05 | NetApp X357A 3.84 TB | SPARE | After the Lot 2 test |
| Bale cluster | Shelf, Drew (2nd spare) | 2-07 | NetApp X357A 3.84 TB | SPARE | After the Lot 2 test |
| Backup server | drew-bk1, bay 1 | NEW-BK1 | Toshiba MG07 12 TB | IN SERVICE | One RAIDZ2 pool of six. Bays 7 and 8 stay empty. |
| Backup server | drew-bk1, bay 2 | NEW-BK2 | Toshiba MG07 12 TB | IN SERVICE |   |
| Backup server | drew-bk1, bay 3 | NEW-BK3 | Toshiba MG07 12 TB | IN SERVICE |   |
| Backup server | drew-bk1, bay 4 | NEW-BK4 | Toshiba MG07 12 TB | IN SERVICE |   |
| Backup server | drew-bk1, bay 5 | NEW-BK5 | Toshiba MG07 12 TB | IN SERVICE |   |
| Backup server | drew-bk1, bay 6 | NEW-BK6 | Toshiba MG07 12 TB | IN SERVICE |   |
| Backup server | Shelf, Drew | NEW-BK7 | Toshiba MG07 12 TB | SPARE | Test on arrival |
| Camera recorder | drew-nvr1, bay 1 | 5-01 | WD Purple 8 TB | IN SERVICE | One RAID 6 array of six |
| Camera recorder | drew-nvr1, bay 2 | 5-02 | WD Purple 8 TB | IN SERVICE |   |
| Camera recorder | drew-nvr1, bay 3 | 5-04 | WD Purple 8 TB | IN SERVICE |   |
| Camera recorder | drew-nvr1, bay 4 | 5-06 | WD Purple 8 TB | IN SERVICE |   |
| Camera recorder | drew-nvr1, bay 5 | 5-07 | WD Purple 8 TB | IN SERVICE |   |
| Camera recorder | drew-nvr1, bay 6 | 5-08 | WD Purple 8 TB | IN SERVICE |   |
| Camera recorder | Shelf, Drew | 5-03 | WD Purple 8 TB | SPARE | After the cable retest |
| Edge boxes | EB-01 Dispatch office | 1-21 | Intel DC S3510 480 GB | IN SERVICE |   |
| Edge boxes | EB-02 Gin receiving office | 1-26 | Intel DC S3510 480 GB | IN SERVICE |   |
| Edge boxes | EB-03 Truck scale East, scale house | 1-22 | Intel DC S3510 480 GB | IN SERVICE |   |
| Edge boxes | EB-04 Truck scale West, driver kiosk | NEW-EB1 | Industrial 480 GB DSI-25W-480T | IN SERVICE | Hot box. No other drive goes here. |
| Edge boxes | EB-05 Press floor 1 | NEW-EB2 | Industrial 480 GB DSI-25W-480T | IN SERVICE | Hot box. No other drive goes here. |
| Edge boxes | EB-06 Press floor 2 | NEW-EB3 | Industrial 480 GB DSI-25W-480T | IN SERVICE | Hot box. No other drive goes here. |
| Edge boxes | EB-07 Press floor, strapping line | NEW-EB4 | Industrial 480 GB DSI-25W-480T | IN SERVICE | Hot box. No other drive goes here. |
| Edge boxes | EB-08 Warehouse C dock office | 1-25 | Intel DC S3510 480 GB | IN SERVICE |   |
| Edge boxes | Shelf, Drew | NEW-EB5 | Industrial 480 GB DSI-25W-480T | SPARE | For EB-04, 05, 06, 07. Test on arrival. |
| Edge boxes | Shelf, Drew | 1-24 | Intel DC S3510 480 GB | SPARE | For EB-01, 02, 03, 08 only |
| Vault disks | Vault disk 1 | 5-09 | WD Red (NAS) 6 TB | IN SERVICE |   |
| Vault disks | Vault disk 2 | 5-10 | WD Red (NAS) 6 TB | IN SERVICE |   |
| Vault disks | Vault disk 3 | 5-11 | WD Red (NAS) 6 TB | IN SERVICE |   |
| Vault disks | Vault disk 4 | 5-13 | WD Red (NAS) 6 TB | IN SERVICE |   |
| Vault disks | Vault disk 5, end of season | 5-14 | WD Red (NAS) 6 TB | IN SERVICE | Stays in the bank box unplugged 18 months |
| Vault disks | Shelf, Drew | 5-15 | WD Red (NAS) 6 TB | SPARE | Never in an array |
| Vault disks | Shelf, Drew (2nd spare) | 5-16 | WD Red (NAS) 6 TB | SPARE | Never in an array |
| If Lot 2 is not bought, the cluster changes to this |   |   |   |   |   |
| System | Node | Tag | Drive | Status | Note |
| Bale cluster | drew-pve1 | 1-13 | Samsung PM883 1.92 TB | IN SERVICE |   |
| Bale cluster | drew-pve1 | 1-07 | Samsung PM883 1.92 TB | IN SERVICE |   |
| Bale cluster | drew-pve1 | NEW-PM1 | Samsung PM893 1.92 TB (new) | IN SERVICE |   |
| Bale cluster | drew-pve1 | 1-20 | Intel DC S3710 800 GB | IN SERVICE |   |

… (17 more rows in the original file)

**Sheet: Tests July 20-23**

| Tests in Greenwood, July 20 to 23 |   |   |   |   |
|---|---|---|---|---|
| Yard is open 8 to 4. Bring the spare R640, the 3.5-inch field box, a different cable for the field box, and sg3-utils already installed. |   |   |   |   |
| Step | What | How | Pass | If it fails |
| 1 | Practise the reformat on 2-03 | Match the serial first: lsscsi -g, then sg\_vpd -p sn /dev/sgN.<br>sg\_format --format --size=512 --fmtpinfo=0 /dev/sgN<br>Note how long it takes. Do not cut power part-way. | sg\_readcap -l shows 512-byte blocks and about 3.84 TB. The drive comes up as /dev/sdX. | Try 2-11. If neither takes it, stop. Do not touch the good eight. Lot 2 is out. |
| 2 | Reformat the good eight: 2-01, 02, 04, 05, 07, 08, 10, 12 | Same command, one at a time to start, then together. This erases them. | As step 1. Pull and reseat each one: it must come back at 512. | Leave that drive out. Count what is left against the table below. |
| 3 | Safe-write speed on each of the eight, and on 1-01, 1-15 and 3-01 to compare | fio --name=safe --filename=/dev/sdX --rw=randwrite --bs=4k --iodepth=1 --numjobs=1 --ioengine=libaio --direct=1 --fdatasync=1 --runtime=60 --time\_based<br>This waits for each write to be safely stored, as a database log does. Last week's test did not. | Write plus sync, 99th percentile, 1 ms or less. | Leave that drive out. If 1-01 or 1-15 also fails, call the whole cluster plan in question before Friday. |
| 4 | Full write and read back on the eight | fio --name=full --filename=/dev/sdX --rw=write --bs=1M --iodepth=8 --ioengine=libaio --direct=1 --verify=crc32c<br>Allow 3 hours or more. Then smartctl -a /dev/sdX. | No verify errors. Bad spots (grown defects) still 0. Uncorrected errors still 0. | Leave that drive out. |
| 5 | 1-05 cable check | Run step 4 on 1-05 in the R640. Read attribute 199 before and after. | Stays at 2,318. | 1-08 takes its place in drew-pve3. 1-11 becomes the spare. |
| 6 | 5-03 cable check | Field box, different cable. Write and read 200 GB. Read attribute 199 before and after. | Stays at 871. | Add one WD85PURZ to the Memphis order as the recorder spare, if Lot 2 passed. |
| 7 | 1-04 password | Ask Bruce Holmes if Sidon has the drive password. | Unlocks and wipes. | Leave as not used. Destroy after pickup. |
| 8 | Results to Vikram by end of Thursday, July 23 | Count of NetApps that passed steps 2, 3 and 4, plus 1-05 and 5-03. | Vikram sends lot numbers in writing before noon Friday, July 24. Luz places one Memphis order the same day. |   |
| 9 | In Drew, before August 28: the bale system's own log writes | After hours on the finished cluster, in a test VM disk: step 3's fio line at 4k and 8k, with a second fio job writing 6,000 writes a second to stand in for harvest. Then BaleTrak's own log figures. | 5 ms or better. | Put the SQL log in its own Ceph pool on the drives that tested fastest, and test again. If it still misses, the cause is not the drives. Tell Angela and BaleTrak before harvest. |
| How many NetApps passed, and what to do |   |   |   |   |
| Pass | Buy Lot 2? | Cluster | Spares | Memphis order |
| 7, 8 | Yes | As the Drives sheet. Use 2-07 in place of one that failed. | One or two on the shelf | 7 Toshiba, 5 industrial |
| 6 | Yes | As the Drives sheet, all six in use. | None for the NetApp. The node still heals itself. Look for one used. | 7 Toshiba, 5 industrial |
| 0 to 5 | No | Use the last column of the Drives sheet. | 1-11 and 1-18 | 7 Toshiba, 5 industrial, 2 Samsung PM893 |
| Terms of sale: you break it, you bought it. That is why 2-03 goes first. If a failed reformat leaves us having to take Lot 2 anyway (\$1,059.30), there is no money for the two PM893s. The cluster would then run on the eight PM883s, the S3710s and whatever NetApps passed, so stop and call Vikram … |   |   |   |   |

**Sheet: Cost**

| Cost |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue figures are inputs from the lot sheet and quote Q-48213. Everything else calculates. |   |   |   |   |   |   |   |
| Rate | Value |   |   |   |   |   |   |
| Budget, all in | 10000 |   |   |   |   |   |   |
| Yazoo Basin buyer's premium | 0.1 |   |   |   |   |   |   |
| Mississippi sales tax | 0.07 |   |   |   |   |   |   |
| Memphis freight, flat, not taxed | 85 |   |   |   |   |   |   |
| Yazoo Basin lots (tax is charged on price plus premium) |   |   |   |   |   |   |   |
| Lot | List price | Premium | Tax | Real cost | Take it? (1 = yes) | Take it if Lot 2 fails? | Useful drives |
| Lot 1: 26 server SSDs | 3400 | 340 | 261.8 | 4001.8 | 1 | 1 | 19 of 26 |
| Lot 2: 12 NetApp SSDs | 900 | 90 | 69.3 | 1059.3 | 1 | 0 | 8 of 12, if the test passes |
| Lot 3: 12 Samsung QVO 4 TB | 3900 | 390 | 300.3 | 4590.3 | 0 | 0 | 0 of 12 |
| Lot 4: 8 Seagate 16 TB | 1900 | 190 | 146.3 | 2236.3 | 0 | 0 | 0 of 8 |
| Lot 5: 16 WD hard drives | 1150 | 115 | 88.55 | 1353.55 | 1 | 1 | 14 of 16 |
| Lots we take | 5450 | 545 | 419.65 | 6414.65 |   | 5355.35 |   |
| Whole room, one price | 9900 | 990 | 762.3 | 11652.3 |   |   | Over the budget before any new drives |
| New from Memphis, quote Q-48213, good through July 31 |   |   |   |   |   |   |   |
| Item | Each | Qty | Cost before tax | Cost with tax | Qty if Lot 2 fails | Cost with tax if Lot 2 fails | What for |
| Toshiba MG07 12 TB, MG07ACA12TE | 279 | 7 | 1953 | 2089.71 | 7 | 2089.71 | Backup server: 6 in use, 1 spare |
| Industrial 480 GB, DSI-25W-480T | 212 | 5 | 1060 | 1134.2 | 5 | 1134.2 | Hot edge boxes: 4 in use, 1 spare |
| Samsung PM893 1.92 TB, MZ7L31T9HBLT-00A07 | 560 | 0 | 0 | 0 | 2 | 1198.4 | Cluster, only if Lot 2 fails |
| Freight |   |   |   | 85 |   | 85 | One order, one freight charge |
| New drives we buy |   | 12 | 3013 | 3308.91 | 14 | 4507.31 |   |
| Total |   |   |   |   |   |   |   |
|   | Recommended | If Lot 2 fails |   |   |   |   |   |
| Yazoo Basin | 6414.65 | 5355.35 |   |   |   |   |   |
| Memphis | 3308.91 | 4507.31 |   |   |   |   |   |
| All in | 9723.56 | 9862.66 |   |   |   |   |   |
| Left of the budget | 276.44 | 137.34 |   |   |   |   |   |
| Other ways to spend the money |   |   |   |   |   |   |   |
| Option | All in | Over or under budget | Does it do the jobs? |   |   |   |   |
| Recommended: Lots 1, 2, 5 plus 12 new | 9723.56 | 276.44 | Yes, if Lot 2 passes its test. |   |   |   |   |
| If Lot 2 fails: Lots 1, 5 plus 14 new | 9862.66 | 137.34 | Yes for two harvests. The cluster needs more drives before fall 2028, and the photo archive stays on FS01. |   |   |   |   |
| Whole room, nothing new | 11652.3 | -1652.3 | No. Over budget, nothing in the room can take the four hot edge boxes, and the backup server would run on 5-year-old disks. |   |   |   |   |
| Whole room plus the 12 new drives it still needs | 14961.2 | -4961.21 | Yes, but Lots 3 and 4 add nothing we can use. |   |   |   |   |
| QVOs in the cluster: Lots 3 and 5, 7 Toshiba, 9 industrial | 10160.1 | -160.12 | No. The QVO has no power-cut protection, and there is no cluster spare (all 12 in use). |   |   |   |   |
| No Lot 1: Lots 2 and 5, 6 PM893, 7 Toshiba, 9 industrial | 10224.3 | -224.32 | Nearly, but over budget, takes all six PM893 in Memphis and leaves no spare for them. |   |   |   |   |
| All-new cluster: 19 PM893 (18 in use, 1 spare), cluster alone | 11469.8 | -1469.8 | No. Over budget by itself, and only 6 are in stock. The rest are 9 to 11 weeks, after August 28. |   |   |   |   |
| If 5-03 fails its retest, one new WD Purple 8 TB (WD85PURZ, \$225 plus tax, \$240.75) on the same Memphis order still fits in the recommended budget. It does not fit if Lot 2 also fails. |   |   |   |   |   |   |   |

**Sheet: Cluster**

| Bale cluster: room and wear |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue figures are inputs. TiB is what the server reports: 1.92 TB on the label is 1.75 TiB. |   |   |   |   |   |   |   |   |
| Input | Value | Where from |   |   |   |   |   |   |
| Data on it today, TiB | 2.71 | SYS-26-014. Matches ceph osd df. |   |   |   |   |   |   |
| Photo archive from FS01, TiB | 1.68 | SYS-26-014 |   |   |   |   |   |   |
| Growth, TiB a year | 0.5 | SYS-26-014 |   |   |   |   |   |   |
| Near-full warning | 0.85 | ceph osd dump |   |   |   |   |   |   |
| Bales last season | 212000 | SYS-26-014 |   |   |   |   |   |   |
| Extra bales from this fall | 38000 | SYS-26-014 |   |   |   |   |   |   |
| Harvest writes go up by | 1.1792 | Bale count |   |   |   |   |   |   |
| Seasons to carry | 4 | Fall 2026 to fall 2029 |   |   |   |   |   |   |
| Allowance for moves, rebuilds and healing | 0.1 | My allowance |   |   |   |   |   |   |
| Write total per node through June 2030, TB | 4026.21 | Highest node, scaled, four full years |   |   |   |   |   |   |
| Drive sizes and what one node writes to each |   |   |   |   |   |   |   |   |
| Drive | Bytes | TiB | Rated writes, TB |   |   |   |   |   |
| NetApp X357A 3.84 TB | 3840396984320 | 3.4928 | 7008 | Rated writes from drive\_spec\_notes.pdf. PM883 figure used for both (PM893 is higher). |   |   |   |   |
| PM883 or PM893 1.92 TB | 1920383410176 | 1.7466 | 2733 |   |   |   |   |   |
| S3710 800 GB | 800166076416 | 0.7277 | 16900 |   |   |   |   |   |
| 870 QVO 4 TB | 4000787030016 | 3.6387 | 1440 |   |   |   |   |   |
| MX500 1 TB (today) | 1000204886016 | 0.9097 | 360 | MX500 rating is the published figure, not in the folder. No decision rests on it. |   |   |   |   |
| Can one node lose its biggest drive and heal itself without passing 85%? |   |   |   |   |   |   |   |   |
| Each node holds one full copy of everything. With three nodes and three copies, a dead drive can only be rebuilt onto the other drives in the same node, so each node needs that much empty room. Counts are drives per node. |   |   |   |   |   |   |   |   |
| Layout | NetApp 3.84 | 1.92 TB | S3710 | QVO 4 TB | Room per node, TiB | Room after losing the biggest drive | Full then, June 2030, no archive | Full then, June 2030, with archive |
| RECOMMENDED: 2 NetApp, 2 PM883, 1 S3710 | 2 | 2 | 1 | 0 | 11.2065 | 7.7137 | 0.6106 | 0.8284 |
| Same without the S3710 | 2 | 2 | 0 | 0 | 10.4788 | 6.986 | 0.6742 | 0.9147 |
| IF LOT 2 FAILS: 3 of 1.92 TB, 1 S3710 | 0 | 3 | 1 | 0 | 5.9675 | 4.2209 | 1.1159 | 1.5139 |
| after adding one 1.92 TB per node | 0 | 4 | 1 | 0 | 7.7141 | 5.9675 | 0.7893 | 1.0708 |
| after adding two 1.92 TB per node | 0 | 5 | 1 | 0 | 9.4606 | 7.7141 | 0.6106 | 0.8284 |
| New PM893 only, 6 per node | 0 | 6 | 0 | 0 | 10.4795 | 8.7329 | 0.5393 | 0.7317 |
| 4 QVO (room is fine, speed and power cuts are not) | 0 | 0 | 0 | 4 | 14.5548 | 10.9161 | 0.4315 | 0.5854 |
| Year by year, how full a node is |   |   |   |   |   |   |   |   |
| At the end of | Data, no archive, TiB | Data, with archive, TiB | Recommended, normal day, with archive | Recommended, biggest drive dead, with archive | If Lot 2 fails, normal day, no archive | If Lot 2 fails, biggest drive dead, no archive |   |   |
| Dec 2026 | 2.95 | 4.63 | 0.4132 | 0.6002 | 0.4943 | 0.6989 |   |   |
| Dec 2027 | 3.45 | 5.13 | 0.4578 | 0.665 | 0.5781 | 0.8174 |   |   |
| Dec 2028 | 3.95 | 5.63 | 0.5024 | 0.7299 | 0.6619 | 0.9358 |   |   |
| Dec 2029 | 4.45 | 6.13 | 0.547 | 0.7947 | 0.7457 | 1.0543 |   |   |
| June 2030 | 4.71 | 6.39 | 0.5702 | 0.8284 | 0.7893 | 1.1159 |   |   |
| If Lot 2 fails, room runs out after (years from July 2026) | 1.7555 |   |   |   |   |   |   |   |
| About spring 2028. So the fallback carries fall 2026 and fall 2027, and needs at least three more 1.92 TB drives (one per node) before fall 2028, or six with the archive. |   |   |   |   |   |   |   |   |
| The recommended layout is tightest at the very end: about 83% in June 2030 if a NetApp drive dies. Ceph does not fill drives perfectly evenly (today the fullest is 2 points above average), so one small drive could show the warning in the last few months. Three bays per node stay empty for more … |   |   |   |   |   |   |   |   |
| Wear through June 2030, by drive |   |   |   |   |   |   |   |   |
| Ceph shares writes out by drive size. Worst case takes the heaviest inside-the-drive rewriting we saw in Greenwood (1-06, about 4.5 times, against a normal 2). Our own MX500s have worn about as fast as their rating predicts, so I expect the normal column. 1-07 is the one to watch: read its gauge … |   |   |   |   |   |   |   |   |
| Tag and drive | Where | Life left now, % | Share of node writes | Writes by June 2030, TB | Uses up, % of rating | Life left June 2030, % | Worst case, % |   |
| 2-04  NetApp 3.84 TB | drew-pve1 | 91 | 0.3117 | 1254.88 | 17.9064 | 73.0936 | n/a |   |
| 2-12  NetApp 3.84 TB | drew-pve1 | 78 | 0.3117 | 1254.88 | 17.9064 | 60.0936 | n/a |   |
| 2-01  NetApp 3.84 TB | drew-pve2 | 88 | 0.3117 | 1254.88 | 17.9064 | 70.0936 | n/a |   |
| 2-02  NetApp 3.84 TB | drew-pve2 | 81 | 0.3117 | 1254.88 | 17.9064 | 63.0936 | n/a |   |
| 2-10  NetApp 3.84 TB | drew-pve3 | 85 | 0.3117 | 1254.88 | 17.9064 | 67.0936 | n/a |   |
| 2-08  NetApp 3.84 TB | drew-pve3 | 83 | 0.3117 | 1254.88 | 17.9064 | 65.0936 | n/a |   |
| 1-13  PM883 1.92 TB | drew-pve1 | 82 | 0.1559 | 627.499 | 22.9601 | 59.0399 | 30.3398 |   |
| 1-07  PM883 1.92 TB | drew-pve1 | 56 | 0.1559 | 627.499 | 22.9601 | 33.0399 | 4.3398 |   |
| 1-01  PM883 1.92 TB | drew-pve2 | 78 | 0.1559 | 627.499 | 22.9601 | 55.0399 | 26.3398 |   |
| 1-09  PM883 1.92 TB | drew-pve2 | 63 | 0.1559 | 627.499 | 22.9601 | 40.0399 | 11.3398 |   |
| 1-05  PM883 1.92 TB | drew-pve3 | 74 | 0.1559 | 627.499 | 22.9601 | 51.0399 | 22.3398 |   |
| 1-03  PM883 1.92 TB | drew-pve3 | 69 | 0.1559 | 627.499 | 22.9601 | 46.0399 | 17.3398 |   |
| 1-20  S3710 800 GB | drew-pve1 | 91 | 0.0649 | 261.46 | 1.5471 | 89.4529 | n/a |   |
| 1-15  S3710 800 GB | drew-pve2 | 86 | 0.0649 | 261.46 | 1.5471 | 84.4529 | n/a |   |
| 1-16  S3710 800 GB | drew-pve3 | 79 | 0.0649 | 261.46 | 1.5471 | 77.4529 | n/a |   |
| If Lot 2 fails: each 1.92 TB drive takes 29% of a node's writes, or about 10% of its life a year. 1-08 (42% left) is then in service and 1-11 (34% left) is the spare. Both are fine for the two harvests the fallback covers. |   |   |   |   |   |   |   |   |

**Sheet: Backup and vault**

| Backup server and vault disks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Need: 31 TiB stored, pool at or below 80% full, any two drives can fail. Eight 3.5-inch bays. |   |   |   |   |   |   |   |
| Input | Value |   |   |   |   |   |   |
| Backups stored by June 2030, TiB | 31 |   |   |   |   |   |   |
| Fullest the pool may get | 0.8 |   |   |   |   |   |   |
| ZFS keeps back for itself (about 1/32) | 0.0312 |   |   |   |   |   |   |
| Layouts looked at (RAIDZ2: two drives' worth goes to protection) |   |   |   |   |   |   |   |
| Layout | Drives in pool | Size, TB | Usable, TiB | Full in June 2030 | Drives to buy, with spare | Cost with tax | Verdict |
| RECOMMENDED: 6 new Toshiba MG07 12 TB | 6 | 12 | 42.2915 | 0.733 | 7 | 2089.71 | Yes. Cheapest that does the job. Rated 550 TB a year, 5-year warranty, two bays left over. |
| 5 new Seagate Exos X18 16 TB | 5 | 16 | 42.2915 | 0.733 | 6 | 2240.58 | Works, costs more. |
| 8 new WD Red Plus 8 TB | 8 | 8 | 42.2915 | 0.733 | 9 | 2301.57 | Works on size, costs more, and our yearly work may pass its 180 TB a year rating (below). |
| 8 new BarraCuda 8 TB | 8 | 8 | 42.2915 | 0.733 | 9 | 1483.02 | No. Desktop drive, 55 TB a year, 2,400 hours a year, shingled. |
| 8 Exos X16 from Lot 4 | 8 | 16 | 84.583 | 0.3665 | 8 | 2236.3 | No. Seven of eight have run about 4.8 to 5.0 years. No spare. Costs more than the new Toshibas. |
| 8 WD Red 6 TB from Lot 5 | 8 | 6 | 31.7186 | 0.9773 | 8 | 1353.55 | No. Too small at 80%, only 7 are good, and shingled drives rebuild very slowly in ZFS and can drop out. |
| Yearly work per drive in the recommended pool (estimate) |   |   |   |   |   |   |   |
| Input or result | Value | Note |   |   |   |   |   |
| One full backup, TiB | 6.4 | My assumption: about the whole cluster in June 2030 |   |   |   |   |   |
| Nightly incremental, share of a full | 0.05 | My assumption |   |   |   |   |   |
| Weekend full: written and read, TB a year | 152.466 | Writes carry half again for protection |   |   |   |   |   |
| Nightly, TB a year | 32.1057 |   |   |   |   |   |   |
| Monthly scrub, TB a year | 102.255 | Reads everything stored, including protection |   |   |   |   |   |
| Total, TB a year | 286.826 | Toshiba is rated for 550, Red Plus for 180, BarraCuda for 55 |   |   |   |   |   |
| Vault disks: five WD Red 6 TB from Lot 5, one spare, one extra |   |   |   |   |   |   |   |
| Input or result | Value | Note |   |   |   |   |   |
| Biggest export through 2030, TB | 4.7 | SYS-26-014 |   |   |   |   |   |
| Disk size, TB | 6 |   |   |   |   |   |   |
| Full when done | 0.7833 |   |   |   |   |   |   |
| Window, hours | 59 | 6 pm Friday to 5 am Monday |   |   |   |   |   |
| Speed assumed, MB/s | 90 | Half the maker's 180, to allow for the inner part of the disk and the USB dock |   |   |   |   |   |
| Wipe the whole disk first, hours | 18.5185 |   |   |   |   |   |   |
| Write the export, hours | 14.5062 |   |   |   |   |   |   |
| Both, hours | 33.0247 | Inside the window |   |   |   |   |   |
| Slowest speed that still makes it, MB/s | 50.3766 | Wipe and export together |   |   |   |   |   |
| The WD60EFAX is a shingled (SMR) drive. The maker's sheet does not say so and neither does Luz's copy; it is well known in the trade. Shingled drives cope with one long write from start to finish, which is all the vault job is. The 870 QVO cannot do this job: 4 TB is smaller than the export, and … |   |   |   |   |   |   |   |
| Prove it: run one full wipe and a 4.7 TB write in the dock on Vault disk 1 before the first bank run. |   |   |   |   |   |   |   |

**Sheet: Recorder**

| Camera recorder |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sized on November 2025 harvest rates, not June, because the press cameras sit idle in summer. |   |   |   |   |   |   |   |   |
| Cam | Where | Resolution | Codec | June 2026, Mbps | Nov 2025, Mbps | Keep, days | TB at harvest rate | TB at June rate |
| C01 | Truck scale East, plate | 5 MP | H.265 | 3 | 4.7 | 60 | 3.0456 | 1.944 |
| C02 | Truck scale East, deck | 4 MP | H.265 | 2.3 | 3.8 | 60 | 2.4624 | 1.4904 |
| C03 | Truck scale West, plate | 5 MP | H.265 | 2.9 | 4.6 | 60 | 2.9808 | 1.8792 |
| C04 | Truck scale West, deck | 4 MP | H.265 | 2.4 | 3.7 | 60 | 2.3976 | 1.5552 |
| C05 | Main gate, in | 4 MP | H.265 | 1.9 | 3.2 | 35 | 1.2096 | 0.7182 |
| C06 | Main gate, out | 4 MP | H.265 | 1.8 | 2.9 | 35 | 1.0962 | 0.6804 |
| C07 | Yard NW mast | 8 MP | H.265 | 2.8 | 4.3 | 35 | 1.6254 | 1.0584 |
| C08 | Yard NE mast | 8 MP | H.265 | 2.8 | 4.1 | 35 | 1.5498 | 1.0584 |
| C09 | Yard South mast | 8 MP | H.265 | 2.9 | 4.5 | 35 | 1.701 | 1.0962 |
| C10 | Press floor 1 | 4 MP | H.265 | 0.8 | 3.2 | 35 | 1.2096 | 0.3024 |
| C11 | Press floor 2 | 4 MP | H.265 | 0.7 | 3.2 | 35 | 1.2096 | 0.2646 |
| C12 | Press floor mezzanine | 4 MP | H.265 | 0.7 | 2.9 | 35 | 1.0962 | 0.2646 |
| C13 | Whse A north door | 2 MP | H.264 | 1.3 | 2 | 35 | 0.756 | 0.4914 |
| C14 | Whse A south door | 2 MP | H.264 | 1.2 | 1.9 | 35 | 0.7182 | 0.4536 |
| C15 | Whse B north door | 2 MP | H.265 | 0.8 | 1.4 | 35 | 0.5292 | 0.3024 |
| C16 | Whse B south door | 2 MP | H.265 | 0.7 | 1.3 | 35 | 0.4914 | 0.2646 |
| C17 | Whse C dock | 4 MP | H.265 | 1.2 | 2.3 | 35 | 0.8694 | 0.4536 |
| C18 | Whse D dock | 4 MP | H.265 | 1.2 | 2.2 | 35 | 0.8316 | 0.4536 |
| C19 | Rail spur | 4 MP | H.265 | 1 | 1.6 | 35 | 0.6048 | 0.378 |
| C20 | Fuel island | 2 MP | H.265 | 0.7 | 0.9 | 35 | 0.3402 | 0.2646 |
| C21 | Parts cage | 2 MP | H.265 | 0.4 | 0.4 | 35 | 0.1512 | 0.1512 |
| C22 | Front office | 2 MP | H.265 | 0.4 | 0.5 | 35 | 0.189 | 0.1512 |
| C23 | Sample room (goes in Aug 2026) | 4 MP | H.265 |   | 1.8 | 35 | 0.6804 | 0.6804 |
| C24 | Whse E dock (goes in Aug 2026) | 4 MP | H.265 |   | 2.3 | 35 | 0.8694 | 0.8694 |
|   | All 24 cameras |   |   | 33.9 | 63.7 |   | 28.6146 | 17.226 |
| Does it fit? (RAID 6: two drives' worth goes to protection. The recorder starts deleting at 95% full.) |   |   |   |   |   |   |   |   |
|   | Array | Drives | Size, TB | Usable, TB | Usable to 95%, TB | Needed, TB | Margin, TB | Fits? |
|   | RECOMMENDED: 6 WD Purple 8 TB | 6 | 8 | 31.84 | 30.248 | 28.6146 | 1.6334 | Yes |
|   | 5 WD Purple 8 TB | 5 | 8 | 23.88 | 22.686 | 28.6146 | -5.9286 | No |
|   | 6 WD Red 6 TB | 6 | 6 | 23.88 | 22.686 | 28.6146 | -5.9286 | No |
| 0.995 allows half a percent for the file system. Format with XFS, or ext4 with reserved space set to zero (mkfs.ext4 -m 0). Plain ext4 holds back 5% and would break the 60 and 35 days. |   |   |   |   |   |   |   |   |
| All six bays must be filled. The margin is about 6%. If the scale cameras grow with the extra trucks (18%), the need rises by about 2 TB and the margin is gone. Check the days held in November; if short, turn the three yard masts down a little. |   |   |   |   |   |   |   |   |
| Write load is about 64 Mbps in total, which is light for these drives. They will be about 6 years old by June 2030. Two can fail without losing video, and there is one spare. |   |   |   |   |   |   |   |   |

**Sheet: Edge boxes**

| Edge boxes |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cabinet air from the June 2026 log. Drive case runs 18 C hotter (measured on EB-01 and EB-06 in March). |   |   |   |   |   |   |   |   |
| Input |   | Value |   |   |   |   |   |   |
| Drive case over cabinet air, C |   | 18 |   |   |   |   |   |   |
| Limit for ordinary SSDs, C |   | 70 |   |   |   |   |   |   |
| Limit for the industrial SSD, C |   | 85 |   |   |   |   |   |   |
| Writes, GB a day |   | 24 |   |   |   |   |   |   |
| Days, Aug 28, 2026 to June 30, 2030 |   | 1402 |   |   |   |   |   |   |
| Writes by June 2030, TB |   | 33.648 |   |   |   |   |   |   |
| Box | Where | Hottest air, C | Hottest drive case, C | Hours over 70 C in June | Ordinary SSD ok? | Bad readings left out | Drive | Room under its limit, C |
| EB-01 | Dispatch office | 28.3 | 46.3 | 0 | Yes | 0 | 1-21  Intel S3510 480 GB | 23.7 |
| EB-02 | Gin receiving office | 30.4 | 48.4 | 0 | Yes | 3 | 1-26  Intel S3510 480 GB | 21.6 |
| EB-03 | Truck scale East, scale house | 29.1 | 47.1 | 0 | Yes | 0 | 1-22  Intel S3510 480 GB | 22.9 |
| EB-04 | Truck scale West, driver kiosk | 54.4 | 72.4 | 43 | No, too hot | 0 | NEW-EB1  Industrial 480 GB | 12.6 |
| EB-05 | Press floor 1 | 57 | 75 | 150 | No, too hot | 0 | NEW-EB2  Industrial 480 GB | 10 |
| EB-06 | Press floor 2 | 57.3 | 75.3 | 173 | No, too hot | 2 | NEW-EB3  Industrial 480 GB | 9.7 |
| EB-07 | Press floor, strapping line | 56.6 | 74.6 | 148 | No, too hot | 0 | NEW-EB4  Industrial 480 GB | 10.4 |
| EB-08 | Warehouse C dock office | 32.1 | 50.1 | 0 | Yes | 4 | 1-25  Intel S3510 480 GB | 19.9 |
| EB-04, the West scale kiosk, is hot too. SYS-26-014 lists only the three on the press floor, but EB-04 put its drive over 70 C for 43 hours in June. So four boxes need the industrial drive, not three. |   |   |   |   |   |   |   |   |
| Left out: 85.0 on EB-02 and EB-08, which is what this probe reads when it has just restarted, and -127.0 on EB-06, which means the probe lost contact. Both are faults, not temperatures. |   |   |   |   |   |   |   |   |
| June only. July and August may run hotter. The industrial drives have about 10 C to spare and the cool boxes about 20 C. |   |   |   |   |   |   |   |   |
| Wear |   |   |   |   |   |   |   |   |
| Tag | Drive | Life left now, % | Rated writes, TB | Job uses, % | Life left June 2030, % |   |   |   |
| 1-21 | S3510 480 GB | 77 | 275 | 12.2356 | 64.7644 |   |   |   |
| 1-26 | S3510 480 GB | 65 | 275 | 12.2356 | 52.7644 |   |   |   |
| 1-22 | S3510 480 GB | 59 | 275 | 12.2356 | 46.7644 |   |   |   |
| 1-25 | S3510 480 GB | 53 | 275 | 12.2356 | 40.7644 |   |   |   |
| New | Industrial 480 GB | 100 | 1400 | 2.4034 | 97.5966 |   |   |   |

**Sheet: SMART readings**

| SMART readings, all 74 drives |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From smart\_dump\_all\_lots.txt. Bold red is what decided against a drive. Amber looks bad but is a cable count. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Drive | Hours on counter | Hours in factory log | Write counter, raw | Bytes per count | Written, TB | Rated, TB | Writes, % of rating | Life left, drive's own figure, % | Bad spots | Errors it could not fix | Cable errors (CRC) | Health line, power-cut test, lock |
| 1-01 | Samsung PM883 | 33110 |   | 1193541662089 | 512 | 611.093 | 2733 | 0.2236 | 78 | 0 | 0 | 0 | PASSED |
| 1-02 | Samsung PM883 | 52764 |   | 4626961733896 | 512 | 2369 | 2733 | 0.8668 | 9 | 0 | 0 | 0 | PASSED |
| 1-03 | Samsung PM883 | 33127 |   | 1755594027898 | 512 | 898.864 | 2733 | 0.3289 | 69 | 0 | 0 | 0 | PASSED |
| 1-04 | Samsung PM883 | 6120 |   | 291315704615 | 512 | 149.154 | 2733 | 0.0546 | 96 | 0 | 0 | 0 | PASSED; LOCKED |
| 1-05 | Samsung PM883 | 33098 |   | 1386716311275 | 512 | 709.999 | 2733 | 0.2598 | 74 | 0 | 0 | 2318 | PASSED |
| 1-06 | Samsung PM883 | 41903 |   | 1999625889836 | 512 | 1023.81 | 2733 | 0.3746 | 16 | 0 | 0 | 0 | PASSED |
| 1-07 | Samsung PM883 | 41877 |   | 2117431423986 | 512 | 1084.12 | 2733 | 0.3967 | 56 | 0 | 0 | 0 | PASSED |
| 1-08 | Samsung PM883 | 47215 |   | 2958487959250 | 512 | 1514.75 | 2733 | 0.5542 | 42 | 0 | 0 | 0 | PASSED |
| 1-09 | Samsung PM883 | 33140 |   | 1971787550403 | 512 | 1009.56 | 2733 | 0.3694 | 63 | 0 | 0 | 0 | PASSED |
| 1-10 | Samsung PM883 | 46120 |   | 2600524138459 | 512 | 1331.47 | 2733 | 0.4872 | 52 | 61 | 14 | 0 | PASSED |
| 1-11 | Samsung PM883 | 47230 |   | 3204447335496 | 512 | 1640.68 | 2733 | 0.6003 | 34 | 0 | 0 | 0 | PASSED |
| 1-12 | Samsung PM883 | 41911 |   | 2093890984192 | 512 | 1072.07 | 2733 | 0.3923 | 13 | 0 | 0 | 0 | PASSED |
| 1-13 | Samsung PM883 | 24316 |   | 1065877875438 | 512 | 545.73 | 2733 | 0.1997 | 82 | 0 | 0 | 0 | PASSED |
| 1-14 | Samsung PM883 | 52790 |   | 4718904186686 | 512 | 2416.08 | 2733 | 0.884 | 12 | 0 | 0 | 0 | PASSED |
| 1-15 | Intel DC S3710 | 61240 |   | 62648830 | 33554432 | 2102.15 | 16900 | 0.1244 | 86 | 0 | 0 | 2 | PASSED; power-cut test pass |
| 1-16 | Intel DC S3710 | 61255 |   | 98746113 | 33554432 | 3313.37 | 16900 | 0.1961 | 79 | 0 | 0 | 0 | PASSED; power-cut test pass |
| 1-17 | Intel DC S3710 | 61248 |   | 46935133 | 33554432 | 1574.88 | 16900 | 0.0932 | 89 | 0 | 0 | 0 | FAILED; power-cut test FAIL |
| 1-18 | Intel DC S3710 | 66102 |   | 137423806 | 33554432 | 4611.18 | 16900 | 0.2729 | 67 | 0 | 0 | 0 | PASSED; power-cut test pass |
| 1-19 | Intel DC S3710 | 66087 |   | 119785145 | 33554432 | 4019.32 | 16900 | 0.2378 | 73 | 0 | 0 | 0 | FAILED; power-cut test FAIL |
| 1-20 | Intel DC S3710 | 61251 |   | 41522971 | 33554432 | 1393.28 | 16900 | 0.0824 | 91 | 0 | 0 | 2 | PASSED; power-cut test pass |
| 1-21 | Intel DC S3510 | 54410 |   | 1806953 | 33554432 | 60.6313 | 275 | 0.2205 | 77 | 0 | 0 | 2 | PASSED; power-cut test pass |
| 1-22 | Intel DC S3510 | 54402 |   | 3157292 | 33554432 | 105.941 | 275 | 0.3852 | 59 | 0 | 0 | 0 | PASSED; power-cut test pass |
| 1-23 | Intel DC S3510 | 54433 |   | 6794783 | 33554432 | 227.995 | 275 | 0.8291 | 4 | 0 | 0 | 0 | PASSED; power-cut test pass |
| 1-24 | Intel DC S3510 | 54391 |   | 1933637 | 33554432 | 64.8821 | 275 | 0.2359 | 72 | 1 | 0 | 0 | PASSED; power-cut test pass |
| 1-25 | Intel DC S3510 | 54420 |   | 3241025 | 33554432 | 108.751 | 275 | 0.3955 | 53 | 0 | 0 | 0 | PASSED; power-cut test pass |
| 1-26 | Intel DC S3510 | 54418 |   | 2738193 | 33554432 | 91.8785 | 275 | 0.3341 | 65 | 0 | 0 | 0 | PASSED; power-cut test pass |
| 2-01 | NetApp X357A | 51210 |   | 700646 | 1000000000 | 700.646 | 7008 | 0.1 | 88 | 0 | 0 |   | OK |
| 2-02 | NetApp X357A | 51233 |   | 1,244,873.83 | 1000000000 | 1244.87 | 7008 | 0.1776 | 81 | 0 | 0 |   | OK |
| 2-03 | NetApp X357A | 60877 |   | 6,432,314.49 | 1000000000 | 6432.31 | 7008 | 0.9179 | 4 | 0 | 0 |   | OK |
| 2-04 | NetApp X357A | 48122 |   | 580297 | 1000000000 | 580.297 | 7008 | 0.0828 | 91 | 0 | 0 |   | OK |
| 2-05 | NetApp X357A | 51198 |   | 1,521,770.72 | 1000000000 | 1521.77 | 7008 | 0.2171 | 76 | 0 | 0 |   | OK |
| 2-06 | NetApp X357A | 51241 |   | 1,870,449.31 | 1000000000 | 1870.45 | 7008 | 0.2669 | 69 | 97 | 1 |   | Failure Prediction Threshold Exceeded |
| 2-07 | NetApp X357A | 60892 |   | 2,172,376.13 | 1000000000 | 2172.38 | 7008 | 0.31 | 62 | 0 | 0 |   | OK |
| 2-08 | NetApp X357A | 48140 |   | 1,036,185.83 | 1000000000 | 1036.19 | 7008 | 0.1479 | 83 | 0 | 0 |   | OK |
| 2-09 | NetApp X357A | 51225 |   | 1,764,651.85 | 1000000000 | 1764.65 | 7008 | 0.2518 | 73 | 412 | 10 |   | OK |
| 2-10 | NetApp X357A | 48117 |   | 962060 | 1000000000 | 962.06 | 7008 | 0.1373 | 85 | 0 | 0 |   | OK |
| 2-11 | NetApp X357A | 60881 |   | 5,167,353.38 | 1000000000 | 5167.35 | 7008 | 0.7374 | 9 | 0 | 0 |   | OK |
| 2-12 | NetApp X357A | 51207 |   | 1,256,749.85 | 1000000000 | 1256.75 | 7008 | 0.1793 | 78 | 0 | 0 |   | OK |
| 3-01 | Samsung 870 QVO | 885 |   | 6054719333 | 512 | 3.1 | 1440 | 0.0022 | 99 | 0 | 0 | 0 | PASSED |
| 3-02 | Samsung 870 QVO | 1359 |   | 8593822690 | 512 | 4.4 | 1440 | 0.0031 | 99 | 0 | 0 | 0 | PASSED |
| 3-03 | Samsung 870 QVO | 725 |   | 5664079492 | 512 | 2.9 | 1440 | 0.002 | 99 | 0 | 0 | 0 | PASSED |
| 3-04 | Samsung 870 QVO | 1341 |   | 16992189271 | 512 | 8.7 | 1440 | 0.006 | 99 | 0 | 0 | 0 | PASSED |
| 3-05 | Samsung 870 QVO | 1333 |   | 6445404034 | 512 | 3.3 | 1440 | 0.0023 | 99 | 0 | 0 | 0 | PASSED |
| 3-06 | Samsung 870 QVO | 1348 |   | 10156323140 | 512 | 5.2 | 1440 | 0.0036 | 99 | 0 | 0 | 0 | PASSED |
| 3-07 | Samsung 870 QVO | 762 |   | 5859414460 | 512 | 3 | 1440 | 0.0021 | 99 | 0 | 0 | 0 | PASSED |
| 3-08 | Samsung 870 QVO | 1428 |   | 7421951027 | 512 | 3.8 | 1440 | 0.0026 | 99 | 0 | 0 | 0 | PASSED |
| 3-09 | Samsung 870 QVO | 697 |   | 17773476893 | 512 | 9.1 | 1440 | 0.0063 | 99 | 0 | 0 | 0 | PASSED |
| 3-10 | Samsung 870 QVO | 1471 |   | 5273483490 | 512 | 2.7 | 1440 | 0.0019 | 99 | 0 | 0 | 0 | PASSED |
| 3-11 | Samsung 870 QVO | 926 |   | 7812534507 | 512 | 4 | 1440 | 0.0028 | 99 | 0 | 0 | 0 | PASSED |
| 3-12 | Samsung 870 QVO | 662 |   | 6835955626 | 512 | 3.5 | 1440 | 0.0024 | 99 | 0 | 0 | 0 | PASSED |
| 4-01 | Seagate Exos X16 | 38 | 42816 | 1927429851265 | 512 | 986.844 |   |   |   | 0 | 2 | 0 | PASSED |
| 4-02 | Seagate Exos X16 | 41 | 43102 | 2264666926689 | 512 | 1159.51 |   |   |   | 8 | 0 | 0 | PASSED |
| 4-03 | Seagate Exos X16 | 36 | 42790 | 1980827707464 | 512 | 1014.18 |   |   |   | 16 | 0 | 0 | PASSED |
| 4-04 | Seagate Exos X16 | 57 | 57 | 402118844 | 512 | 0.2059 |   |   |   | 0 | 0 | 0 | PASSED |
| 4-05 | Seagate Exos X16 | 39 | 44218 | 1911216497060 | 512 | 978.543 |   |   |   | 16 | 2 | 0 | PASSED |
| 4-06 | Seagate Exos X16 | 40 | 42833 | 1785593798834 | 512 | 914.224 |   |   |   | 0 | 1 | 0 | PASSED |
| 4-07 | Seagate Exos X16 | 35 | 41975 | 2133475793078 | 512 | 1092.34 |   |   |   | 0 | 0 | 0 | PASSED |

… (18 more rows in the original file)

**Sheet: Disk writes**

| Disk writes on today's cluster, July 2025 to June 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| GiB written per month, all four drives in each node added up, from node\_disk\_writes\_jul25-jun26.csv. |   |   |   |   |   |   |
| Month | drew-pve1 | drew-pve2 | drew-pve3 | Harvest month? (1 = yes) | Average write wait, ms | Highest node, scaled for new bales |
| 2025-07 | 33735.7 | 33749.2 | 33670.8 | 0 | 8.3 | 33749.2 |
| 2025-08 | 33124.8 | 33198.3 | 33271.5 | 0 | 8.4 | 33271.5 |
| 2025-09 | 61380.6 | 61461.2 | 61494 | 1 | 9.3 | 72516.5 |
| 2025-10 | 139691 | 139385 | 139231 | 1 | 43.3 | 164730 |
| 2025-11 | 131268 | 131298 | 132098 | 1 | 43.8 | 155775 |
| 2025-12 | 131150 | 130766 | 131379 | 1 | 37.6 | 154928 |
| 2026-01 | 62579.7 | 62374.8 | 62419.9 | 1 | 9 | 73796.8 |
| 2026-02 | 31184.4 | 30573.8 | 30564.4 | 0 | 8.3 | 31184.4 |
| 2026-03 | 33466.6 | 30161.1 | 33417.5 | 0 | 8.2 | 33466.6 |
| 2026-04 | 32921.4 | 32928.5 | 33056.7 | 0 | 8.3 | 33056.7 |
| 2026-05 | 33231.7 | 33156.6 | 33288.1 | 0 | 8.4 | 33288.1 |
| 2026-06 | 32441.7 | 32389.6 | 32265.5 | 0 | 8.3 | 32441.7 |
| Year, GiB | 756175 | 751442 | 756156 |   |   | 852205 |
| Year, TB | 811.937 | 806.855 | 811.917 |   |   | 915.048 |
| drew-pve2 has no figures for March 9, 10 and 11 (collector was down), so its March is low. That is why the last column takes the highest node each month. |   |   |   |   |   |   |
| The drives wait 8 ms per write even when it is quiet and around 44 ms at harvest. The processors (31% busy) and network (under 2 of 25 Gb/s) had room to spare on November 12. The drives are the bottleneck. |   |   |   |   |   |   |

**Sheet: Sources**

| Sources and assumptions |   |
|---|---|
| Item | Where it comes from, or what I assumed |
| Drive health | smart\_dump\_all\_lots.txt, read for every tag. Serials match sidon\_drive\_inventory.xlsx for all 74. |
| Cluster needs, growth, seasons | system\_purposes\_SYS-26-014.docx and as\_built\_storage.txt |
| Prices | yazoo\_basin\_lot\_sheet.pdf and chickasaw\_bluff\_quote\_Q-48213.pdf. Memphis stock is not held without a purchase order. |
| Harvest months | September to January, where the write log runs above its normal level. All writes in those months are scaled by the bale count. This is on the high side, because part of it is not harvest work. |
| Four full years of writes | The job is 3.8 years but has four full harvests, so I used four years. |
| No node-loss rebuild | With three nodes there is nowhere to rebuild a whole lost node. The system keeps running on two copies until the node is back. That is how it works today. |
| 520-byte sectors and the reformat | Common practice with NetApp shelf drives. Not proved on these twelve. Nothing in the folder proves it either way. |
| Shingled drives | WD60EFAX and ST8000DM004 are known in the trade to be shingled (SMR). The spec notes do not say. |
| PM883 thickness | The spec notes do not give it. It does not matter in the servers. |
| Seagate factory log | The FARM log is kept apart from the ordinary counters. It shows 41,975 to 44,218 hours on seven of the eight. |
| Drive bays and trays | Assumed the 8 trays a node on hand fit these drives, and that drew-bk1 and drew-nvr1 have their 3.5-inch trays. |
| Costs not counted | Josiah's time, driving, and drive destruction. All the money figures are the lot sheet and the quote. |
