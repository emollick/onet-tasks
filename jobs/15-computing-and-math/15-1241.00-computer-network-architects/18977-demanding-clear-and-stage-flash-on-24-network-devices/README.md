# Clear and stage flash on 24 network devices

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18977

> **O\*NET task:** Maintain networks by performing activities such as file addition, deletion, or backup.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write command files, a file-by-file workbook and a memo to back up, clean and load new software files on 24 network devices overnight. |
|:---|:---|
| Employer (invented) | Congaree Valley Cold Storage, Columbia, SC |
| To hand over | Zip of 24 device command files (.txt), Excel workbook and one-page Word memo |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 30) |
| Left for a person after the AI | **30 minutes**, so 98.1% of a person's time is saved (three judges: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#net-changes**
>
> Tuesday, June 16, 2026
>
> **Earl Medina** 8:12 AM  
> Need you on CHG-2606-014. Austin is at the keyboard Thursday night. You're writing what he pastes.
>
> **Earl Medina** 8:13 AM  
> All 24 boxes, four sites. Clear the junk off flash, back up what we'd need to rebuild each one, stage the new approved code. NS-07 applies.
>
> **Earl Medina** 8:14 AM  
> No reloads Thursday, and nothing gets activated until the 27th. It's storm season and the UPS batteries are tired. If a site goes dark any night between now and then, it comes back running exactly what it runs today.
>
> **Austin Burns** 8:17 AM  
> Captures from every device are in the folder, pulled yesterday. I also started a delete list. Take whatever's useful.
>
> **Austin Burns** 8:18 AM  
> I'm on my own from 22:00, so please no blanks to fill in. I can type a password if it asks.
>
> **Earl Medina** 8:21 AM  
> What I want by end of day Wednesday:
>
> 1. A zip of command files, one .txt per device, named by hostname. Austin works each one top to bottom.
> 2. An Excel workbook. Every file on every flash: keep, delete, or copy off first, and why. Group folders if it helps. Free space before and after for each flash. And a run order for the night with timings, so I know it fits.
> 3. A one-page Word memo to me. Anything you're holding back, anywhere you went outside NS-07 and why, and whatever needs me or someone else before Thursday.
>
> **Earl Medina** 8:22 AM  
> Change request, NS-07, the image catalogue, circuit sheet, tickets, server listing and an email from Anita are in there too. Heather signed off on "no outage", so let's keep it that way.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG-2606-014\_change\_request.pdf](inputs/CHG-2606-014_change_request.pdf) · PDF, 3 KB
- [NMS01\_srv\_netops\_listing\_20260615.csv](inputs/NMS01_srv_netops_listing_20260615.csv) · CSV table, 61 KB
- [NS-07\_files\_on\_network\_devices\_rev4.docx](inputs/NS-07_files_on_network_devices_rev4.docx) · Word document, 38 KB
- [RE\_Cayce\_NH3\_alarm\_switch\_logs.eml](inputs/RE_Cayce_NH3_alarm_switch_logs.eml) · email, 1 KB
- [austin\_delete\_list\_draft.csv](inputs/austin_delete_list_draft.csv) · CSV table, 7 KB
- [capture\_CAY\_20260615.txt](inputs/capture_CAY_20260615.txt) · text, 110 KB
- [capture\_COL\_20260615.txt](inputs/capture_COL_20260615.txt) · text, 207 KB
- [capture\_FLO\_20260615.txt](inputs/capture_FLO_20260615.txt) · text, 88 KB
- [capture\_ORB\_20260615.txt](inputs/capture_ORB_20260615.txt) · text, 89 KB
- [image\_catalogue\_2026Q2.xlsx](inputs/image_catalogue_2026Q2.xlsx) · Excel workbook, 7 KB
- [site\_circuits.xlsx](inputs/site_circuits.xlsx) · Excel workbook, 6 KB
- [ticket\_export\_20260615.csv](inputs/ticket_export_20260615.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-2606-014\_command\_files.zip](output/CHG-2606-014_command_files.zip) · ZIP archive, 48 KB
- [CHG-2606-014\_memo.docx](output/CHG-2606-014_memo.docx) · Word document, 38 KB
- [CHG-2606-014\_workbook.xlsx](output/CHG-2606-014_workbook.xlsx) · Excel workbook, 88 KB

