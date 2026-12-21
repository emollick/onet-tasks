# Write the monthly mating review query script

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17720

> **O\*NET task:** Write computer programs or scripts to be used in querying databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable Python script that queries a dairy genetics lab database for carriers, at-risk breedings and untested females, and run it for November. |
|:---|:---|
| Employer (invented) | Deerfield Ridge Genetics Cooperative, Utica, NY |
| To hand over | Python script and the Excel workbook it produces |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Bowman <kbowman@deerfieldridgegenetics.com>  
> **To:** Oscar Hughes <ohughes@deerfieldridgegenetics.com>  
> **Cc:** Astrid Grant <agrant@deerfieldridgegenetics.com>  
> **Date:** Monday, November 16, 2026, 8:52 AM  
> **Subject:** Script for Astrid's monthly mating review
>
> Morning Oscar!
>
> Hope the weekend was good and you didn't get as much lake snow as we did.
>
> Could you write Astrid a script for the monthly mating review? Linh has been building those lists by hand, one herd at a time, bless her, and with nine herds in the program it's just not sustainable. Astrid wrote up what she needs (carriers, at-risk services, females that still need a sample) in mating_review_notes.docx. Linh's October workbook for H121 is there too so you can see the layout. October is for format only, things have moved since.
>
> Python please, since that's what Dennis has on the reporting box: 3.11 with pandas and openpyxl, nothing else. He'll run it from the command line on the third Monday of each month, so it should take the snapshot path, an as-of date, an output folder, and optionally one or more herd codes for when a rep only wants their own. No herd code means all the enrolled herds. One Excel workbook out per run, three tabs. Oh, and open the snapshot read-only! Other jobs use that file.
>
> What I need back:
>
> - the script (.py), with a usage note at the top so Dennis can run it without asking you
> - the November workbook it produces (.xlsx), all enrolled herds, as of today, named mating_review_2026-11-16.xlsx
> - in your reply, whatever bull codes it couldn't match, so Linh can get those loaded
>
> Last night's snapshot is lims_snapshot_20261116.db and Dennis's data dictionary is the PDF.
>
> Thursday would be great. The reps want to get out to the herds Monday and Tuesday, before everybody disappears for Thanksgiving.
>
> Thanks so much!  
> Kathryn
>
> Kathryn Bowman  
> Data Manager, Deerfield Ridge Genetics Cooperative  
> Utica, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [lims\_snapshot\_20261116.db](inputs/lims_snapshot_20261116.db) · SQLite database, 2.0 MB
- [lims\_snapshot\_data\_dictionary.pdf](inputs/lims_snapshot_data_dictionary.pdf) · PDF, 9 KB
- [mating\_review\_2026-10-19\_H121.xlsx](inputs/mating_review_2026-10-19_H121.xlsx) · Excel workbook, 9 KB
- [mating\_review\_notes.docx](inputs/mating_review_notes.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [mating\_review.py](output/mating_review.py) · Python code, 22 KB
- [mating\_review\_2026-11-16.xlsx](output/mating_review_2026-11-16.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The script and the November workbook are ready. I ran it on Python 3.11 against last night's snapshot, which it opens read-only. A separate rebuild of all three tabs from the database matched it row for row.
>
> **Bull codes it couldn't match (for Linh)**
>
> These are from all services in the 120-day window, in the nine enrolled herds:
>
> | Code | Services | Herds |
> |---|---|---|
> | 083HO12092 | 1 | H119 |
> | 083JE04079 | 5 (1 as embryo sire) | H112, H137 |
> | 583JE04079 | 1 | H112 |
> | 097HO12965 | 4 | H103, H107, H119 |
> | 597HO12965 | 2 | H108, H137 |
>
> The two JE04079 codes look like one bull's conventional and sexed codes, and so do the two HO12965 codes. If so, that's three bulls to load, but Linh should confirm.
>
> **One to settle before the reps go out:** H119 tag 3386 carries HH3, and her latest service (October 11) was to 097HO12965. She isn't on the At-risk tab because we have no results for that bull. If Linh loads him and his published results this week, rerun on the next snapshot.
>
> **November workbook**
>
> | Tab | Rows | Breakdown |
> |---|---|---|
> | Carriers | 218 | All Carrier, none Affected |
> | At-risk services | 16 | 11 pregnant, 5 not confirmed |
> | Needs sample | 104 | 73 never sampled, 12 in lab, 11 ID hold, 8 resample |
>
> **For Astrid**
> - **Angus bulls:** 15 carrier females were last bred to one of three Angus bulls with no published results. They aren't on the At-risk tab, but the script lists them on screen.
> - **Preg checks:** only checks dated after the service count toward it.
>
> **For Dennis**
> - The usage note is at the top of the script. It needs only openpyxl, not pandas.
> - If he runs it for specific herds, the codes are added to the file name, as in Linh's October file.
> - A herd code that is mistyped or not enrolled stops the run with a message.
> - I tested switching on HH7 in a copy of the database, and it needed no script change.
>
> **Enrollment changes coming up**
> - H144 joins December 1, so it will appear in the December run.
> - H121's enrollment ends December 31, so it will drop out in January. If they're renewing, the end date needs updating before then.
>
> Files are in output/:
> - mating_review.py
> - mating_review_2026-11-16.xlsx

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

- **Nothing**. The script runs as asked and reproduces the workbook exactly. A separate recalculation from the database gave the same animals on all three lists. It also prints the unmatched bull codes Linh needs to load.
- **Nothing** (counts). The script runs cleanly and recreates the workbook exactly. A separate recalculation from the database matched the animals on all three lists. Instructions are clear, and it prints the unmatched bull codes for Linh.
- **Nothing**. The script runs as asked and reproduces the workbook exactly. Separate checks of all three lists against the database gave the same counts, and the same 16 at-risk breedings. Running it prints the unmatched bull codes for Linh.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The script runs as asked and opens the database read-only. Its workbook matches an independent rebuild: 218 carrier rows, 16 at-risk services and 104 females needing samples. It also prints all five unmatched bull codes. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every selection rule in Astrid's notes is applied correctly, including the reversed CVM marker, dropped stud-code zeros, re-enrolled herds and no-call fallback. | It applies every selection rule correctly, including flipped CVM strands, no-call fallback and dropped zeros, and its workbook reproduces exactly from the script. | It applies every one of Astrid's rules correctly, including the reversed CVM marker, dropped leading zeros and repeat runs, and the workbook reproduces exactly. |
| What holds it back | The unmatched bull codes appear only when the script is run; no written reply listing them for Linh is in the folder. | The unmatched bull codes appear only when the script is run; no cover reply listing them for Linh is in the folder. | The unmatched bull codes appear only in the script's screen output; no written reply listing them for Linh is among the files. |
| Why this grade | The script runs cleanly and reproduces the workbook exactly. It handles the data traps many people would miss, and also flags services it could not check. Dennis can run it from the usage note alone. | The script runs first time, follows all of Astrid's rules, matches the October layout and opens the database read-only. It also flags matings it could not check, which many professionals would miss. | The script runs first time, leaves the database untouched and rebuilds the same workbook. It avoids traps many would hit, has clear instructions for Dennis, and flags matings it could not check. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs cleanly, opens the database read-only, follows Astrid's written rules and reproduces the delivered workbook exactly. Layout matches October's, and the unmatched bull codes are listed clearly for Linh.
- **Nothing** (counts). The script runs, opens the database read-only and reproduces the delivered workbook exactly. It follows Astrid's written rules, uses the October column layout, and the unmatched bull codes are in the message as asked.
- **Nothing**. The script runs as requested, follows Astrid's written rules, and reproduces the November workbook exactly. The layout matches October's, and the unmatched bull codes are listed clearly for Linh.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The script runs as asked, leaves the database untouched, and reproduces the November workbook exactly. An independent rebuild matched its carriers, at-risk breedings, sample list and unmatched bull codes. The covering message is accurate and raises useful follow-ups; no mistakes were found.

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
| What it does best | It gets every awkward data rule right, including flipped CVM strands, dropped leading zeros and no-call fallback, and the workbook reproduces exactly when rerun. | It gets every tricky genotype, enrollment and breeding rule right, and the script reproduces the delivered workbook exactly from the snapshot. | Applies every one of Astrid's selection rules correctly, including the opposite-strand marker, dropped zeros and no-call fallback, and reports the services it could not check. |
| What holds it back | Carrier cows bred to bulls with no results appear only on screen and in the message, so reps holding the workbook won't see them. | Angus and other unchecked services show only on screen, so reps using just the workbook would not see them. | Carrier cows bred to bulls with no published results appear only on screen, so reps holding the workbook will not see them. |
| Why this grade | The script runs cleanly, follows every rule in the notes and recreates the delivered workbook exactly. The reply lists the missing bull codes and flags one cow to settle before visits, plus upcoming enrollment changes most people would miss. | The script runs cleanly, follows all of Astrid's rules and lists the unmatched bulls. It also flags one cow at possible risk and upcoming enrollment changes, which many professionals would miss. No mistake that matters was found. | The script reran cleanly and reproduced the workbook exactly. It handles the data traps many would miss, matches the October layout, lists the unmatched bulls, and flags one risky cow and upcoming enrollment changes before the herd visits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all three tabs independently from the snapshot using the notes' rules: Carriers 218, At-risk 16 and Needs sample 104 rows all match the workbook row for row, in the same order
- Reran the submitted script: it reproduces the handed-in workbook exactly, and the snapshot checksum is unchanged
- Enrolled MATE herds on 2026-11-16: the nine herds are correct (H126, H133, H141, H144 and H146 are excluded; H108's rejoin and H121's future end date are handled)
- Unmatched bull codes: my own pull gives the same five codes, service counts, herds and one ET use as the message
- Message figures: 11 pregnant / 5 not confirmed, 73/12/11/8 sample reasons, 15 carrier females bred to three Angus bulls, and H119 tag 3386 all check out
- Headings, column order, widths, formats, freeze panes and filters match the October H121 workbook
- Switched on HH7 with a marker and calls in a copy of the database: it appeared in the output with no script change
- Single-herd, lower-case and multi-herd runs, and paths with spaces, all work
- Unknown herd, unenrolled herd, bad date, missing file and non-database file each give a clear error and exit code 2
- Ran under Python 3.11 with openpyxl for H121: works
- As-of 2026-12-21: H144 is included, as the message says
- Viewed page images of the Carriers and At-risk tabs: readable, no cut-off values

Inspector 2:

- Rebuilt all three tabs with my own code from the snapshot and the notes: Carriers 218, At-risk services 16 and Needs sample 104 rows match the workbook cell for cell, including sort order
- Enrollment on 2026-11-16 gives nine herds (H103, H107, H108, H112, H114, H119, H121, H130, H137); H126 (ended 2026-09-30), H144 (starts 2026-12-01) and the GENO-only herds are correctly left out
- Unmatched bull codes: my list has the same five codes, service counts, herds and one embryo-sire use as the message
- H119 tag 3386: carries HH3, latest service 2026-10-11 to 097HO12965, bull not on file, as the message says
- Angus claim: 15 distinct carrier females, three Angus bulls, none with rows in sire\_condition; correct
- Message breakdowns (11 pregnant / 5 not confirmed; 73 never sampled / 12 in lab / 11 ID hold / 8 resample; no Affected) all match
- Ran the script under Python 3.11 and 3.13: it works and reproduces the submitted workbook; the snapshot checksum is unchanged after the runs
- Ran selected herds (h121 H130), an unknown herd, a herd not enrolled, a bad date, a missing file and a non-database file: correct output or a clear one-line error with exit code 2
- Switched on HH7 with a test marker in a copy of the database: carriers appear with no script change
- CVM opposite-strand markers, no-call fallback, ID-hold and failed runs, herd-bull genotypes, dropped leading zeros and the ET exclusion are all handled as the notes ask
- Layout compared with the October H121 workbook: same tabs, column names and order, widths, formats, freeze panes and filters
- Viewed page images of each tab: readable, with no cut-off or overlapping data
- Ran December and January as-of dates: H144 joins and H121 drops out as the message says

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nine herds are in scope on 2026-11-16 (H103, H107, H108, H112, H114, H119, H121, H130, H137): MATE rows started on or before and not ended before that date. H126 ended 2026-09-30, H144 starts 2026-12-01. 1,200 females are in these herds (status A or R), 917 of them 11 months or older.
   - The work **agrees**
2. Carriers tab: 218 rows for 197 females, all Carrier and none Affected, from the latest passed run with a call per condition, counting each marker's own target allele (CVM reads A on v4, T on earlier chips). By condition: HH3 50, HH1 48, HH5 31, JH1 21, HCD 20, CVM 14, BH2 14, BY 9, HH6 6, HH4 5. By herd: H103 27, H107 54, H108 35, H112 20, H114 14, H119 25, H121 10, H130 14, H137 19.
   - The work **agrees**
3. At-risk services tab: 16 rows (11 Pregnant, 5 Not confirmed): H103 tag 446 HH3 2026-08-03 x 091HO11065; H107 tag 1352 HH5 2026-10-29 x 091HO17322; H107 tag 1365 HH5 2026-11-14 x 091HO13227; H108 tag 289 HH5 2026-10-27 x 091HO13227; H108 tag 338 HH3 2026-07-29 x 091HO11065; H108 tag 344 HH1 2026-08-01 x 840003298258324; H112 tag 250 JH1 2026-10-28 x 091JE02492; H112 tag 355 JH1 2026-08-01 x 097JE03021; H112 tag 368 JH1 2026-08-16 x 097JE03021; H114 tag 189 HH3 2026-08-02 x 091HO11065; H119 tag 3184 HH3 2026-09-16 x 091HO11065; H119 tag 3268 HCD 2026-11-07 x 097HO11567; H121 tag 1197 HH5 2026-09-17 x 591HO13227; H130 tag 95 BH2 2026-07-28 x 597BS03901; H130 tag 97 BH2 2026-08-29 x 097BS03901; H130 tag 173 BH2 2026-09-02 x 597BS03901. Uses the latest service of any type in the window from 2026-07-19, less ET and those with a latest open check.
   - The work **agrees**
4. Three at-risk rows (H107 tag 1352, H107 tag 1365, H114 tag 189) appear only if bull codes sent without the leading zero are padded to a three-digit stud code; H108 tag 344 appears only if the herd bull's own genotype is used.
   - The work **agrees**
5. Needs sample tab: 104 rows: Never sampled 73, In lab 12, ID hold 11, Resample 8; the reason follows the latest sample and its latest run. By herd: H103 8, H107 19, H108 14, H112 10, H114 7, H119 15, H121 8, H130 8, H137 15.
   - The work **agrees**
6. Unmatched bull codes used on in-scope females in the 120-day window: 083HO12092, 083JE04079, 583JE04079, 097HO12965, 597HO12965. 583JE04079 was used only on H112 tag 511, who was rebred to another bull on 2026-11-09, so it shows only when all services in the window are checked.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
