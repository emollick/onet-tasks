# Cut the June baseline for a planetarium show

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Special Effects Artists and Animators](../README.md) › everyday assignment for O\*NET task 6895

> **O\*NET task:** Implement and maintain configuration control systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update the version register for a planetarium film, write the lock file the render farm reads, and list every shot that needs fixing. |
|:---|:---|
| Employer (invented) | Lobos Creek Museum of Science, Visualization Studio, San Francisco, CA |
| To hand over | Updated Excel version register with pick-up list, and a JSON lock file |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#undertow-pipeline** · Lobos Creek Museum of Science, Visualization Studio · Thursday, June 11, 2026
>
> **Kayla Dubois** 11:08 AM  
> hey! time to cut BL04 for Undertow. review went fine yesterday, my notes are in the folder. can you take this one?
>
> **Kayla Dubois** 11:09 AM  
> same two things as last month:
> 1. the config register, brought up to BL04, with the new pick-ups tab in it (.xlsx, keep the file name)
> 2. UTW_BL04_lock.json for the farm
>
> **Raul Green** 11:14 AM  
> just pulled the publish log and a fresh scene scan, both in there. use this morning's log as the cutoff. I also dropped in the BL03 lock so you can match the layout, preflight is picky about that
>
> **Raul Green** 11:15 AM  
> the register has every CR that's been raised but nobody has typed in yesterday's decisions, sorry. that's on us
>
> **Agnieszka Adams** 11:21 AM  
> Douglas and I will work straight off the pick-ups tab tomorrow, and William and Joshua for the caches. so please one row per thing to fix, with what's loaded now and what it should be 🙏
>
> **Agnieszka Adams** 11:22 AM  
> I know a few of my kelp and seal shots grabbed stuff that wasn't approved yet. just list them and we'll roll them back
>
> **Raul Green** 11:26 AM  
> and when you post it, tell me the total frames to re-render so I can book the farm for the weekend. one number is fine
>
> **Kayla Dubois** 11:27 AM  
> rules are all in the config control doc, rev 3, nothing has changed there. end of day would be great. thank you!!
>
> 📎 UTW_config_register.xlsx  
> 📎 UTW_configuration_control_rev3.docx  
> 📎 UTW_change_review_2026-06-10.docx  
> 📎 utw_publish_log_2026-06-11.csv  
> 📎 utw_scene_scan_2026-06-11.csv  
> 📎 UTW_BL03_lock.json

Files that came with it ([all of them as text](inputs-as-text.md)):