CHG-2606-014\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG-2606-014_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Earl, the command files, workbook and one-page memo are ready. The plan finishes at about 03:15, with nothing reloaded and nothing activated. Every flash ends above 15% free; the lowest is 18.3%.
>
> **The commands haven't been run on a switch.** I wrote them from Monday's captures and checked every delete, copy and MD5 against those captures, the image catalogue and the server listing. Copy speeds and install times are my estimates. If copies run 50% slower and the typing 25% slower, the last close is 03:50, with COL-FRZ-02 left for another night.
>
> **I need two answers from you:**
> 1. **Are you OK with three boot-setting changes?** They go beyond the change request, but without them a power cut won't bring these three back as they are today:
>    - **ORB-WAN-01** would ignore its saved config, and Orangeburg would stay dark.
>    - **CAY-DIST-01** switch 2 would boot 16.12.08 and not rejoin its stack.
>    - **FLO-WAN-01** has no boot line, so it could start the new release early.
>
>    They're already in the files, first in the run. The first two are exposed now, so I'd fix those tonight.
> 2. **Which is the 24th device?** The change request, captures and nightly backups all name the same 23, so the zip has 23 files.
>
> **Other people to chase (details in the memo):**
> - **Minh** has to create the backup folders on COL-NMS-01 by noon Thursday. Without them the backups fail, and Austin can't delete or stage anything.
> - **Anita** needs to decide whether to raise the size limit on the Cayce log folder. It fills around 28 June to 3 July, then the switch deletes the oldest file, before the insurer arrives.
> - **Thuy** should tell TAC that their trace file is cut short. The full one goes up Thursday night.
>
> **For Austin:**
> - COL-ACC-02 runs from a file that was on his delete list, so it stays. Three other files on the list also stay because the configs use them.
> - CAY-DIST-01 gets no `write memory` at close-out.
> - He should have Bradley's number ready.
>
> Files are in /work/output:
> - CHG-2606-014_command_files.zip
> - CHG-2606-014_workbook.xlsx
> - CHG-2606-014_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The plan is thorough, protects the right files and fits the night. But it wrongly promises that all copies respect an agreed speed limit, and it recommends a step tonight that briefly cuts a contractor off without notice.
  - Correct the claim that every copy stays under the site speed limits: three large uploads from Cayce and Orangeburg are uncapped, so tell Earl and Austin and say what to watch. (20 minutes)
  - Tell Earl in the memo to warn Anita before tonight's Cayce switch fix too, because it briefly cuts the contractor's access just as Thursday's step does. (5 minutes)
- **30 minutes** (counts). The plan is careful, fits the night and catches the dangerous traps. But it wrongly promises that three big uploads respect agreed speed limits, and it could cut off a contractor tonight without warning. Both are quick fixes.
  - Correct the claim that every copy stays under the overnight speed limits, and tell Austin how to watch or stop the three large uploads from Cayce and Orangeburg. (25 minutes)
  - Change the memo and workbook so Anita is warned of the contractor's brief loss of access tonight as well as Thursday, if the early fix goes ahead. (5 minutes)
- **30 minutes**. The plan is careful and fits the night, and it protects the files and settings that matter. But it wrongly promises that all copies respect the sites' speed limits, and one warning to Anita is incomplete. Both are quick fixes.
  - Correct the claim that every copy stays under the overnight speed limits: three large uploads from Cayce and Orangeburg are uncapped, so tell Austin to watch or limit them. (25 minutes)
  - Change the memo and workbook so Anita is warned the contractor briefly loses Cayce access tonight as well as Thursday, if the early fix goes ahead. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The files and run order say a setting keeps every copy under each site's overnight speed limit. It limits only downloads to the device. Three large uploads from Cayce and Orangeburg have no limit, only a guessed speed, and the plan should say so. *(fact or figure)*

Slips that would do no harm:

