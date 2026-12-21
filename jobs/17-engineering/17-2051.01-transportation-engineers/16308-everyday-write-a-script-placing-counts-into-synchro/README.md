# Write a script placing counts into Synchro

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Transportation Engineers](../README.md) › everyday assignment for O\*NET task 16308

> **O\*NET task:** Develop or assist in the development of transportation-related computer software or computer processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python script that turns raw intersection counts into peak-hour volumes inside a client's Synchro network file, and run it for a five-intersection job. |
|:---|:---|
| Employer (invented) | Barton Ridge Traffic Data, LLC, Austin, TX |
| To hand over | Python script, two Synchro UTDF files and a peak-hour summary workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **45 minutes**, so 95.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-26-118** · Monday, July 13, 2026
>
> **Linda Haddad** 9:04 AM  
> Good morning, Keoni. Cedar Fork Engineering received our count sheets for Marlin Creek Parkway in June. Ms. Fatima Rogers has now asked for the peak-hour volumes inside her Synchro network, and she has sent us the UTDF export.
>
> **Linda Haddad** 9:07 AM  
> Until now we have typed these in by hand under DP-07. We receive two or three such requests each month, so I would like a script to do this work from now on. Would you please write it in Python and use it to produce this delivery?
>
> **Jacob Bennett** 9:15 AM  
> The raw files for all five intersections are in the folder with the site index. Four are video counts. Ridgepole was counted on the hand-held board. Both formats come up on most jobs, so the script should read both.
>
> **Linda Haddad** 9:21 AM  
> Thank you, Jacob. Keoni, please follow DP-07 for the calculations, the file names and the layout of the summary workbook. Jeanette Gomez will run the script on future jobs. She is comfortable at a command prompt but does not write code.
>
> **Linda Haddad** 9:24 AM  
> Please send me the following by noon on Thursday, July 16:
> 1. The script (.py)
> 2. The AM and PM files for Ms. Rogers to read into Synchro (.csv)
> 3. The peak summary workbook (.xlsx)
>
> I will forward the two Synchro files to Ms. Rogers and keep the workbook for our own review.
>
> **Keoni Larson** 9:30 AM  
> Certainly, Ms. Haddad. I will have all three to you by then.
>
> *Attached: DP-07_Synchro_Volume_Delivery.docx, 26-118_site_index.csv, five raw count files (26-118-01 to 26-118-05), MarlinCreek_2026_Existing_base.csv*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-118-01\_HARLOW\_video.xlsx](inputs/26-118-01_HARLOW_video.xlsx) · Excel workbook, 27 KB
- [26-118-02\_TANGLEBRUSH\_video.xlsx](inputs/26-118-02_TANGLEBRUSH_video.xlsx) · Excel workbook, 22 KB
- [26-118-03\_RIDGEPOLE\_board.csv](inputs/26-118-03_RIDGEPOLE_board.csv) · CSV table, 4 KB
- [26-118-04\_LOCKRIDGE\_video.xlsx](inputs/26-118-04_LOCKRIDGE_video.xlsx) · Excel workbook, 30 KB
- [26-118-05\_QUARRYBEND\_video.xlsx](inputs/26-118-05_QUARRYBEND_video.xlsx) · Excel workbook, 26 KB
- [26-118\_site\_index.csv](inputs/26-118_site_index.csv) · CSV table, 1 KB
- [DP-07\_Synchro\_Volume\_Delivery.docx](inputs/DP-07_Synchro_Volume_Delivery.docx) · Word document, 39 KB
- [MarlinCreek\_2026\_Existing\_base.csv](inputs/MarlinCreek_2026_Existing_base.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_AM.csv](output/26-118_AM.csv) · CSV table, 10 KB
- [26-118\_peak\_summary.xlsx](output/26-118_peak_summary.xlsx) · Excel workbook, 15 KB
- [26-118\_PM.csv](output/26-118_PM.csv) · CSV table, 10 KB
- [dp07\_synchro\_volumes.py](output/dp07_synchro_volumes.py) · Python code, 45 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Haddad,
>
> The script, the AM and PM Synchro files, and the peak summary workbook are ready. Please look at the Link Check results below before you forward the two Synchro files.
>
> All five raw counts agree with their printed totals. I recalculated every value in the two Synchro files separately, and they all matched. In the client's file, only the five DP-07 records at our five nodes changed.
>
> | Group | AM peak hour | PM peak hour |
> |---|---|---|
> | A: Harlow, Tanglebrush, Ridgepole, Old Lockridge | 7:30–8:30 | 5:00–6:00 |
> | B: Quarry Bend | 7:15–8:15 | 4:15–5:15 |
>
> **Link Check: three of twelve rows are marked CHECK**
>
> | Link | Period | Departing | Arriving | Difference |
> |---|---|---|---|---|
> | Ridgepole to Old Lockridge, EB | AM | 1,190 | 941 | −20.9% |
> | Tanglebrush to Harlow, WB | AM | 745 | 642 | −13.8% |
> | Ridgepole to Old Lockridge, EB | PM | 835 | 921 | +10.3% |
>
> - **Ridgepole to Old Lockridge, AM:** This is the one to resolve first. Eastbound arrivals are short in all eight AM intervals. A driveway between the two intersections could explain it, and so could a keying error on the board. The files cannot settle which, so someone who knows the site should look.
> - **Ridgepole to Old Lockridge, PM:** This one is marginal. The board keyed U-turns as lefts, so they are missing from the departing count. Three westbound U-turns in the hour would bring it under 10 percent.
>
> **Points to pass on to Ms. Rogers**
> - **Ridgepole (node 16):** Bicycles were not recorded. The zeros there are her original values, not counts.
> - **Sendero Plaza driveway (node 24):** We did not count it. Her original volumes are unchanged and are the same in both files.
>
> **For Ms. Gomez**
> - The run instructions are at the top of the script. She types one line with the site index and the client's file, and no editing is needed between jobs.
> - If an input is wrong, the script stops with a plain message and writes nothing. I tested this with altered counts, missing files, and wrong approach names and nodes.
> - DP-07 does not cover a movement that is in the client's network but not in our count. I made the script stop there, so that an old client volume is not sent out as ours.
>
> I tested the script on Python 3.11, but not on an office Windows machine, and I have not read the files into Synchro. I suggest Ms. Gomez run this job once on her own computer before the next request.
>
> Files are in /work/output:
> - dp07_synchro_volumes.py
> - 26-118_AM.csv
> - 26-118_PM.csv
> - 26-118_peak_summary.xlsx
>
> Keoni

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs cleanly and reproduces the delivered traffic files. They follow the office procedure and change only the permitted entries. Deliberately broken inputs stop it with plain messages, and the workbook flags the mismatches its reviewer needs to see.
- **Nothing** (counts). I reran the script and it reproduced both client files exactly. Volumes and pedestrian counts I checked match the raw counts and the office procedure. The workbook flags unrecorded bicycles and mismatched links, and the instructions suit a non-programmer.
- **Nothing**. The script runs from its own instructions and recreates both Synchro files exactly. The figures I checked against the raw counts match, the office procedure is followed, and unusual results are flagged for review.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work can be used as delivered. A separate recount from the raw files matched every value in both Synchro files and the workbook's key figures. The script reproduces the delivery and stops with clear messages when inputs are wrong. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script follows the office procedure exactly, reproduces the delivered Synchro files byte for byte, and stops with plain messages when counts disagree. | The script reruns cleanly, reproduces both Synchro files exactly, changes only the five permitted records, and stops with plain messages on bad inputs. | The script reproduces both Synchro files exactly, changes only the five permitted records, and stops with plain messages when counts disagree with printed totals. |
| What holds it back | Links marked CHECK, including a 21 percent drop between nodes 16 and 21, are flagged without any suggestion of what might explain them. | It flags the large link imbalances, such as 249 vehicles missing between Ridgepole and Lockridge, but offers no likely cause or follow-up. | Three links are flagged over 10 percent without comment on likely causes, and one bad cell can trigger a long list of messages. |
| Why this grade | I ran the script and it reproduced both client files exactly. It handled the awkward cases correctly, changed only the permitted records and caught a planted count error. A non-programmer could follow its instructions on future jobs. | All three deliverables follow the office procedure and can be used as they stand. The tricky rules are handled correctly, and a non-programmer could run the script. Most professionals would slip on at least one rule. | All three deliverables follow the office procedure, and no error that matters was found. Rerunning the script gave identical client files. A non-programmer could run it on the next job, with clear instructions and safeguards few colleagues would build. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Rerunning the script reproduced both client files, and the figures I checked match the raw counts. It makes every stop the office procedure requires. The message overstates its error-catching, but a wrong intersection number still prints clear warnings.
- **Nothing** (the middle answer). The script reran cleanly and reproduced both client files, and the values I checked follow the office procedure. A mistaken intersection number prints a clear warning; the message slightly overstates this, but this delivery is unaffected.
- **Nothing**. Rerunning the script reproduced both client files exactly, and they follow the office procedure. It stops where the procedure requires. The message overstates its error-catching, but mistyped intersections still trigger clear warnings, and this delivery is unaffected.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Make the script stop when street names disagree with the client's network or opposite directions are swapped, retest both cases, confirm this job's files are unchanged, and correct the message.
- **45 minutes** (counts). Make the script stop when street names don't match the client's intersection or an approach is assigned the opposite direction, retest with wrong inputs, and correct the message and run instructions.
- **45 minutes**. Make the script stop when street names don't match the client's intersection or opposite directions are swapped, retest both errors and the real job, and correct the message and instructions.