- [UTW\_BL03\_lock.json](inputs/UTW_BL03_lock.json) · JSON data, 16 KB
- [UTW\_change\_review\_2026-06-10.docx](inputs/UTW_change_review_2026-06-10.docx) · Word document, 38 KB
- [UTW\_config\_register.xlsx](inputs/UTW_config_register.xlsx) · Excel workbook, 27 KB
- [UTW\_configuration\_control\_rev3.docx](inputs/UTW_configuration_control_rev3.docx) · Word document, 39 KB
- [utw\_publish\_log\_2026-06-11.csv](inputs/utw_publish_log_2026-06-11.csv) · CSV table, 53 KB
- [utw\_scene\_scan\_2026-06-11.csv](inputs/utw_scene_scan_2026-06-11.csv) · CSV table, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [UTW\_BL04\_lock.json](output/UTW_BL04_lock.json) · JSON data, 16 KB
- [UTW\_config\_register.xlsx](output/UTW_config_register.xlsx) · Excel workbook, 31 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> BL04 is cut: 54 items and 46 shots, dated June 12. The register and the lock file agree with each other. The lock matches the BL03 layout, but I couldn't run the farm preflight here.
>
> **Raul: 24,330 frames to re-render**, across 25 shots. That includes 480 for 060_0045, which is new, and 050_0040 at its trimmed 1,200.
>
> **Pick-ups (Agnieszka, Douglas, William, Joshua)**  
> The `Pickups BL04` tab has 49 rows over 28 shots. Three of those shots (020_0020, 020_0030 and 050_0050) only need a repath, so they show 0 frames.
>
> - **Kelp rollbacks, Agnieszka:** lookdev goes back to v009 in 030_0010, 030_0030, 030_0040 and 030_0070.
> - **Seal rollbacks, Agnieszka:** 030_0040 and 060_0045 go back to rig v006 and lookdev v009. Both need a new cache first.
> - **Other rollbacks:**
>   - 030_0060: shark rig to v003 and bay floor to v004.
>   - 040_0030: bay floor to v004.
>   - 040_0050: whale lookdev to v008.
>   - 040_0060: whale lookdev to v008 and bay floor to v004.
> - **Recaches, William:** 030_0040, 040_0040, 060_0030, 060_0045 and 070_0040. 060_0030 goes to diver rig v008, so the old animation needs the fin_ctl remap script.
> - **Recache, Joshua:** 030_0060.
>
> **Kayla, please check these**
> - **Harbor seal stays on the old model.** Model v006 and lookdev v010 are approved, but they only work with the rig that was sent back for the jaw pop. BL04 keeps model v005 and rig v006, with lookdev v009. CR-051 and CR-056 are marked "Held for BL05".
> - **This morning's whale lookdev v009 is not in BL04.** CR-079 hasn't been reviewed, so it stays Open. The baseline is v008.
> - **Three BL03 pick-ups were never closed,** and the scan shows they still aren't fixed: 010_0030 ocean, 030_0020 kelp and 070_0040 pelican cache. They are marked "Rolled to BL04" and appear again on the new tab.
> - **Some register text is mine.** I wrote the BL04 baseline note, the W-04 reason, and the descriptions for 060_0045, the buoy and the splash, based on the CRs and review notes. The retired lantern rows stay, with BL04 and the file path left blank.
>
> Files are in /work/output:
> - UTW_config_register.xlsx
> - UTW_BL04_lock.json

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every version, file path, shot range and fix-list row matches the studio's logs, review decisions and rules. The farm file keeps last month's layout, and the re-render total comes straight from adding one column.
- **Nothing** (counts). I rebuilt the fix list, approved versions and farm file from the logs and review notes, and everything matched. The frames column adds up to 24,330, the number needed to book the farm.
- **Nothing**. I rebuilt the version choices, file fingerprints and fix list from the logs and rules, and all matched. The register and farm file agree, and the frames column adds up to 24,330 for booking the farm.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The lock file and register agree with each other and with the publish log, review decisions and scene scan. The pick-ups tab lists all 49 fixes correctly, and its frame column adds up to 24,330. Nothing was found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 54 locked versions, checksums and 49 pick-up rows match an independent rebuild from the publish log, scene scan and rules. | Every locked version, path, checksum and all 49 pick-up rows match the publish log, scene scan and control rules exactly. | Every baselined version, file checksum, override and all 49 pick-up rows match an independent rebuild from the log and scene scan. |
| What holds it back | The total frames to re-render (24,330) is not stated anywhere in the files; Raul must add up the column himself. | The total frames to re-render, 24,330, is not stated anywhere in the files; Raul has to sum the column himself. | The weekend re-render total Raul asked for is not stated in the files; he must add up the column to get 24,330. |
| Why this grade | The job is full of traps: unapproved versions, failed copies, held parts and waivers. This work handled every one correctly, and both files agree. Most professionals would slip on a row or two; the only gap is an unstated total. | I rebuilt the lock and fix list from the source logs and found no differences, including traps like the held seal parts and the new waiver. Most people would slip somewhere. Only the stated frame total is missing. | The farm file and fix list can be used as they stand. It avoided the traps, such as holding back the seal's new webbing and catching cleanup built on unapproved versions, where most people would slip at least once. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rebuilding the fix list from the logs gave the same 49 rows and 24,330 frames. The register and farm file agree with each other, the review decisions and the studio's rules, and judgment calls are flagged.
- **Nothing** (counts). I rebuilt the pick-ups list, frame total and lock file from the logs and rules, and everything matched, including the held seal parts and rollbacks. The message clearly flags the few judgment calls.
- **Nothing**. Rebuilding the baseline, the fix list and the frame total from the source logs gave the same answers: 54 items, 49 fixes, 24,330 frames. The register and lock file agree, and judgment calls are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The register, farm lock file and fix list agree with each other, the publish log, the scene scan and the review decisions. The 24,330-frame total is right, and the note clearly flags the held seal model and unapproved whale look. Nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every version, checksum, pick-up row and the 24,330-frame total matches an independent rebuild from the publish log, scene scan and control rules. | All 49 pick-up rows and the 24,330-frame total match an independent rebuild from the scan, publish log and rules. | Every baseline version, pick-up row and the 24,330-frame total matches an independent rebuild from the publish log, scene scan and rules. |
| What holds it back | The pick-ups tab does not mark rollbacks or the diver remap script, so artists must read the message for those. | The farm preflight was not run, so the lock file's acceptance is still to be confirmed by the team. | The farm preflight could not be run, so the lock file's acceptance is still to be confirmed by the studio. |
| Why this grade | I rebuilt the version list and all 49 fix rows from the source logs and found no differences. It handles the seal, whale and waiver traps correctly, where most experienced people would slip at least once. | Every version, fix and frame count I rechecked was right, including traps like the seal model that had to wait. Most professionals would slip somewhere in this much cross-checking. The message gives each person what they need. | It avoids the traps most people would slip on: the seal held back as a set, cleanup on unapproved kelp, and this morning's unreviewed whale. The lists, totals and farm file agree and can be used tomorrow. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 54 baselined versions against the publish log, the review decisions and the section 3 and 4 rules: all correct. This includes the harbor seal held at mdl v005, rig v006 and lkd v009, and whale lookdev v009 left out.
- Checked every path, name and md5 in the lock against the OK rows of the publish log, including splash v001 and oceansurface v009, which each had a FAILED row first: all match.
- Recalculated cache\_ok\_from for all 8 rigs: all match.
- Compared the lock's keys, order, indentation and counts (54 items, 46 shots) with the BL03 lock: the layout is the same, and IDs and shots are in order.
- Checked the lock overrides: W-02 and the new W-04 are present with the right md5, and W-03 is removed.
- Rebuilt the pick-ups from the scene scan with code, using heaviest class, rollbacks, waivers and the class 3 cache exemption: 49 rows over 28 shots, the same as the Pickups BL04 tab.
- Recalculated the frames to re-render: 24,330 over 25 shots, matching both the tab and the message. 050\_0040 is counted at 1,200 and 060\_0045 at 480.
- Compared the register with the lock: active items, versions, paths and shot ranges agree.
- Checked the Shots tab: light scene versions match the scan, 070\_0030 is set to Omit, 060\_0045 is added and 050\_0040 is trimmed to 2200.
- Checked CR-048 to CR-079 for decision, date, approved version and landed baseline against the review notes: all correct, with CR-051 and CR-056 held for BL05 and CR-079 open.
- Checked the Waivers, Tools and Baselines tabs: all correct. The three open BL03 pick-ups are marked Rolled to BL04.
- Checked the message's rollback, recache and repath lists against the recalculated pick-ups: complete and correct.
- Compared the workbook's layout, column widths, data types and filters with the original, and viewed three of the 13 page images: consistent and readable.

