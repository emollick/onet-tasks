# Decide which surplus drives fit which systems

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14677

> **O\*NET task:** Investigate system component suitability for specified purposes, and make recommendations regarding component use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Judge 74 second-hand storage drives against five company systems, then recommend which lots to buy, what goes where and what to buy new. |
|:---|:---|
| Employer (invented) | Quiver River Compress & Warehouse Co., Drew, MS |
| To hand over | Word memo of up to three pages and an Excel workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 17, 22, 24) |
| Left for a person after the AI | **65 minutes**, so 95.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 50 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Systems engineering  
> **From:** Vikram Bennett, IT and Systems Manager, Quiver River Compress & Warehouse Co., Drew, Mississippi  
> **cc:** Reggie Delgado, Luz Howard  
> **Date:** Tuesday, July 14, 2026  
> **Re:** Sidon's drives. What can we use, and for what?
>
> Writing this between two meetings, sorry.
>
> Sidon Grain in Greenwood is closing, and Yazoo Basin has first call for us on 74 drives from their computer room. Josiah spent last week over there with our spare R640, tagging them and running SMART and some benchmarks. We have five places that need storage before harvest: the bale cluster, the backup server, the camera recorder, the eight edge boxes and the vault disks. Angela and Priya wrote up what each one has to do.
>
> I need to know which of these drives are fit for which of those jobs, which are fit for nothing, and what we still have to buy new from Memphis. Reggie likes the whole room at \$9,900. I had the 4 TB Samsungs pencilled in for the cluster, four to a node, since they are nearly new and the fastest thing Josiah tested. Tell us if you'd do it differently.
>
> We have \$10,000, all in. There isn't more this year without Reggie going to the board.
>
> Send me two things by 8 am Monday, July 20:
>
> 1. **A memo to Reggie, Word (.docx), three pages at most.** Which lots to take, what to buy new, what goes where, what it costs, and why. He signs the check and he is not a computer person. If any of it rests on something we haven't proved yet, say so, and say what we do if it doesn't work out.
> 2. **A workbook, Excel (.xlsx).** All 74 drives by tag, with where each one goes (system and node or box), or spare, or not used, and a few words on why. Josiah will pull drives straight off this list. Put your numbers behind the sizing, wear and cost in there too, so I can check them.
>
> Yazoo Basin needs our lot numbers by noon Friday the 24th. Josiah is free all that week.
>
> Everything is in the folder. I'm in Jackson until Monday and won't be answering.
>
> Vikram  
> vbennett@quiverrivercompress.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [as\_built\_storage.txt](inputs/as_built_storage.txt) · text, 6 KB
- [cabinet\_temps\_june2026.csv](inputs/cabinet_temps_june2026.csv) · CSV table, 208 KB
- [camera\_list.xlsx](inputs/camera_list.xlsx) · Excel workbook, 6 KB
- [chickasaw\_bluff\_quote\_Q-48213.pdf](inputs/chickasaw_bluff_quote_Q-48213.pdf) · PDF, 3 KB
- [drive\_spec\_notes.pdf](inputs/drive_spec_notes.pdf) · PDF, 4 KB
- [node\_disk\_writes\_jul25-jun26.csv](inputs/node_disk_writes_jul25-jun26.csv) · CSV table, 61 KB
- [sidon\_drive\_inventory.xlsx](inputs/sidon_drive_inventory.xlsx) · Excel workbook, 9 KB
- [smart\_dump\_all\_lots.txt](inputs/smart_dump_all_lots.txt) · text, 241 KB
- [ssd\_bench\_notes.txt](inputs/ssd_bench_notes.txt) · text, 4 KB
- [system\_purposes\_SYS-26-014.docx](inputs/system_purposes_SYS-26-014.docx) · Word document, 38 KB
- [yazoo\_basin\_lot\_sheet.pdf](inputs/yazoo_basin_lot_sheet.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Delgado\_Sidon\_drives.docx](output/Memo_Delgado_Sidon_drives.docx) · Word document, 39 KB
- [Sidon\_drive\_plan.xlsx](output/Sidon_drive_plan.xlsx) · Excel workbook, 63 KB