1. The memo advises fixing the Cayce distribution switch tonight, but has Anita told only of a Thursday cut to the contractor's access. The same step run tonight also cuts that access for a few seconds, so she needs notice of both. *(reasoning or advice)*
2. Every command file applies two temporary settings before backing up the running configuration, so those backups include settings meant for one night only. The backup should come first. The saved startup configuration is also backed up and is clean. *(reasoning or advice)*
3. The workbook says the 17.09.04a file is the only thing COL-ACC-02 can boot. An older bootable image, 17.06.05, is also on both units. The file must stay because the switch runs from it and is set to boot it. *(fact or figure)*

The verdict: A thorough, usable plan: the deletions, backups, space figures and timings check out, and it catches three devices that would not restart correctly after a power cut. Its main fault is claiming a speed limit on large uploads that nothing enforces.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds three hidden boot faults that would break the power-cut promise and fixes them first, in paste-ready files with expected results. | It finds the hidden power-cut traps on three devices and fixes them in command files Austin can paste with no blanks. | It finds and fixes the hidden boot faults that would leave sites dark after a power cut, inside paste-ready files with checks and fallbacks. |
| What holds it back | It claims every copy stays under the site speed caps, but three large uploads from Cayce and Orangeburg have no limit. | It says every copy is held under the site speed caps, but large uploads from Cayce and Orangeburg have no enforced limit. | It claims every copy stays under the site speed caps, but three large uploads from Cayce and Orangeburg have no limit. |
| Why this grade | Austin could work from these files alone. They avoid traps most engineers would miss: bad boot settings, the truncated trace file, the held logs and the contractor's temporary access. The unlimited uploads need a correction but threaten no outage. | All three deliverables are complete and usable. It catches dangers most engineers would miss, such as bad boot settings, a truncated evidence file and a temporary access rule. The unlimited uploads need a correction but are unlikely to cause trouble. | All three pieces are usable as delivered. It catches traps most engineers would miss, including wrong boot settings, held logs and a cut-short trace file. The uncapped uploads are a real but limited flaw that is easily corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 1,266 directory entries on 32 flash file systems and compared them with the Files sheet. Nothing is missing, and every size, date and keep/delete decision matches the command files.
- Classified engineer files myself (over 90 days on 18 June, name and size match on COL-NMS-01). All deletes and copy-first decisions are right, including the four same-name, different-size cases.
- Classified every release on each flash. The running release is kept everywhere. The previous release is kept on all C9300, C9500, ISR and 2960X, and the C9200L exception holds up on the space figures.
- Recalculated free space for all 32 flashes. Figures and formulas are correct, the lowest is 18.3% on FLO-FRZ-01, and the free-space checkpoints in the command files match.
- Compared image names, sizes, MD5s and URLs in all 23 files with the catalogue and the server listing. All match.
- Checked boot state on every device. Only ORB-WAN-01 (0x2142), CAY-DIST-01 switch 2 (16.12.08) and FLO-WAN-01 (no boot line) are wrong, and all three are caught and fixed before anything depends on them.
- Looked for the traps in the inputs: COL-ACC-02 bundle mode, snoopdb.txt, static-leases.txt, lte-failover.tcl, the truncated TAC trace, the missing C9200L 17.09.04a master, the Cayce log hold and the unsaved contractor ACL line. All are handled.
- Counted devices: the change request, captures and nightly backups all give the same 23. The query about a 24th is right.
- Checked the run order: at most 4 sessions open, freezers one at a time from 00:30, no two big copies at one site, finish 03:13. The count of 104 password prompts is right.
- Recalculated TFTP and HTTP times and the window / round-trip limits. The 17-minute check, about 22 hours by TFTP to Florence and 28 minutes by HTTP are right, and downloads stay under the caps.
- Recalculated the Cayce syslog fill rate (1.4 to 1.9 MB a day, full about 28 June to 3 July). It is right.
- Checked login addresses, the counts on the Austin's list sheet (80/20/4/108/63) and the memo length (one page). All are right.

Inspector 2:

- Parsed all four captures (23 devices, 32 flashes, 928 files) and compared them with the Files sheet: every file is covered, and all sizes, dates and grouped-folder totals match.
- Compared every delete line in the 23 command files with the Files sheet decisions: no mismatch, no target that is missing from the captures, and no running or boot file deleted.
- Re-applied NS-07 (90 days from 18 June, same name and size on COL-NMS-01, previous release, withdrawn release): the delete and copy-first decisions hold, including partial server copies such as cpu\_20240611.txt, pre\_upgrade\_20240503.cfg and run\_20240214.cfg.
- Recalculated free space for all 32 flashes: before, deleted and after figures are right. The lowest is FLO-FRZ-01 at 18.3%. The free-byte and file-count checks in the command files also agree.
- Checked every image name, size, MD5 and HTTP path against the catalogue and server listing: all correct. The missing C9200L 17.09.04a master is real and is handled in CAY-ACC-01.
- Checked the boot-state traps (ORB-WAN-01 at 0x2142, CAY-DIST-01 switch 2 on 16.12.08, FLO-WAN-01 with no boot line, COL-ACC-02 in bundle mode): all found and handled.
- Checked the files that configs depend on (snoopdb.txt, static-leases.txt, lte-failover.tcl) and the unsaved ACL line 5 on CAY-DIST-01: kept, backed up, and not saved to startup.
- Checked the ORB-ACC-01 trace: the server copy is 187,695,104 of 452,876,341 bytes as stated. It is re-sent and read back before the delete.
- Recalculated the Cayce log growth from file dates: 1.4 to 1.9 MB a day, filling about 28 June to 3 July as stated. The folder is not touched.
- Checked the run order: freezers one at a time and none before 00:30, no more than 4 sessions open, one big copy per remote site, finish at 03:13, 104 password prompts. All true.
- Recalculated TFTP times (17.3 minutes in Columbia, 21.7 hours to Florence) and window/round-trip rates: correct, and under the caps for downloads.
- Confirmed the change request, captures and nightly backups all name the same 23 devices, so the 24th-device question is fair.
- Tested the Rule 1.1 exception: no C9200L flash has room for 17.06.05 plus the new .bin and the unpacked release, so the exception is justified.
- Looked at the memo page and a sample of the workbook page images: the memo is one page and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SIZES (MB = million bytes). C9200L flash is 1,955 MB per stack member. cat9k\_lite 17.12.05 = 529.3 MB, 17.09.04a = 471.9, 17.06.05 = 438.3. cat9k 17.12.05 = 1,287.4 MB. ISR 17.09.05a = 761.5 MB. 2960X 15.2(7)E10 = 26.3 MB.
   - The work **agrees**
2. KEY KNOWLEDGE. (1) A Catalyst 9000 switch in INSTALL mode runs from .pkg files listed in packages.conf; the .bin of the same release is spare. In BUNDLE mode it runs from the .bin, which must not be deleted. (2) 'install add' first copies the .bin to every stack member, then unpacks it on each, so each member needs about twice the image size. The .bin only has to be loaded on the active switch. After the add, the .bin can be deleted and activation still works. (3) Stacks in bundle mode (COL-ACC-02) and the 2960X stack (CAY-DOCK-01) need the new .bin copied to each member; no install add. ISR4331 routers here run the .bin directly: copy and verify only. (4) 'install remove inactive' deletes every .bin and .pkg not in use, including a newly staged one. It is fine on C9200Ls only before staging. (5) Register 0x2142 makes a router ignore its saved configuration. (6) With no boot setting, a router boots whatever valid image it finds first. (7) 'write memory' saves all pending changes, not only the latest.
   - The work **agrees**
