# Verify key numbers and build negative pull list

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Film and Video Editors](../README.md) › everyday assignment for O\*NET task 4056

> **O\*NET task:** Verify key numbers and time codes on materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a film scan log's key numbers and timecodes against bench readings, then build the pull list a lab will use to rescan shots for an anniversary film. |
|:---|:---|
| Employer (invented) | Allied Prairie Cooperative, Brand Studio, Des Moines, IA |
| To hand over | Excel workbook with negative pull list and log corrections |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Hundred Harvests post check-in, Tue Nov 17, 2026**  
> Allied Prairie Cooperative, Brand Studio, Des Moines  
> There: Floyd Fields, Ann Ford, Daniel Bryant, me (typed up fast, sorry!)
>
> - Picture is locked at v7. Floyd is happy, and he only asked twice about the tractor. Screening for employees is still January.
> - All the 1995-96 Super 16 in the cut is coming off the HD scans. Northgate rescans just the shots we used, in 4K, from the negative. New camera footage, Betacam and stills are not part of this.
> - Ann and Carmen finished the bench check. Lovely work. Ann says the key numbers in the scan log don't always agree with the film, mostly where somebody typed them in by hand but not only there. The film wins.
> - Floyd relinked a shot or two by hand, so glance at reels against timecode as well.
> - Cookies were good. Thank you Ann.
>
> **ACTION: Daniel, the pull list for Northgate, by Thursday noon please**
>
> Check the key numbers and timecodes in the scan log against Ann's bench check, then make the pull list for every film shot in v7. Northgate's sheet says how they want it. Sandra Ward there loads it straight in, and the cans leave with the courier Friday morning, so these are the numbers they'll run the negative to.
>
> One Excel workbook (.xlsx), two tabs:
>
> 1. **Pull list**, ready to send
> 2. **Corrections**: whatever you had to fix, with roll, scene-take, what it said and what it should say. Please do the whole log, not only the takes in the cut. Ann is loading it into the archive database afterward.
>
> Everything's in the folder: the v7 EDL, the scan log (ALE), the bench check and Northgate's sheet. The scans and the cut are both 23.976, one film frame to one video frame, so no pulldown to worry about.
>
> Thank you!!  
> Jacqueline
>
> jpark@alliedprairie.coop

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR01-CR10\_HDscan\_keycode\_log.ale](inputs/CR01-CR10_HDscan_keycode_log.ale) · ALE file, 12 KB
- [CR01-CR10\_bench\_check.xlsx](inputs/CR01-CR10_bench_check.xlsx) · Excel workbook, 11 KB
- [HundredHarvests\_PicLock\_v7.edl](inputs/HundredHarvests_PicLock_v7.edl) · EDL file, 10 KB
- [Northgate\_pull\_list\_requirements.pdf](inputs/Northgate_pull_list_requirements.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HundredHarvests\_v7\_Northgate\_PullList.xlsx](output/HundredHarvests_v7_Northgate_PullList.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> The Northgate workbook is done. The Pull list tab is ready to send, and the Corrections tab is for Ann.
>
> **Pull list: 66 pulls, 8,338 frames, 208+18 ft**
> - It covers every film shot in v7. I checked each one against the finished sheet, including the frames under dissolves.
> - **Cans:** nine go to Northgate. Nothing from CR09 is in the cut, so can APC-96-0302 can stay home.
> - **Short handles:** pulls 1 and 3 have short heads (15 and 9 frames), and pull 24 has a short tail (16 frames). The take or roll starts or stops there. The rest have the full 24 at each end.
> - **Combined pulls:** 5, 35 and 42 each join separate uses of the same take, under Northgate's 80-frame rule.
>
> **Corrections: 17 of the 101 takes in the log, plus one in the EDL**
> - **CR07, all 11 takes:** the barcode key numbers run 3 frames high. Ann's notes say she ran this roll twice and got the same reads, so I used hers.
> - **CR04, 14-1:** this take comes after the splice and is on different stock. The log carried on with the KQ numbers, but the film is KM 26 5188.
> - **Typed-in key numbers:** 5B-1 (CR02), 16B-2 (CR05), 29A-2 (CR08) and 32B-1 (CR09) were wrong.
> - **CR06, 21-1:** the start timecode was 10 seconds early. The key number was right.
> - **EDL event 073 (28A-2):** the reel says CR03, but the timecode and clip name are CR08. This looks like one of Floyd's hand relinks.
>
> **Still to do:** I corrected event 073 in the pull list only. Please have the reel changed to CR08 in the project before the 4K scans are conformed, or that shot may not relink.
>
> **My calls**
> - On CR04 I listed the KQ shots before the KM ones. That is the order they are wound, so the roll still goes through once.
> - On the three speed-change shots (pulls 12, 22 and 45), I counted the actual film frames, not their length in the cut.
> - In the Corrections tab, key numbers stay in the log's own format so Ann can match them. The EDL fix is the last row, so she should leave that one out of the archive load.
>
> The file is `output/HundredHarvests_v7_Northgate_PullList.xlsx`.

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

- **Nothing**. I rebuilt the list from the source files: all 66 pulls, their film numbers, timecodes and totals match exactly. Every log error and the one mislabelled reel are listed, and the layout follows the lab's sheet.
- **Nothing** (counts). I rebuilt the list from the source files. All 66 pulls, their film numbers, timecodes and totals match, every log error is caught, and the layout follows the scanning lab's sheet. It can go out as is.
- **Nothing**. I recalculated all 66 pulls from the source files, and every key number, timecode, length and total matched. Every log error and the one wrong reel in the edit list were caught and corrected. It follows Northgate's sheet.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The pull list is ready to send: all 66 pulls, their timecodes, key numbers, lengths and totals match the cut, the bench check and the lab's rules. The corrections tab catches every error in the scan log and the one mislabelled reel.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 66 pulls match an independent recalculation of timecode, key numbers and frame counts, including the dissolves, combined pulls and short handles. | All 66 pulls carry correct key numbers, timecodes, handles and combined shots, matching my independent rebuild from the bench check and edit list. | All 66 pulls carry correct key numbers, timecodes, handles and totals, and every one of the 17 scan log errors was caught. |
| What holds it back | No cover note draws attention to the mislabelled reel or the whole-roll CR07 error; readers must find them in the tabs. | The edit-list reel fix sits in the same table as the scan-log fixes Ann will load, though it is clearly labelled. | The wide pull list prints in very small type, and repeated per-take wording makes the one roll-wide fault slightly slower to spot. |
| Why this grade | The lab will run irreplaceable negative to these numbers, and every one checks out. It caught all the log errors, including subtle three-frame and splice mistakes many professionals would miss, and followed the lab's rules exactly. | Every number the lab will run the negative to checks out. It caught all the log errors, including a subtle three-frame offset and a wrong film stock, plus a mislabelled reel. Most professionals would miss something. | I recalculated every row against the bench check and found no errors. It catches the subtle three-frame offset, the splice and the wrong reel, where most professionals would slip somewhere. The lab can load it as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 66 pulls and all 101 log entries from the source files, and every number matched. The sheet follows the scanning lab's rules and the corrections are complete, so it can be sent now.
- **Nothing** (counts). I recalculated every shot from the original files and all 66 rows, key numbers and totals matched. Every log error is in the corrections tab, and the layout follows the lab's sheet, so it can be sent today.
- **Nothing**. I rebuilt the list from the source files: all 66 pulls, their numbers and the totals match. All 17 log errors and the wrong reel are caught. It follows the lab's format and can go out now.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The pull list is ready to send: all 66 pulls, their film numbers, timecodes, lengths and totals match the cut and the bench check. The corrections tab catches all 17 log errors and the one mislabelled reel. Nothing is wrong with it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every pull's key numbers, timecodes, handles and totals match an independent rebuild from the cut list, scan log and bench check. | Every key number and timecode matches the bench check, including the three-frame error across roll CR07 and the stock change after the splice. | Every key number, timecode and frame count matches the bench check, including the subtle three-frame error across a whole roll. |
| What holds it back | The edit-list reel fix sits in the same Corrections table Ann will load, with only the message telling her to skip it. | The wrong-reel fix sits in the same table as the log corrections, so Ann must leave that row out when loading the archive. | The edit-list fix sits in the same table Ann will load into the archive, so she must remember to leave it out. |
| Why this grade | The lab can run the negative straight from this list. It catches all 17 log errors, including subtle three-frame and wrong-stock ones, plus the mislabelled reel. Most professionals would slip somewhere in this much frame counting. | I recalculated all 66 pulls and all 101 log entries and found no errors. It catches every planted trap, follows the lab's rules and can be sent as is. Most professionals would miss something. | I recalculated all 66 pulls and 101 log entries and found no errors. It catches every trap, follows the lab's rules, and can be sent as is. Most professionals would slip somewhere in this much frame counting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every take's first-frame timecode and key number from the bench check and compared all 101 log takes: the same 17 errors as the Corrections tab, with the same corrected values; none missed, none extra
- Checked log durations, take-to-take continuity, shoot dates and roll-end counters against the bench check: the only fault is the 21-1 start timecode, which is listed
- Parsed the v7 EDL on its own, including dissolve tails, M2 speed changes, and reel against clip name and timecode: only event 073 has the wrong reel, and it is listed
- Rebuilt the pull list under Northgate's rules (24-frame handles, stops at takes and splices, under-80-frame combining, inclusive outs, roll and key order): 66 pulls, and every cell in pull, can, roll, scene-take, TC, key, frames, footage and event columns matches
- Short handles: 15 frames at the head of pull 1, 9 at the head of pull 3, 16 at the tail of pull 24; all are noted and no others exist
- Combined pulls 5, 35 and 42 are right; the split pairs (9-2 and 25-2) lie 568 and 346 frames apart, so they are rightly separate
- Speed-change shots 023, 033 and 062: source counts of 158, 44 and 42 frames, and the notes, are right
- Totals: 8,338 frames = 208+18 ft; the total formulas are right
- Message claims (nine cans, no CR09 in the cut, 17 of 101 takes, CR04 winding order) agree with the files
- Page images: all three pages are readable, with nothing cut off

Inspector 2:

- Compared all 101 takes in the scan log with the bench check (start TC against counter, key number, duration, roll end). Exactly 17 takes are wrong, and they are the same 17 with the same corrected values as in the Corrections tab.
- Rebuilt the pull list from the EDL, corrected log and Northgate rules. All 66 rows match on can, roll, take, TC in/out, key in/out, frames, footage and events.
- Dissolves: outgoing frames were added for events 005, 025, 061, 083, 084 and 085, and they match the frame counts in the list and notes.
- Speed changes (events 023, 033, 062): film frame counts of 158, 44 and 42 are correct.
- Combining rule: only 2A-2, 17-1 and 21A-2 fall under the 80-frame gap. The 9-2 and 25-2 pairs are correctly left separate.
- Short handles: only pulls 1 (15 frames), 3 (9) and 24 (16) are short, as noted in the list and message.
- Reel against timecode: the only mismatch in the EDL is event 073 (CR03 should be CR08). It is corrected and reported.
- Totals recalculated: 66 pulls, 8,338 frames, 208+18 ft. The formulas and their saved values agree.
- Corrections tab: bench-read text, key source, original log values and affected pull numbers all match the source files and the pull list.
- Order: rolls run in sequence and each roll runs in winding order, with CR04 KQ before KM across the splice.
- Message claims checked: nine cans, CR09 not used, 17 of 101 takes, and the CR07 double read are all true.
- Page images and workbook structure: two tabs, all text readable, nothing hidden or cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order totals: 69 film events of 86 become 66 pulls, 8338 frames, 208+18 ft+fr (CR09 not used). Follows from 24-frame handles, inclusive outs, dissolve tails and combining pulls under 80 frames apart.
   - The work **agrees**
2. Log corrections: 17 of 101 takes. CR02 5B-1 KK 14 3907 5762+04 to KK 14 3907 5726+04; CR04 14-1 KQ 31 0668 7987+06 to KM 26 5188 2095+02; CR05 16B-2 KL 03 7735 4630+08 to KL 08 7735 4630+08; CR06 21-1 start TC 06:02:28:18 to 06:02:38:18 (KN start is right; duration and previous out confirm); CR08 29A-2 KQ 31 0842 4249+06 to KQ 31 0842 4250+06; CR09 32B-1 KL 31 0857 8256+14 to KQ 31 0857 8256+14. All 11 takes on CR07 read 3 frames high in the log; subtract 3.
   - The work **agrees**
3. EDL event 73 is labelled reel CR03 but timecode hour 08 and clip 28A-2 belong to CR08. Pull 57, CR08 28A-2: 08:01:39:22-08:01:44:03, KQ 31 0842 3990+19 to KQ 31 0842 3996+00, 102 frames, events [73]
   - The work **agrees**
4. Combined pulls: Pull 5, CR01 2A-2: 01:04:51:09-01:04:59:09, KK 14 3892 3456+00 to KK 14 3892 3465+12, 193 frames, events [10, 18]; Pull 35, CR05 17-1: 05:03:55:16-05:04:07:11, KL 08 7735 4685+07 to KL 08 7735 4699+10, 284 frames, events [49, 51]; Pull 42, CR06 21A-2: 06:04:29:06-06:04:39:07, KK 14 4016 2583+11 to KK 14 4016 2595+12, 242 frames, events [58, 60]. 9-2 and 25-2 are each used twice but stay as two pulls (568 and 346 frames apart).
   - The work **agrees**
5. Short handles: pull 1 1-2 head 15 / tail 24; pull 3 1B-2 head 9 / tail 24; pull 24 11A-1 head 24 / tail 16. All others have 24/24.
   - The work **agrees**
6. Outgoing film shots in dissolves need the dissolve length added to the tail before handles: event 4 (9-1) +24, event 24 (6B-2) +24, event 60 (21A-2) +24, event 82 (36-1) +36, event 83 (36B-1) +36, event 84 (25-2) +48. Example: Pull 15, CR03 9-1: 03:00:56:09-03:01:03:04, KM 26 5140 1354+17 to KM 26 5140 1363+00, 164 frames, events [4]
   - The work **agrees**
7. Speed changes use the source frames in the EDL: 6A-1 at 200% uses 158 frames (206 with handles), 10A-2 at 50% uses 44 (92), 22A-1 at 50% uses 42 (90).
   - The work **agrees**
8. Corrected keys on affected rolls: Pull 10, CR02 5B-1: 02:03:12:04-02:03:18:02, KK 14 3907 5749+05 to KK 14 3907 5756+07, 143 frames, events [21]; Pull 29, CR04 14-1: 04:03:56:13-04:04:01:14, KM 26 5188 2116+09 to KM 26 5188 2122+10, 122 frames, events [42]; Pull 34, CR05 16B-2: 05:03:17:09-05:03:21:15, KL 08 7735 4639+08 to KL 08 7735 4644+10, 103 frames, events [48]; Pull 41, CR06 21-1: 06:02:45:15-06:02:51:05, KK 14 4016 2459+04 to KK 14 4016 2465+18, 135 frames, events [57]; Pull 46, CR07 24-1: 07:00:31:10-07:00:36:17, KK 14 4133 6428+12 to KK 14 4133 6434+19, 128 frames, events [64]; Pull 60, CR08 29A-2: 08:05:37:13-08:05:42:13, KQ 31 0842 4276+02 to KQ 31 0842 4282+02, 121 frames, events [76]
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