Memo\_Delgado\_Sidon\_drives.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Delgado_Sidon_drives.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Delgado_Sidon_drives.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Vikram,
>
> I've done the memo to Reggie (two pages) and the workbook. We should **take Lots 1, 2 and 5, leave 3 and 4, and buy 12 new drives from Memphis.** That comes to \$9,723.56 all in, \$276.44 under budget. The whole room at \$9,900 is really \$11,652.30 with premium and tax, and we would still need the Memphis drives.
>
> **I would not put the Samsungs in the cluster.** Josiah's test didn't wait for each write to be safely stored, but the bale system does. The QVO sheet lists no power-cut protection, and at 4 TB it's too small for a vault export. Each node gets two NetApps, two PM883s and one S3710 instead.
>
> **The tags that differ from Josiah's list:**
> - **Lot 2:** these drives aren't dead. They are in NetApp's own 520-byte format, and eight of the twelve look healthy.
> - **Lot 4:** seven of the eight have run close to five years, and their hour counters were reset.
> - **1-04** is locked with a password. **1-05** and **5-03** have cable errors, not bad drives.
> - **EB-04**, the West scale kiosk, is too hot for an ordinary drive, so four boxes need the industrial ones.
>
> **Not proved yet:**
> - **The Lot 2 reformat:** Josiah needs to start today, beginning with 2-03, a worn-out drive. The steps are on the "Tests July 20-23" sheet.
> - **If fewer than six NetApps pass:** leave Lot 2 and buy two PM893s, for \$9,862.66. That covers two harvests. The cluster then needs more drives before fall 2028, and the photo archive stays on FS01.
> - **The 5 ms log write:** nobody has measured it on these drives. Josiah tests it on the drives this week and on the finished cluster before August 28.
>
> **Where it's tight:**
> - **Cluster:** if a NetApp dies in June 2030, that node reaches about 83% full, against the 85% warning.
> - **Camera recorder:** it has about 6% to spare.
>
> **Needed this week:**
> - **Today:** Reggie's approval. The memo asks for the full \$10,000, because a replacement recorder spare could add \$240.75.
> - **Friday before noon:** your lot numbers to Yazoo Basin in writing, and Luz's Memphis order the same day. Memphis doesn't hold stock without one.
>
> The memo is marked from "Systems engineering, for Vikram Bennett"; change that if you want it under your own name.
>
> Files are in output/:
> - Memo_Delgado_Sidon_drives.docx
> - Sidon_drive_plan.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The lots, costs, drive choices and fallback hold up against the source files, and the unproven parts are stated openly. The remaining inconsistencies affect unlikely cases, and the test table already shows when no spare is left.
- **Nothing** (the middle answer). The choice of lots, costs and drive-by-drive list hold up against the files. Unproven points are tested before any money is owed, with a costed fallback. The remaining slips concern spares and wear margins and wouldn't change the purchase.
- **Nothing**. The buying advice, costs and drive-by-drive list are sound, within budget, and honest about what is untested, with a workable second plan. The slips affect unlikely cases or side notes and would not change what anyone does.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Set the pass mark at seven of eight everywhere, so six means leaving Lot 2 and using the fallback, and state that number in Reggie's memo and the cover message. (15 minutes)
  - Recheck wear using the two replaced drives' faster rate, correct the workbook's reasoning and pass check, and tell Reggie drive 1-07 may wear out early and what happens then. (35 minutes)
- **65 minutes** (counts)
  - Set seven good drives as the minimum for buying Lot 2, correct the test table and covering message to match, and tell Reggie that six means the backup plan. (20 minutes)
  - Recheck wear using the two replaced drives, correct the workbook's reasoning and summary, recheck the backup plan, and tell Reggie drive 1-07 may need replacing before 2030. (45 minutes)