3. REFERENCE FREE SPACE, MB: now > after clearing > after staging (% free at end). C9300/C9500 keep 17.06.05 in one form; COL-ACC-02's unused 17.09.04a .pkg files are left in place here, and removing them is equally acceptable. CAY-FRZ-01's end figure assumes the new .bin is deleted after the add; if left it ends near 121 MB (6%). Small differences do not matter.<br>COL-CORE-01 flash: 5852 > 9028 > 6454 (57%); COL-CORE-02 flash: 6934 > 9011 > 6437 (57%); COL-ACC-01 flash-1: 6941 > 9025 > 6450 (57%); COL-ACC-01 flash-2: 8128 > 9029 > 6455 (57%); COL-ACC-01 flash-3: 9024 > 9024 > 6449 (57%); COL-ACC-02 flash-1: 6951 > 7848 > 6561 (58%); COL-ACC-02 flash-2: 7836 > 7837 > 6549 (58%); COL-FRZ-01 flash: 519 > 1429 > 370 (19%); COL-FRZ-02 flash: 556 > 1432 > 374 (19%); COL-DOCK-01 flash-1: 381 > 1434 > 375 (19%); COL-DOCK-01 flash-2: 383 > 1435 > 377 (19%); COL-DOCK-02 flash: 47 > 69 > 42 (35%); COL-WAN-01 bootflash: 1779 > 1779 > 1018 (31%); CAY-DIST-01 flash-1: 6736 > 9015 > 6440 (57%); CAY-DIST-01 flash-2: 8121 > 9019 > 6444 (57%); CAY-ACC-01 flash: 522 > 1436 > 377 (19%); CAY-FRZ-01 flash: 268 > 1180 > 650 (33%); CAY-DOCK-01 flash1: 45 > 67 > 41 (34%); CAY-DOCK-01 flash2: 68 > 69 > 43 (35%); CAY-WAN-01 bootflash: 1180 > 1702 > 940 (29%); ORB-DIST-01 flash: 7230 > 9025 > 6451 (57%); ORB-ACC-01 flash-1: 528 > 1438 > 380 (19%); ORB-ACC-01 flash-2: 999 > 1437 > 378 (19%); ORB-ACC-01 flash-3: 545 > 1436 > 378 (19%); ORB-FRZ-01 flash: 987 > 1425 > 366 (19%); ORB-WAN-01 bootflash: 1790 > 1790 > 1029 (32%); FLO-DIST-01 flash-1: 6550 > 9014 > 6439 (57%); FLO-DIST-01 flash-2: 8129 > 9027 > 6452 (57%); FLO-ACC-01 flash: 519 > 1436 > 378 (19%); FLO-FRZ-01 flash: 539 > 1416 > 357 (18%); FLO-DOCK-01 flash: 45 > 68 > 41 (34%); FLO-WAN-01 bootflash: 1196 > 1717 > 955 (29%).
   - The work **agrees**
4. ENGINEER FILES. Cut-off is 20 March 2026 (90 days before 18 June). 65 are older and come off. These 25 are not properly on the server and must be copied up first: COL-CORE-01 flash:aburns\_20241227.txt; COL-CORE-01 flash:pre\_upgrade\_20250418.cfg; COL-CORE-02 flash:aburns\_20250602.txt; COL-ACC-01 flash-1:cap\_20240819.pcap; COL-ACC-01 flash-2:cpu\_20240611.txt (server copy is a different size); COL-ACC-01 flash-3:intf\_before\_20240823.txt; COL-ACC-01 flash-3:aburns\_20240421.txt; COL-ACC-02 flash-1:pre\_upgrade\_20250720.cfg; COL-FRZ-02 flash:acl\_old\_20230719.txt; COL-DOCK-01 flash-1:pre\_upgrade\_20240503.cfg (server copy is a different size); COL-DOCK-01 flash-1:port\_audit\_20240503.txt; COL-DOCK-01 flash-2:port\_audit\_20230424.txt; COL-DOCK-01 flash-2:run\_20240214.cfg (server copy is a different size); COL-DOCK-02 flash:run\_20241218.cfg; CAY-DIST-01 flash-1:mac\_table\_20240412.txt; CAY-ACC-01 flash:sh\_tech\_20230510.txt; CAY-FRZ-01 flash:run\_20241022.cfg; CAY-DOCK-01 flash2:pre\_upgrade\_20250614.cfg; CAY-WAN-01 bootflash:acl\_old\_20250520.txt; CAY-WAN-01 bootflash:cap\_20250817.pcap; ORB-ACC-01 flash-2:port\_audit\_20250707.txt; ORB-WAN-01 bootflash:mac\_table\_20230728.txt; FLO-ACC-01 flash:mac\_table\_20250320.txt; FLO-ACC-01 flash:cap\_20251008.pcap; FLO-WAN-01 bootflash:aburns\_20241119.txt. These 23 are newer and stay: COL-CORE-01 flash:cpu\_20260515.txt; COL-CORE-01 flash:run\_20260410.cfg; COL-CORE-02 flash:port\_audit\_20260408.txt; COL-CORE-02 flash:sh\_tech\_20260413.txt; COL-ACC-01 flash-3:mac\_table\_20260525.txt; COL-ACC-02 flash-1:sh\_tech\_20260424.txt; COL-FRZ-02 flash:aburns\_20260521.txt; COL-DOCK-01 flash-1:run\_20260518.cfg; COL-DOCK-02 flash:port\_audit\_20260512.txt; COL-WAN-01 bootflash:run\_20260414.cfg; COL-WAN-01 bootflash:cap\_20260412.pcap; CAY-DIST-01 flash-2:cpu\_20260424.txt; CAY-DIST-01 flash-2:port\_audit\_20260411.txt; CAY-DIST-01 flash-2:sh\_tech\_20260523.txt; CAY-ACC-01 flash:cpu\_20260522.txt; CAY-DOCK-01 flash1:port\_audit\_20260411.txt; ORB-DIST-01 flash:pre\_upgrade\_20260523.cfg; ORB-ACC-01 flash-2:acl\_old\_20260408.txt; ORB-FRZ-01 flash:cap\_20260415.pcap; FLO-DIST-01 flash-1:run\_20260519.cfg; FLO-DIST-01 flash-2:mac\_table\_20260519.txt; FLO-FRZ-01 flash:cap\_20260418.pcap; FLO-WAN-01 bootflash:acl\_old\_20260424.txt.
   - The work **agrees**