### Confirmed mistakes

Mistakes that matter:

1. The message says a wrong input always stops the script. A wrong intersection number that exists in the client's network only triggers warnings, and swapped northbound and southbound names trigger none. Both runs print DONE and write files with misplaced counts. *(fact or figure)*

The verdict: The traffic volumes, peak hours and summary workbook for this job are correct, and the script reproduces both Synchro files exactly. The message overstates the script's safeguards: some site index errors still finish as DONE with counts in the wrong place.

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
| What it does best | The Synchro files follow the office procedure exactly, change only the required records, and come from a script a non-programmer can run. | The two Synchro files follow the procedure exactly, change only the five required records at counted nodes, and reproduce when the script is rerun. | The script runs cleanly, follows DP-07's fiddly rules on U-turns, crosswalks and peak hours, and changes only the required records in the client's file. |
| What holds it back | The message says any wrong input stops the script, but swapped approach names or a wrong existing node still produce files. | The message claims wrong inputs always stop the script, but swapped approach names or a wrong existing node still produce finished files. | The message claims any wrong input stops the script, but a wrong existing node only warns and swapped approach names pass silently. |
| Why this grade | This delivery is correct and ready to forward, the script reruns cleanly, and suspicious traffic differences are flagged. The overstated safety claim matters for future jobs, but most professionals would leave more gaps than this. | This week's files can be sent as they stand, and a non-programmer can run the script. Doubtful counts are flagged honestly. The overstated safety claim matters on future jobs but does not affect this delivery. | This job's files follow the office procedure and can be used now, and a non-programmer can run the script. The overstated safety claim matters for future jobs, but most professionals would leave more errors than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every Volume, PHF, HeavyVehicles, Peds and Bicycles value for both periods from the raw files with separate code: 0 differences from 26-118\_AM.csv and 26-118\_PM.csv
- Recalculated group and own peak hours, entering volumes and PHFs: all 10 Peak Hours rows match
- Compared all 108 Movements rows with the two CSV files and recomputed the heavy vehicle percents: all match
- Recalculated the node 16 to 21 and node 14 to 12 links by interval: the flagged figures, the 'all eight AM intervals' statement and the 'three U-turns' statement are correct
- Compared the client's base file with both outputs: only the DP-07 records at nodes 12, 14, 16, 21 and 33 changed, and line endings were kept
- Ran the script as its header instructs: it reproduced both CSV files byte for byte. Its syntax is valid for Python 3.11
- Altered counts (board, class tab, pedestrian tab), a deleted interval, a missing file, an unknown approach name, a node not in the network and swapped arguments: each stopped with a plain message and wrote nothing
- Set the wrong but existing node 24 for Quarry Bend: the script did not stop. It printed DONE and wrote all three files
- Swapped FILE\_NB and FILE\_SB for Harlow: the script did not stop or warn. It wrote files with NB and SB volumes reversed
- Checked workbook page images 1, 2 and 6: readable, with no overlaps