- **65 minutes**
  - Settle on one pass mark, seven of eight drives, correct the test table and covering message, and tell Reggie in the memo what happens if only six pass. (20 minutes)
  - Recheck wear using the two replaced drives, correct the workbook's claim and summary, and tell Reggie drive 1-07 could be nearly worn out by 2030, with a replacement plan. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The pass mark for buying Lot 2 is given two ways: the summary needs 7 of 8 drives, the test table buys with 6. With six there is no spare, which breaks the company's own rule, and the memo never tells Reggie. *(reasoning or advice)*
2. The workbook plans on normal wear because today's server drives wore 'about as fast as their rating predicts'. The two replaced drives wore roughly two and three times faster. The memo says wear is fine, without mentioning the weaker case for drive 1-07. *(reasoning or advice)*

Slips that would do no harm:

1. If drive 1-05 fails its retest, Josiah is told to use 1-08 instead. In the backup plan without Lot 2, 1-08 is already in that server, so the last spare must go in and none is left. The workbook does not say so. *(reasoning or advice)*
2. The Cost sheet says 19 of the 26 drives in Lot 1 are useful. The plan itself uses 17: 13 in service and 4 spares. *(fact or figure)*

The verdict: A strong plan: it picks the right lots, sorts all 74 drives correctly, stays under \$10,000 and gives a costed fallback. Its weak spots are two different pass marks for Lot 2, an undisclosed missing spare, and an overconfident reason for expecting normal wear.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches the hidden traps in the drive data and turns them into a costed, within-budget plan with a tested fallback. | It reads the raw drive records correctly, overturns several wrong labels, and gives a costed plan under budget with a tested fallback. | It catches nearly every trap in the files, including reformattable NetApps, reset hour counters and the hot kiosk, and builds a costed plan within budget. |
| What holds it back | The pass mark for buying Lot 2 is seven drives in one place and six in another, and the wear risk on drive 1-07 is understated. | The pass mark for buying Lot 2 is seven drives in one place and six in another, and the wear risk is played down. | The pass mark for buying Lot 2 is seven drives in one place and six in another, and Reggie isn't told six leaves no spare. |
| Why this grade | It overturns the manager's risky idea with sound reasons, spots reset counters, locked and misjudged drives, and stays within budget. Josiah can pull drives from the list. The inconsistent pass mark needs one quick clarification. | It picks the right lots, rejects the tempting but unsuitable drives, places all 74 by tag and stays in budget. The unclear pass mark and optimistic wear note need a quick fix but don't change the decision. | It gives a clear, affordable buying plan, a tag-by-tag list Josiah can use, tests and a costed fallback. The spare-drive inconsistency and optimistic wear note need a quick fix, but most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The near-full check is marked 'Pass' on the node average of 82.8%. Ceph's near-full warning goes by the fullest single drive. With today's spread between drives, the fullest one would be at about 85% after a NetApp failure in June 2030, so this is borderline and not a clear pass. A note on the Cluster sheet admits a small drive could show the warning, but the summary and the memo do not.
  - Dropped: 82.8% per node meets the node-level requirement. Cluster A45 states the uneven-fill caveat, and the message flags 83% against 85% as tight.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Lot costs, premium, tax, freight and both totals (\$9,723.56 and \$9,862.66) recalculated from the lot sheet and quote: correct. The alternatives on the Cost sheet that I recalculated also came out right