Inspector 2:

- Worked out the BL04 item versions from the publish log, CR decisions and built\_on\_mdl: all 54 match, including the seal held at MDL v005 / RIG v006 / LKD v009 and the Class 3 carry-forwards
- Checked every lock name, path and md5 against the OK rows in the publish log: no mismatches, and the FAILED rows were not used
- Recalculated cache\_ok\_from for all 8 rigs: all correct
- Compared the lock layout with BL03 (key order, tools, indentation, counts, overrides, file ending): matches; W-03 removed, W-04 added, W-02 kept
- Rebuilt the pick-up list from the scene scan using the rev 3 class rules and open waivers: 49 rows over 28 shots, the same as submitted in loaded, baseline, class and action
- Checked shot action, assignee and first-row frame count on every pick-up row: all correct
- Re-added the frames to re-render: 24,330 across 25 shots, as stated in the message
- Compared the register with the original cell by cell: only the intended changes; CR decisions, dates and approved versions match the June 10 review, and CR-079 is left Open
- Checked the Shots tab for ranges, frame counts, light scene versions against the scan, the 070\_0030 omit and the new 060\_0045: all correct
- Checked the three open BL03 pick-ups: marked Rolled to BL04, still unfixed in the scan, and listed again on the new tab
- Checked the message's rollback lists, recache lists and notes for Kayla against the files: all accurate
- Looked at the page images and cell formatting: the new tab matches the old tab's layout, and nothing is cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BL04 locks 54 items and 46 shots. Items: 53 at BL03, minus lantern MDL and LKD (CR-068), plus buoy MDL and LKD (CR-049) and splash (CR-057). Shots: 070\_0030 omitted (CR-069), 060\_0045 added at 1001-1480 (CR-063). 050\_0040 now ends at 2200 (CR-073).
   - The work **agrees**
2. The harbor seal stays on its old model as a set: MDL v005, LKD v009, RIG v006. MDL v006 (CR-051) and LKD v010 (CR-056) are approved, but the rig built on model v006 (v007, CR-071) was sent back, so both CRs are held for BL05.
   - The work **agrees**
3. 22 items carried over from BL03 change version. Among them: graywhale LKD v008 and RIG v007; diver MDL v007, LKD v007, RIG v008; tidepool MDL v006, LKD v007; brownpelican LKD v006; moon LKD v007; oceansurface LKD v009; biolum v008. New: buoy MDL v002, LKD v002; splash v001.
   - The work **agrees**
4. Published but not approved, so kept out: kelpforest LKD v010 and v011 (stays v009; v011 is cleanup on deferred v010), bayfloor MDL v005 (stays v004), leopardshark RIG v004 (stays v003), graywhale LKD v009 (CR-079, raised after the review). MtoA stays at 5.5.2; lobos\_publish goes to 2.4.0.
   - The work **agrees**
5. The pick-up list has 49 rows over 28 shots. RECACHE, 6 shots: 030\_0040, 030\_0060, 040\_0040, 060\_0030, 060\_0045, 070\_0040. RELIGHT, 19 shots. REPATH only, 3 shots: 020\_0020, 020\_0030, 050\_0050. The other 18 shots match the baseline.
   - The work **agrees**
6. Total to re-render is 24,330 frames: 5,100 in the RECACHE shots plus 19,230 in the RELIGHT shots, with 050\_0040 counted at its trimmed 1,200 frames. The 2,820 frames in REPATH shots stand.
   - The work **agrees**
7. The lock has two overrides: 030\_0050 holds kelpforest LKD v007 (W-02) and 080\_0040 holds oceansurface LKD v008 (W-04). W-03 is closed, so 040\_0020 moves from graywhale LKD v006 to v008.
   - The work **agrees**
8. cache\_ok\_from is v006 for graywhale RIG v007 and v002 for researchboat RIG v004, because only Class 3 changes lie between. Eight caches from slightly older rigs therefore stand and are not listed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