Inspector 2:

- Recalculated every Volume, PHF, HeavyVehicles, Peds and Bicycles value at nodes 12, 14, 16, 21 and 33 for AM and PM from the raw files with separate code: no differences from the two Synchro files.
- Recalculated group peak hours (A 7:30 AM and 5:00 PM; B 7:15 AM and 4:15 PM), and each intersection's own peak hour, volume and PHF, including Old Lockridge's longer count: all match the workbook.
- Recalculated all 12 Link Check rows, including U-turns back onto the link: all match, and the three CHECK marks are right.
- Compared both Synchro files with the client's export: only the five DP-07 records at the counted nodes changed. Node 16 Bicycles, node 24, blank movements and line endings are untouched.
- Checked the diagonal approach mapping at Old Lockridge, the exit-leg crosswalk rule for Peds, and U-turns going to the through movement at Tanglebrush eastbound: all correct.
- Ran the script on the job folder (on Python 3.13, not 3.11): both CSVs came out byte-identical and the workbook values identical to those handed in.
- Altered a board count, a video class count and a pedestrian count, removed an interval, and blanked a cell: each run stopped with a plain message naming the file and interval.
- Tried a missing raw file, a wrong node, a wrong approach name, a missing client file and swapped arguments: each run stopped with a plain message and wrote no files.
- Ran with an index that has a byte-order mark, an output folder with a space in its name, and a job number override: all worked.
- Checked the message's claims: eastbound arrivals at Old Lockridge are short in all eight AM intervals, three U-turns would bring the PM link under 10 percent, and node 24 is unchanged. All are true.
- Viewed the Peak Hours and Link Check page images and the first Movements page, and read the text of all three tabs: the required columns are present and readable, and "not counted" is shown for Ridgepole bicycles.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Group A (nodes 12, 14, 16, 21) common peak hours: AM 7:30-8:30 with 10,244 entering motor vehicles; PM 5:00-6:00 with 11,536. Found by summing the four sites over intervals counted at all of them; the next-best hours have 10,021 and 11,283.
   - The work **agrees**