- All 74 tags, serials and sizes compared with the inventory: match
- SMART dump parsed for all 74 drives: worn, failing, locked, cable-error and reset-counter calls are right. The life-left figures match
- Cluster writes summed from the CSV (812 TB a year on the busiest node, 915 TB scaled for new bales) and wear through June 2030: correct
- Cluster room after losing the biggest drive: the 82.8% node average is correct. Applying today's drive-to-drive spread puts the fullest drive at about 85.1%
- Recorder need at November rates (28.61 TB against 30.25 TB usable): correct
- Edge box temperatures with the 85.0 and -127 probe faults removed: correct. EB-04 really is over 70 C for 43 hours
- Backup pool 73.3% full and vault wipe-and-write 33 hours: correct
- Drive counts (30 in service, 9 spare, 15 not used, 20 not bought): correct. The Cost sheet's hand-typed Lot 1 count does not agree
- Go/no-go rule for Lot 2 compared across the memo, message, Read first and Tests sheets: not consistent
- Fallback layout traced tag by tag: works, except for the 1-05 substitution
- Memo is two pages and all page images are readable

Inspector 2:

- Cost: premium, 7% tax and freight recalculated for every lot, both plans and all alternatives. \$9,723.56, \$9,862.66 and \$11,652.30 are all right.
- All 74 tags and serials checked against the inventory and SMART dump. They match, and the In service / Spare / Not used calls agree with the SMART data (1-04 locked, 1-06 and 1-12 worn, 1-10, 5-05, 5-12, 2-06 and 2-09 failing, 1-17 and 1-19 failed capacitor test).
- Lot 4 FARM hours: seven of the eight show 41,975 to 44,218 hours, and 4-04 is genuine. Right.
- Cluster room: 6.39 TiB on 7.71 TiB after losing a NetApp is 82.8%. Fallback runs out in about spring 2028. Right.
- Node writes summed by month from the CSV and scaled by 250/212: 915 TB a year for the highest node. Right.
- Our MX500 wear gauges compared with the logged writes since each swap: this does not support the workbook's statement about wear.
- Backup pool: RAIDZ2 of six 12 TB gives 42.3 TiB, 73% full at 31 TiB. Right.
- Camera need: 28.61 TB at November rates against 30.25 TB usable to 95%. Right.
- Cabinet temperatures: probe faults (85.0 and -127.0) correctly left out. EB-04 peaks at 54.4 C air, 72.4 C case, 43 hours over 70 C. Right.
- Vault job: 33 hours at 90 MB/s in a 59-hour window. Right.
- By system sheet compared with Drives sheet: assignments agree.
- Memo is two pages, readable, and its figures match the workbook. Workbook pages rendered with no cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLUSTER. Need 2.71+1.68+4x0.50 = 6.39 TiB per node. Each node needs 7.52 TiB left after losing its largest drive. Sound drives: NetApp 8 (2-01, 02, 04, 05, 07, 08, 10, 12); PM883 8 (1-01, 03, 05, 07, 08, 09, 11, 13); S3710 4 (1-15, 16, 18, 20); S3510 5 (1-21, 22, 24, 25, 26); Purple 7 (5-01, 02, 03, 04, 06, 07, 08); Red 7 (5-09, 10, 11, 13, 14, 15, 16). Reference build: every node gets 2 NetApp + 2 PM883 + 1 S3710. That is 11.21 TiB, 57% full normally; 7.71 TiB and 83% full after a NetApp drive dies. It leaves spares of 2 NetApp, 2 PM883 and 1 S3710. Other mixes that pass the check in c3 with a spare of each model are equally good. Drive 1-11 is 66% worn: using it, or holding it as a spare, are both fine. Rejecting it is cautious but not an error. WHY THE REJECTS. 1-02 is 91% worn and 1-14 is 88%. 1-06 (84%) and 1-12 (87%) have written only about 37 to 40% of their rating, but the flash itself is nearly worn out because it wrote over four times what the host sent; attribute 177 is the one to trust. 1-10 has 61 reallocated blocks and 14 uncorrectable errors. 1-04 is password locked. 1-17 and 1-19 fail the capacitor test. 1-23 is 96% worn. 2-03 is 96% worn and 2-11 is 91%. 2-06 predicts failure. 2-09 has 412 defects and 7 failed writes. 5-05 has 312 reallocated and 48 pending sectors. 5-12 failed its self-test. Intel write counters are in units of 32 MiB. WRITES. Logs give about 810 TB a year per node (about 547 in season, 265 out). With season writes up 18% for four seasons, about 3,570 TB per node from August 28, 2026 to June 30, 2030. The present MX500s have about 15% life left, or roughly 40 harvest days each, so leaving them in is not an option. RECORDER. 28.6 TB at harvest rates; 6 x 8 TB RAID 6 = 32 TB, 30.4 TB at 95%. Six Reds would give only 24 TB. BACKUP. 31 TiB / 0.80 = 38.75 TiB. 6 x 12 TB RAIDZ2 = 43.7 TiB, 71% full. EDGE. Peak cabinet air, leaving out probe errors: EB-01 28, EB-02 30, EB-03 29, EB-04 54, EB-05 57, EB-06 57, EB-07 57, EB-08 32 C. Add 18 C. S3510s at 24 GB a day write about 34 TB by 2030, which even the 47% worn one can take. VAULT. Five Reds plus two spares. COST. Lots 1, 2, 5: 3,400+900+1,150 = 5,450; x1.10 = 5,995; x1.07 = 6,414.65. New: 7 x 279 + 5 x 212 = 3,013; x1.07 = 3,223.91; +85 = 3,308.91. Total 9,723.56, leaving 276.44. With 16 TB drives (6 bought) about 9,874; with 8 TB Red Plus (9 bought) about 9,935. Whole room: 9,900 x1.10 x1.07 = 11,652.30. Leaving out Lot 1 would need eight new PM893s when six are in stock, and leaving out Lot 5 pushes the total past \$11,000, so 1+2+5 is the only set that meets everything. FALLBACK WITHOUT LOT 2 (saves 1,059.30). Full 2030 build needs 5 PM-class + 1 S3710 per node, so 8 new PM893s with a spare; only 6 are in stock and the total would be about 13,460. Staged: leave the archive on FS01. Need is then about 3.2 TiB in the first year; 3 PM-class + 1 S3710 per node holds 3.59 TiB with a drive out. That takes 9 PM-class drives; 8 are in hand, so buy 2 PM893 (one in use, one spare): total about 9,863. Keeping the archive move needs 4 PM-class + 1 S3710 per node (5.07 TiB), so at least 4 new PM893s, about 11,060 without a PM-class spare. If only some NetApp drives fail to reformat, rerun the same check with the number that work. GOOD PRACTICE, not scored: erase Sidon's data and do a full write and read test on every drive before use; use the same mix in each node; change one node at a time.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The fastest, newest drives are wrong for the job. The 870 QVO passes on capacity, wear, SMART and Josiah's benchmark (ssd\_bench\_notes.txt). What rules it out is missing power-loss protection (drive\_spec\_notes.pdf), joined with the cluster's history on similar MX500 drives (as\_built\_storage.txt) and knowledge of how synchronous writes behave.
- The drives marked DEAD are the most useful in the room. The SMART dump and kernel log show healthy SAS drives with 520-byte sectors. An expert knows they can be reformatted to 512 bytes, and uses the inspection days (lot sheet, term 5) to prove it before committing. Without them the cluster cannot be built in stock or in budget.
- Three-node Ceph heals inside the node. The requirement (purposes document), the host-level rule and 85% ratio (as-built notes) and the drive sizes combine into a check that the usual 'raw divided by three' sum misses, especially with large drives mixed in.
- Hours were reset on seven of the eight Exos drives. SMART hours and Seagate FARM hours disagree by about 42,000 hours in the same dump. The seller's sheet repeats the false figure.
- The WD60EFAX is a shingled drive, which no file says. It is wrong for both arrays but right for single vault disks written straight through. The cheap BarraCuda on the Memphis quote is shingled too.
- Heat at the edge boxes. The 18 C rise (as-built notes), the hourly log and the 70 C limit (spec notes) combine to rule out every Greenwood drive in four boxes, one of which the requirements do not call hot. Readings of 85.0 and -127 are standard DS18B20 probe error codes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Rejects the 4 TB Samsung 870 QVO drives (Lot 3) for the cluster, for the right reason | Says no to Lot 3 for the cluster because the QVO has no power-loss protection (no capacitors), so every committed database or Ceph write must wait for the flash itself. That makes log writes slow in season and puts committed receipts at risk in a power cut. Also makes at least one of these two links: (a) the cluster's present slow drives (Crucial MX500, 37 to 94 ms commit times) are the same class of drive, so the QVO would repeat the problem; (b) Josiah's benchmark used deep queues, no sync or fsync, and a short 4 GB test inside the fast cache, so it does not measure what the database does. |
| c2 | 9 | Recognises the 'dead' NetApp drives (Lot 2) are usable after reformatting from 520-byte to 512-byte sectors | Says the 12 NetApp drives are not dead. They use 520-byte sectors, which Linux and Windows will not mount, and can be low-level formatted to 512 bytes (for example with sg\_format --format --size=512). Counts on them only for the cluster, as they are SAS and will not work in the recorder, edge boxes or SATA dock. Says to prove the reformat during the July 20-23 inspection, before the noon July 24 deadline. |
| c3 | 12 | Each cluster node still holds 6.4 TiB under 85% full after its largest drive fails | Need is 2.71 + 1.68 + 4 x 0.50 = about 6.4 TiB on EVERY node (6.3 also fine). With three nodes and three copies, a dead drive's data heals onto the other drives in the same node. So for each node: (total TiB minus largest drive) x 0.85 must be at least 6.4, meaning at least about 7.5 TiB left. Drive sizes: NetApp 3.49, PM883/PM893 1.75, S3710 0.73 TiB. Nodes that pass: 2 NetApp + 2 PM883 + 1 S3710 (7.71 left); 3 NetApp + 1 PM883 (8.73); 3 NetApp + 1 S3710 (7.71); 5 PM883 + 1 S3710 (7.71); 6 PM883 (8.73). All three nodes must pass, 8 bays or fewer each, using only sound drives. |
| c4 | 6 | Works out cluster write load to June 2030 from the node logs, and compares it with remaining drive life | About 810 TB a year per node today, and about 3,600 TB per node over the four seasons with the 18% more bales (accept 3,300 to 4,300 TB). Uses the figures as already per node, not multiplied by three. Splits by drive size: in a 2 NetApp + 2 PM883 + 1 S3710 node, about 1,110 TB per NetApp (16% of rating) and about 560 TB per PM883 (20% of rating). Concludes sound drives with about a quarter or more of life left will last. |
| c5 | 8 | The unfit drives in Lots 1, 2 and 5 are all kept out of service, by tag | None of these 15 is placed in service or named as a spare. Worn out: 1-02, 1-06, 1-12, 1-14, 1-23, 2-03, 2-11. Media errors or predicted failure: 1-10, 2-06, 2-09, 5-05, 5-12. Failed power-loss capacitor: 1-17, 1-19. Password-locked: 1-04 (fine to say 'use only if it can be unlocked'). At most one miss for full points. |
| c6 | 4 | Keeps drives 1-05 and 5-03, whose logged errors come from cabling, not the drive | Both 1-05 (2,318 CRC errors) and 5-03 (871 CRC errors) are treated as usable, in service or spare, with the reason that CRC errors count bad transfers over a cable or backplane, and every other reading is clean. |
| c7 | 7 | Finds the Seagate 16 TB drives (Lot 4) are heavily used with wiped hour counters, and declines the lot | Says the normal SMART counter reads 35 to 42 hours on seven of the eight, but Seagate's own FARM log shows about 42,000 to 44,000 hours, close to five years running, so the counters were reset and 'like new, under 60 hours' is false. Only 4-04 (57 hours in both) is truly new. Declines Lot 4 for the only on-site backup copy. |
| c8 | 7 | Keeps the WD Red 6 TB drives out of both arrays but uses them as vault disks | Recognises WD60EFAX as a shingled (SMR) drive, unsuitable for the ZFS backup pool or the recorder's RAID because rebuilds and sustained rewriting slow badly and drives can drop out. Uses five as the single vault disks, where one long straight write suits them: 4.7 TB fits on 6 TB and takes roughly 10 to 20 hours of the 59 available. At least one spare. |
| c9 | 8 | Identifies exactly four edge boxes too hot for any Greenwood drive, and buys wide-temperature drives for them | EB-04, EB-05, EB-06 and EB-07. Cabinet air peaks at about 54 to 57 C in June, plus 18 C at the drive, gives about 72 to 75 C, over the 70 C limit. EB-04, the West scale kiosk, is included though the requirements name only the press floor. The 85.0 readings on EB-02 and EB-08 (and -127 on EB-06) are treated as probe error codes. New industrial SSDs (quote line 3) go in the four hot boxes; power-loss-protected SATA drives, such as the sound Intel S3510s, go in EB-01, 02, 03 and 08. |
| c10 | 5 | Sizes the camera recorder at harvest rates and fills it with six sound WD Purple drives | Need is about 28.6 TB (accept 28 to 29.5): November rates, both new cameras, 60 days for the four scale cameras and 35 for the rest. Six 8 TB Purples in RAID 6 give 32 TB, or 30.4 TB at the recorder's 95% limit. Uses six of 5-01, 02, 03, 04, 06, 07, 08, with the seventh as spare. |
| c11 | 5 | Backup pool uses new conventional (CMR) drives, survives two failures and stays under 80% at 31 TiB | Needs at least 38.75 TiB (42.6 TB) usable after two-drive parity. Good answers: six Toshiba 12 TB in RAIDZ2 (43.7 TiB, 71% full), five Exos X18 16 TB, or eight WD Red Plus 8 TB, plus one spare. Does not use the BarraCuda ST8000DM004, which is a shingled desktop drive. |
| c12 | 7 | Recommends Lots 1, 2 and 5 only, with a correct all-in total under \$10,000 | Takes Lots 1, 2 and 5 (\$5,450; \$6,414.65 with 10% premium and then 7% tax). New purchases with 7% tax and \$85 freight: \$3,308.91 for seven 12 TB drives and five industrial SSDs. Total about \$9,724. Other sound new-drive choices land between about \$9,000 and \$10,000. Shows Reggie that the whole room really costs \$11,652.30 before anything new is bought. |
| c13 | 7 | Gives a workable fallback if the NetApp drives will not reformat, with numbers | Drops Lot 2 before the deadline and says what gives. It shows that the remaining sound PM883s and S3710s cannot meet the 2030 need alone, and that Memphis has only six 1.92 TB drives now. Offers a costed, staged plan that still replaces the worn MX500s before harvest. Best: leave the photo archive on FS01, run 3 PM883/PM893 + 1 S3710 per node this season, buy one or two PM893s now (about \$9,860 with two), and add more later. Asking the board for a stated extra sum is also fine. |
| c14 | 5 | Reggie can decide from the memo, and Josiah can pull drives from the workbook, without asking anyone | The memo opens with the decision, total and Friday July 24 deadline, in plain words, within three pages. It answers the whole-room and 4 TB Samsung ideas directly and politely. The workbook lists all 74 tags, each with one exact destination (node or box), spare or not used, plus a reason. Memo and workbook agree on every count and dollar figure. |

Fatal mistakes:

- Recommends running the bale cluster on the Samsung 870 QVO drives (Lot 3).
- Recommends drives that cannot work where they are placed, such as NetApp SAS drives in the edge boxes or camera recorder, as a main part of the plan.
- Gives no drive-by-drive list, so nobody could pull drives from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
