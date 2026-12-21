# Prepare switch and router flash staging files

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18977

> **O\*NET task:** Maintain networks by performing activities such as file addition, deletion, or backup.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the command files that back up twelve switches and routers, clear old files and load new images, with a workbook showing every file's fate. |
|:---|:---|
| Employer (invented) | Red Fork Exchanger Company, Tulsa, OK |
| To hand over | Zip of 12 device command files and an Excel workbook |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Romero <tromero@redforkexchanger.com>  
> **To:** Aaron Watkins <awatkins@redforkexchanger.com>  
> **Cc:** Keoni Greene <kgreene@redforkexchanger.com>  
> **Date:** Thursday, December 10, 2026, 11:20 AM  
> **Subject:** Command files for Tuesday's staging night (CHG-1187)
>
> Aaron,
>
> Tuesday night, December 15, is the Q4 staging night. Keoni starts at 10 PM, after second shift ends at Sapulpa. I need you to prepare the command files he will run on our 12 in-service switches and routers: back up each one, clear the old files off flash, and load the new image. The upgrades themselves are in January under a separate change.
>
> Keoni captured the flash on every device this morning and pulled a listing of the file server. Those are attached with the device list, Lars's approved images list, and the housekeeping standard. Follow the standard for what stays, what goes and what gets copied off first.
>
> Please send me two things by noon Monday:
>
> 1. A zip with one command file per device (.txt), ready for Keoni to run as is.
> 2. An Excel workbook to attach to the change. One sheet lists the files on each flash, with size, what we are doing with each, and why. Stack members are listed separately. A second sheet shows, for each flash, free space now, space cleared, size of the new image, free space after, and whether that meets the standard.
>
> I will go through the workbook before I approve the change, so I should be able to find any file you are deleting and see the reason. The contents of the system folders don't need listing beyond what Keoni captured.
>
> Attached:
> - flash_capture_TUL, _SAP and _CAT (.txt)
> - tul-files02_listing_2026-12-10.txt
> - network_device_list.xlsx
> - approved_images_2026Q4.xlsx
> - NET-STD-07_Flash_Housekeeping_rev4.docx
>
> Thanks,  
> Teresa
>
> Teresa Romero  
> IT Infrastructure Manager  
> Red Fork Exchanger Company, Tulsa, OK

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NET-STD-07\_Flash\_Housekeeping\_rev4.docx](inputs/NET-STD-07_Flash_Housekeeping_rev4.docx) · Word document, 38 KB
- [approved\_images\_2026Q4.xlsx](inputs/approved_images_2026Q4.xlsx) · Excel workbook, 6 KB
- [flash\_capture\_CAT\_2026-12-10.txt](inputs/flash_capture_CAT_2026-12-10.txt) · text, 7 KB
- [flash\_capture\_SAP\_2026-12-10.txt](inputs/flash_capture_SAP_2026-12-10.txt) · text, 12 KB
- [flash\_capture\_TUL\_2026-12-10.txt](inputs/flash_capture_TUL_2026-12-10.txt) · text, 40 KB
- [network\_device\_list.xlsx](inputs/network_device_list.xlsx) · Excel workbook, 7 KB
- [tul-files02\_listing\_2026-12-10.txt](inputs/tul-files02_listing_2026-12-10.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-1187\_command\_files\_20261215.zip](output/CHG-1187_command_files_20261215.zip) · ZIP archive, 17 KB
- [CHG-1187\_flash\_workbook.xlsx](output/CHG-1187_flash_workbook.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Teresa,
>
> The zip of 12 command files and the workbook for CHG-1187 are ready. There is no file for TUL-ACC-04 because it is retired. I checked the commands against Keoni's captures and the workbook, but nothing has been run on a live device.
>
> **Result:** All 17 flashes meet the standard after the load. The tightest is TUL-ACC-03, about 214 MB over the minimum. 121 files and one old image folder come off. In the workbook, filter the Action column on the Files sheet to see them with the reasons.
>
> **Files staying that you might expect to go**
> - **TUL-RTR-01:** the old 17.06.05 image stays because the second boot line still names it.
> - **SAP-SHP-01:** the November 18 crash file stays because TAC SR 698214377 is open.
> - **TUL-ACC-03 and SAP-RTR-01:** one packet capture on each stays. They will be 12 and 13 days old on the night.
> - **SAP-RTR-01:** the four phone load files stay because the router serves them to the Plant 2 handsets.
>
> **Images copied to the server first:** These three old images are not in the images folder, so each is copied there before it is deleted:
> - 15.2(2)E9 from TUL-SHP-01, switch 2
> - 16.12.04 from SAP-ACC-01, switch 2
> - 16.09.06 from CAT-RTR-01
>
> **For Keoni**
> - **Old packages:** on five of the 9300 and 9200L switches and stacks, `install remove inactive` lists what it will remove and asks y/n. The expected list is in each file. If it differs, he answers n and stops on that device.
> - **TUL-ACC-01:** the new image goes on switch 2, the active one. He confirms that before starting.
> - **Catoosa:** about 1.28 GB goes down that circuit and 514 MB comes back. It dropped partway through a copy on November 19, so I suggest starting there early.
>
> **Please confirm before you approve**
> 1. Are there any open TAC cases besides SAP-SHP-01? I went by the device list, which shows none. If there is one for TUL-RTR-01, TUL-ACC-01 or TUL-SHP-01, its crash files must stay, so take those copy and delete lines out.
> 2. Will Aaron be reachable Tuesday night? The files tell Keoni to call him if something doesn't match.
>
> Files are in output/:
> - CHG-1187_command_files_20261215.zip
> - CHG-1187_flash_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. Every captured file is accounted for, and the deletions, copies and space figures follow the standard. One check uses the wrong word for an older switch, which would tell Keoni to stop on a healthy device.
  - In the Tulsa shop-floor stack's command file (TUL-SHP-01), change the opening check to expect switch 1 to show as "Master", not "Active", then re-zip. (3 minutes)
- **4 minutes** (counts). The deletions, copy-offs, image checks and space figures follow the standard and match the captures. One check uses the wrong word for an older switch, so a healthy device could be skipped that night.
  - In the Tulsa shop-floor stack's command file (TUL-SHP-01), change the opening check so switch 1 must show as "Master", not "Active", then re-save the zip. (4 minutes)
- **4 minutes**. Every deletion, copy and space figure agrees with the captures and the standard. One opening check uses the wrong word for an older switch, so the operator would be told to stop on a healthy device.
  - In the command file for Tulsa shop-floor stack TUL-SHP-01, change the opening check to expect switch 1 to show as "Master", not "Active", then re-zip the files. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The command file for the Tulsa shop-floor stack TUL-SHP-01 says to stop unless switch 1 shows as "Active". This older model labels the lead switch "Master", so a healthy stack would fail the check and could halt the work that night. *(fact or figure)*

The verdict: The command files and workbook follow the housekeeping standard closely: every captured file is listed with a reason, the deletions match and the space figures are right. One opening check, on TUL-SHP-01, uses the wrong status word and could stop the technician needlessly.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every keep, delete and copy-off decision follows the standard, including the easy-to-miss exceptions, and the command files match the workbook. | Every file on every flash gets the right keep, copy or delete decision, and the command files carry it out in a safe order. | Every keep, copy-off and delete decision across all 12 devices follows the standard, including the awkward exceptions, with safe ordering and expected results beside each step. |
| What holds it back | The TUL-SHP-01 file tells Keoni to stop unless switch 1 shows "Active", but that older model shows "Master", risking a needless halt. | The TUL-SHP-01 check tells Keoni to stop unless switch 1 says "Active", but that model says "Master", so a healthy stack fails. | The Tulsa shop-floor stack check expects "Active" where that older model says "Master", so a healthy switch would trigger a needless stop. |
| Why this grade | All 12 devices are covered with safe ordering, size and checksum checks, and a clear reason for every file. The one wrong status word could cause a phone call or delay, but no damage, and is quickly fixed. | It avoids the costly traps: last-copy images, the open support case, files still in use and the unusual lead switch. One wrong label could pause one device, but it fails safely and a phone call fixes it. | The deletions, backups and space figures are right on every device, and the manager can trace each one. One wrong word could pause one switch for a phone call, but it fails safely and is quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every file is listed correctly, and the commands match the workbook and the company standard. The cover message names the wrong device as tightest on space, but the workbook is right and every device passes.
- **Nothing** (counts). Every captured file is listed, each deletion follows the standard and matches the command files, and all space figures hold. The message names the wrong tightest device, but the workbook is right and everything passes.
- **Nothing**. Every captured file is accounted for, the commands match the workbook, backups come before deletions, and every device ends with enough space. The message names the wrong tightest device, but the workbook is right and nothing changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says the tightest device after the load is TUL-ACC-03, about 214 MB over the minimum. The workbook shows SAP-SHP-01 is tightest at about 54 MB over, with three other flashes close behind. All still pass. *(fact or figure)*

The verdict: The command files and workbook are complete, match the device captures and follow the housekeeping standard, including what to copy off first and what to keep. The only error is in the cover message, which names the wrong device as having the least spare room.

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
| What it does best | Every file on all 17 flashes is handled per the standard, with checks, expected byte counts and stop points Keoni can follow line by line. | Every delete, keep and copy-off follows the standard, and the command files give the operator exact checks, sizes and stop points. | Every captured file is accounted for, and each device's commands match the workbook, with safe ordering, expected sizes and clear stop points. |
| What holds it back | The cover message names the wrong device as tightest on space; four shop-floor switch flashes have far less margin, though all still pass. | The cover message names the wrong device as tightest on space, though the workbook shows the right figures and all devices pass. | The cover message names the wrong device as tightest on space, though the workbook has the right figures and every flash passes. |
| Why this grade | The command files are safe and ready to run, and they avoid every trap in the captures. The workbook gives a reason for each deletion and its space figures are right. The only error is one harmless sentence in the message. | All twelve command files are safe to run and avoid the easy mistakes, such as deleting a fallback image or a file needed for an open support case. The workbook explains every file. The only slip is harmless. | All 503 captured files are listed correctly and the delete commands match. It catches the traps: the open support case, last copies of images, phone files and the second boot line. The one slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all three flash captures and compared every file name, size and date with the Files sheet: all 503 rows match, with none missing, extra or duplicated.
- Compared every delete command with the workbook and captures: all 12 devices agree, and every path exists on the named flash.
- Applied NET-STD-07 section 3 to each file (boot lines, EEM folder, DHCP database, TFTP phone loads, open TAC case, 30-day ages, part-copied image, ROMMON): every keep or delete decision is right.
- Checked each image due to go against the server listing: only 15.2(2)E9, lite 16.12.04 and ISR 16.09.06 are missing there, and all three are copied off before deletion.
- Checked copy-off byte counts, destination folders and backup names: all correct.
- Checked new image names, sizes and MD5s against the approved list in all 12 files: all correct.
- Checked the active switch on each stack: TUL-ACC-01 loads on switch 2, and TUL-SHP-01 loads on both members.
- Checked command order: backup, copy off, delete, install remove inactive, load, verify, then a listing of every flash. The package clean-up always runs before the new image is loaded.
- Checked the expected package removal lists against the captures: they match the old packages on each member.
- Recalculated space cleared, free after, minimum and margin for all 17 flashes: all match the Space sheet and the command files, and all meet the standard.
- Checked the message's claims (121 files and one folder, 214 MB tightest margin, 1.28 GB and 514 MB at Catoosa, capture ages, five package clean-ups): all correct.
- Viewed the first Files page and the Space page: no overlaps or cut-off content that affects use.

Inspector 2:

- Parsed all three flash captures: 503 files and folders, matched one for one to the Files sheet on name, flash, folder, size, date and kind. No differences.
- Worked out keep, delete and copy-off for every file from NET-STD-07. All workbook actions agree, including TUL-RTR-01's second boot image, SAP-RTR-01's phone loads, the eem folder, dhcpsnoop.db, the SAP-SHP-01 crash file under TAC, and the two captures under 30 days old.
- Checked every image due to go against the server's images folder. Only 15.2(2)E9, 16.12.04 lite and 16.09.06 are missing, and all three are copied there before deletion.
- Compared every delete and copy-off line in the 12 command files with the workbook. No extra, missing or misnamed file, and the server paths match.
- Checked the order of steps: backups and copy-offs come before deletes, and install remove inactive comes before the new image is loaded. No wildcards, reload or boot changes.
- Checked new image names, sizes and MD5s against the approved list. All correct.
- Checked where the image is loaded: active member only on the 9300 and 9200L stacks (switch 2 on TUL-ACC-01), and both members on the TUL-SHP-01 2960-X stack.
- Checked the Space sheet formulas and results: space cleared, free after and minimum are right on all 17 flashes, and all 17 pass. The expected figures in the command files match.
- Checked the message: 121 files and one folder, capture ages of 12 and 13 days, and the Catoosa traffic figures are right. The 'tightest' flash claim is wrong.
- Not confirmed: whether 'show switch' on the TUL-SHP-01 2960-X stack prints 'Master' where the command file says 'Active'. No capture shows that output, so it is not reported as a mistake.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Twelve command files named HOST\_20261215.txt (TUL-ACC-04 is retired and gets none). Each first copies running-config to configs/HOST/HOST\_20261215\_pre.cfg; the 9 switches/stacks also copy flash:vlan.dat to HOST\_20261215\_vlan.dat; routers have no vlan.dat. Order is backup, copy-offs, removal, load, verify /md5, dir of every flash. No boot, install add/activate or reload commands.
   - The work **agrees**
2. Nineteen files are copied off before removal. Three are images with no copy in the server images folder: cat9k\_lite\_iosxe.16.12.04.SPA.bin (SAP-ACC-01 flash-2), isr4300-universalk9.16.09.06.SPA.bin (CAT-RTR-01), c2960x-universalk9-mz.152-2.E9.bin (TUL-SHP-01 flash2), all to images/. Twelve saved .cfg files go to archive/HOST/. Four crash files go to crash/HOST/: system-report on TUL-ACC-01 flash, the core.gz on TUL-RTR-01, crashinfo\_ext\_3 and \_4 on TUL-SHP-01 flash2.
   - The work **agrees**
3. Files that look old but stay: isr4300 17.06.05 .bin on TUL-RTR-01 (second boot system line); crashinfo\_ext\_1 on SAP-SHP-01 (open TAC SR 698214377); four phone files on SAP-RTR-01 (tftp-server lines); eem/trunk-flap.tcl on TUL-CORE-01; dhcpsnoop.db on TUL-ACC-01 and TUL-ACC-02; guardshack\_cam.pcap (TUL-ACC-03, 12 days old) and sap\_voice\_1202.pcap (SAP-RTR-01, 13 days old).
   - The work **agrees**
4. The six 9300/9200L switches run in install mode: old .pkg/.conf come off with 'install remove inactive', which also takes loose .bin files, so it must run after the copy-offs and before the new image is loaded. The running-release .bin also goes there. The routers and 2960-Xs boot straight from the .bin, so their running .bin stays, including the one inside the 152-7.E7 folder on TUL-SHP-02; its 152-4.E8 folder goes with delete /recursive.
   - The work **differs, and the work is right**: Deletes loose .bin files and the old folder by name; skips install remove on TUL-ACC-03, which has no old packages.
5. New images: cat9k\_iosxe.17.12.06 (1,297,702,740 bytes) on TUL-CORE-01 and TUL-ACC-01; cat9k\_lite\_iosxe.17.12.06 (527,013,412) on the four 9200Ls; isr4300 17.12.06 (752,547,428) on three routers; c2960x 152-7.E13 (28,010,016) on three 2960-X systems. 9300/9200L stacks load on the active only (switch 2 on TUL-ACC-01); TUL-SHP-01 gets it on flash1 and flash2. The short 212,860,928-byte 17.12.06 file on CAT-ACC-01 is deleted and loaded again.
   - The work **agrees**
6. All 17 flash file systems meet the standard after the work. Estimated free bytes after = free now + removed - loaded: CAT-ACC-01 869,673,975; SAP-ACC-01 864,662,905 and 1,362,746,452 (flash-2); TUL-ACC-02 869,736,885; TUL-ACC-03 840,565,410 (each needs 627,013,412); TUL-CORE-01 8,421,733,874 and 9,765,347,333; TUL-ACC-01 8,425,699,468 (flash, switch 2), 9,808,553,300 (flash-1), 9,760,546,821 (flash-3) (each needs 1,397,702,740).
   - The work **agrees**
7. Routers and 2960-X after: TUL-RTR-01 937,695,036; SAP-RTR-01 1,552,256,582; CAT-RTR-01 1,674,335,045 (each needs 324,904,960); TUL-SHP-01 66,678,959 and 66,808,007; TUL-SHP-02 66,576,535; SAP-SHP-01 66,350,146 (each needs 12,218,573). All 9200L members, TUL-RTR-01 and TUL-SHP-01 flash2 would miss the requirement without the cleanup.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