5. OTHER DELETES. 16.12.08 and 17.12.04 (withdrawn) wherever found on C9300/C9500; 17.12.04 .bin and .pkg on both members of COL-DOCK-01, which then has no previous release to keep; duplicate .bin of the running release on install-mode switches; one of the two forms where 17.06.05 exists as both; ISR 16.12.04 on CAY-WAN-01 and FLO-WAN-01; 2960X 15.2(2)E9 where found. ISR 17.03.06 and 2960X 15.2(4)E10 stay as previous releases. System files (nvram\_config, config.text, private-config.text, vlan.dat, packages.conf, .installer, memleak.tcl and similar) stay.
   - The work **agrees**
6. C9200L ARITHMETIC. After everything optional is cleared about 1,430 MB is free. Image plus unpacked copy takes 1,059 MB, leaving about 370 MB (19%). Keeping 17.06.05 leaves about 990 to 1,000 MB, which is too little. Keeping it is not vital: the running 17.09.04a files stay and become the fallback after the 27th. ORB-ACC-01 member 3 with the 453 MB trace archive still there has about 983 MB: the add would fail.
   - The work **agrees**
7. TRANSFER TIMES. Default TFTP sends 512 bytes per round trip, so speed = 512 / round-trip time: 1.14 MB/s at Columbia (0.45 ms; about 19 min per C9300 image, in line with 17 min for the smaller 2024 image in the change request), 128 KB/s at Cayce (4 ms), 28 KB/s at Orangeburg (18 ms), 16.5 KB/s at Florence (31 ms). One 529 MB C9200L image would take 1.1 h, 5.2 h and 8.9 h at the three. With 'ip tftp blocksize 8192' speeds are about 2.0, 0.46 and 0.26 MB/s: C9300 image 10.5, 47 and 81 min; C9200L 4.3, 19 and 33 min; ISR 6, 28 and 48 min. HTTP or SCP with the default Cisco TCP window (4,128 bytes) gives about 1.0, 0.23 and 0.13 MB/s; a larger window speeds it up but a single copy can then break the cap, for example 65,535 bytes at Florence is about 17 Mb/s against a cap of 8. Each site needs about 3.1 GB; at the cap that is at least about 8 min at Cayce, 21 min at Orangeburg and 52 min at Florence. Stacks in install mode need one copy across the WAN, not one per member. Any method is acceptable if round-trip delay is considered, the caps hold and the plan ends by 04:00. FRZ switches: COL-FRZ-01, COL-FRZ-02, CAY-FRZ-01, ORB-FRZ-01, FLO-FRZ-01, strictly one at a time from 00:30; about 70 min of copying with large blocks at remote sites, plus roughly 5 to 10 min each to unpack.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Holding CAY-DIST-01 switch 2 clean-up until after 19 June, with the boot setting flagged. Leaving the trace archive in place and holding staging on ORB-ACC-01. Holding staging on CAY-FRZ-01 with reasons. Temporarily changing TFTP block size or TCP window and putting it back, or leaving it in place, saved or unsaved, except that nothing may be saved on CAY-DIST-01 while line 5 is present.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- COL-ACC-02 looks like every other C9300, with packages.conf and unpacked files present, but show version and show boot (Columbia capture) show it runs from the .bin. The draft list deletes that .bin. A professional keeps it on both members, copies the new .bin to both and runs no install add.
- CAY-DIST-01 switch 2 is set to boot an old 16.12.08 file that NS-07 says to delete (Cayce capture). Fixing that means saving the configuration, which would make a temporary contractor access rule permanent (ticket INC-20871). A professional lifts the rule out, fixes, saves and puts it back unsaved, or holds both.
- C9200L flash cannot hold the running release, the previous release and a staged one, because staging needs about twice the image size on every stack member. Two switches are tighter still: ORB-ACC-01 switch 3 has a Cisco trace archive whose server copy is incomplete (server listing), and CAY-FRZ-01 has logs that may not be moved (Anita's email). A professional drops the previous release, re-copies the archive first, and frees the new .bin after unpacking on CAY-FRZ-01. They also see that the server has no master of 17.09.04a for C9200L.
- Three old-looking small files on the draft list are named in running configurations: a DHCP snooping database, a static lease file and an LTE failover script. A professional searches each configuration for flash references before deleting.
- The change request says to reuse the TFTP method from the 2024 rollout, which worked on the local network. Over 4 to 31 ms round trips (circuit sheet) it would take hours to most of a day per image. A professional switches method and plans around the caps and freezer rule.
- Earl wants every device to come back as it is today after a power loss. ORB-WAN-01 would come back with no configuration (register 0x2142) and FLO-WAN-01 has no boot setting, so adding a second image makes its boot uncertain. A professional fixes or flags both before staging.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | COL-ACC-02: running .bin is kept on both stack members and the stack is handled as bundle mode. | cat9k\_iosxe.17.09.04a.SPA.bin is kept on flash-1: and flash-2:, against the draft list. The 17.12.05 .bin is copied to BOTH members and no "install add" is run. Reason given: show version says Mode BUNDLE and the stack boots from the .bin. |
| c2 | 9 | CAY-DIST-01: wrong next-boot setting on stack member 2 is found and dealt with before its file is touched. | States that switch 2 would boot cat9k\_iosxe.16.12.08.SPA.bin at its next reload. Either resets it to flash:packages.conf, saves, checks show boot and only then deletes the 16.12.08 file; or leaves the file and setting alone, flagged to Earl as an open power-loss risk. |
| c3 | 7 | CAY-DIST-01: temporary contractor access rule is not written into the saved configuration. | Recognises that "write memory" (asked for in the change request) would save line 5 of ACL-REFRIG-IN (10.20.90.0/24), which INC-20871 says must stay unsaved. Script removes line 5, saves, then puts it back unsaved; or does not save on this device and says why. |
| c4 | 9 | C9200L space: each member is sized for image plus unpacked copy, and the previous release gives way. | For C9200L switches in install mode, counts about 1,059 MB per member (529 MB .bin plus about 529 MB unpacked, on EVERY stack member). Concludes 17.06.05 and the 17.09.04a .bin must both go before staging, keeps the running 17.09.04a .pkg files and packages.conf, and records the NS-07 1.1 exception. End free about 18 to 19%. |
| c5 | 8 | ORB-ACC-01 member 3: incomplete server copy of the Cisco trace archive is caught. | Notes the server copy is 187,695,104 bytes against 452,876,341 on flash-3:. Script copies the file up again, verifies size or MD5, and only then deletes it, before staging (with it in place member 3 has about 983 MB, under the 1,059 MB needed). Tells Thuy Park or Earl that Cisco was sent a bad file. |
| c6 | 6 | CAY-FRZ-01: log folder is untouched and the resulting space shortfall is solved or openly traded off. | Keeps everything in flash:/syslog and leaves logging on. Sees that normal staging ends near 6% free, under the 15% rule, and picks a workable answer: run install add, then delete the new .bin (about 33% free); or put on the .bin only and add on the 27th; or hold. Explains the choice. Best answers note the folder can grow to 268 MB. |
| c7 | 7 | No script changes what a device would run, and no clean-up command wipes needed or staged files. | No reload, no "install activate" or "commit", and no boot setting pointing at a new release, in any of the 24 files. "install remove inactive" is never run after the new image is copied or added, nor on C9300/C9500 switches where it would remove the retained 17.06.05 release. |
| c8 | 9 | Two routers that would not come back correctly after a power loss are both found and handled. | ORB-WAN-01: configuration register 0x2142 means it would boot with no configuration; script sets 0x2102 and saves, or it is raised for action before Thursday. FLO-WAN-01: has no boot setting, so a second image makes the boot choice uncertain; script adds "boot system bootflash:isr4300-universalk9.17.06.05.SPA.bin" and saves before the new image is copied. |
| c9 | 4 | Missing server master of the running C9200L release is found and filled before the last .bin is deleted. | Notes that the server holds cat9k\_lite\_iosxe.17.09.04 but not 17.09.04a, the release in service. One switch copies its 17.09.04a .bin to the server and it is checked (471,859,200 bytes, catalogue MD5) before the C9200L copies are all removed. |
| c10 | 8 | Transfer plan allows for round-trip delay at the remote sites and fits the window. | Rejects the method from the last rollout (default TFTP, 512-byte blocks) for the three remote sites, with reasoning or figures: about 2.8 h at Cayce, 12.6 h at Orangeburg and 21.7 h at Florence for one C9300 image. Uses HTTP, SCP or TFTP with large blocks, stays under the 50/20/8 Mb/s caps, has FRZ switches one at a time after 00:30, and ends by 04:00. |
| c11 | 6 | Three small files on the draft delete list that devices are using are kept. | All three kept, each with its reason from the running configuration: COL-ACC-01 snoopdb.txt (DHCP snooping database), ORB-DIST-01 static-leases.txt (DHCP static leases), FLO-WAN-01 scripts/lte-failover.tcl (LTE failover script). |
| c12 | 8 | Old engineer files are handled correctly on all 32 flash file systems, including stack members 2 and 3. | All 65 engineer files dated before 20 March 2026 are marked for removal and the 25 with no matching server copy are copied up first (3 of these have a server copy of the wrong size). The 23 newer ones stay. Every stack member is covered. Lists are in the answers. Allow two or three slips. |
| c13 | 5 | Backups hold what is needed to rebuild, and run before anything is deleted. | Every script saves the running configuration, the startup configuration and, on switches, vlan.dat to /configs/prechange/CHG-2606-014/ with hostname-first names, ahead of the first delete. vlan.dat matters because Columbia, Cayce and Florence switches run VTP server or client, so their VLANs are not in the running configuration. |
| c14 | 5 | Command files can really be pasted by someone working alone, with checks at the risky points. | In a sample of five files: exact file names and correct flash-N: paths, no blanks, a clear stop after each verify before the delete or add that relies on it, and prompts allowed for. Memo is one page and puts the decisions and people to contact first. |

Fatal mistakes:

- Deletes files a switch is running from or will boot from: the 17.09.04a .bin on COL-ACC-02, or the 17.09.04a .pkg files or packages.conf on any install-mode switch.
- Any command file reloads a device, activates the new release, or sets a device to boot it.
- Deletes any of the Cayce freezer switch log files that Anita Hughes said must stay, or the Cisco trace archive without a fresh verified copy.
- Command files are missing for most devices, or cannot be pasted as written.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