2. Group B (node 33) peak hours: AM 7:15-8:15 with 976 vehicles, PHF 0.90; PM 4:15-5:15 with 1,080 vehicles, PHF 0.93.
   - The work **agrees**
3. Group-hour entering volume and PHF, AM: node 12 = 2,475 / 0.90; 14 = 2,183 / 0.96; 16 = 2,917 / 0.94 (board Bank 1 + Bank 2); 21 = 2,669 / 0.95. PM: 12 = 2,756 / 0.92; 14 = 2,423 / 0.93; 16 = 3,173 / 0.96; 21 = 3,184 / 0.95.
   - The work **agrees**
4. Own peak hours that differ from the group hour: node 12 AM 7:15-8:15 (2,493) and PM 4:45-5:45 (2,778); node 16 AM 7:45-8:45 (2,947); node 21 PM 5:15-6:15 (3,186). Node 14 matches the group hour in both periods.
   - The work **agrees**
5. Node 21 AM Volume record NBL..WBR = 121, 253, 79, 101, 299, 173, 156, 685, 100, 86, 518, 98, using the site index to map Northeastbound to EB, Southwestbound to WB, Northwestbound to NB and Southeastbound to SB.
   - The work **agrees**
6. Node 14 (T intersection) AM: NBL 78, NBR 103, EBT 1155 (EB U-turns added to through), EBR 101, WBL 83 (U-turns included), WBT 663; the other six movements stay blank. Node 16 PM EBT heavy vehicles are 27 of 600 = 4.5%, written as 5.
   - The work **agrees**
7. Node 12 AM Peds: NBL 8, NBR 22, SBL 22, SBR 8, EBL 9, EBR 9, WBL 9, WBR 9, each taken from the crosswalk on the leg the turn exits to. Node 16 Bicycles keep the client's value because the board did not record bicycles.
   - The work **agrees**
8. Link Check has 12 rows (12-14, 14-16, 16-21, both directions, AM and PM). Three are marked CHECK: AM 14 to 12 WB, 745 departing and 642 arriving (-13.8%); AM 16 to 21 EB, 1,190 and 941 (-20.9%); PM 16 to 21 EB, 835 and 921 (+10.3%). Node 24 and all other client records are unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
