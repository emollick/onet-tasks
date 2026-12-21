# Program the dock portal movement filter

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › everyday assignment for O\*NET task 16354

> **O\*NET task:** Perform systems analysis or programming of radio frequency identification device (RFID) technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that turns a stage-lighting warehouse's raw RFID reader log into a clean list of equipment movements, then reconcile one day against the truck sheet. |
|:---|:---|
| Employer (invented) | Corwith Stage Lighting, Inc., New York, NY |
| To hand over | Python program, movements and exceptions CSV files, one-page Word reply |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 19) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nicole Richards <nrichards@corwithstage.com>  
> **To:** Dakota Kennedy <dkennedy@corwithstage.com>  
> **Cc:** Lars Jordan <ljordan@corwithstage.com>  
> **Date:** Thursday, May 14, 2026, 8:52 AM  
> **Subject:** Dock portal program, due Monday noon
>
> Dakota,
>
> The toggle rule in the dock middleware has to go. On Tuesday it posted 1,195 movements to the rental system. Raymond's truck sheet for the same day shows 468 pieces. Michelle's inventory is useless until this is fixed.
>
> Write the replacement: a Python program, dock_events.py, that takes a day's raw reader log and produces the movements file and the exceptions file. Rules, file layouts and command line are in the rules document, rev C. Follow it to the letter. The import will not accept a renamed or extra column.
>
> Set your thresholds from Brittany's walk test of May 6, not from habit. The program has to reproduce her sheet exactly, every crossing and nothing more, before you run it on Tuesday's log.
>
> By noon Monday I want:
>
> 1. dock_events.py
> 2. movements_2026-05-12.csv and exceptions_2026-05-12.csv, as your program wrote them
> 3. A reply to me, one page at most, as a Word document. Give the thresholds you settled on and why. Then set your count against Raymond's sheet truck by truck, and account for every piece where the two differ. "Close" is not an explanation.
>
> Comment the code so that someone other than you can maintain it.
>
> Attached:
> - dock_portal_movement_rules_revC.docx
> - portal_config.json
> - asset_master.csv (rental system export)
> - walktest_reads_2026-05-06.csv and walktest_sheet_2026-05-06.xlsx
> - dock_reads_2026-05-12.csv
> - truck_sheet_2026-05-12.xlsx
>
> Nicole
>
> Nicole Richards  
> Director, Warehouse Systems  
> Corwith Stage Lighting, Inc., New York, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [asset\_master.csv](inputs/asset_master.csv) · CSV table, 113 KB
- [dock\_portal\_movement\_rules\_revC.docx](inputs/dock_portal_movement_rules_revC.docx) · Word document, 95 KB
- [dock\_reads\_2026-05-12.csv](inputs/dock_reads_2026-05-12.csv) · CSV table, 2.1 MB
- [portal\_config.json](inputs/portal_config.json) · JSON data, 3 KB
- [truck\_sheet\_2026-05-12.xlsx](inputs/truck_sheet_2026-05-12.xlsx) · Excel workbook, 6 KB
- [walktest\_reads\_2026-05-06.csv](inputs/walktest_reads_2026-05-06.csv) · CSV table, 93 KB
- [walktest\_sheet\_2026-05-06.xlsx](inputs/walktest_sheet_2026-05-06.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dock\_events.py](output/dock_events.py) · Python code, 22 KB
- [exceptions\_2026-05-12.csv](output/exceptions_2026-05-12.csv) · CSV table, 1 KB
- [movements\_2026-05-12.csv](output/movements_2026-05-12.csv) · CSV table, 35 KB
- [reply\_dock\_portal\_2026-05-18.docx](output/reply_dock_portal_2026-05-18.docx) · Word document, 39 KB

reply\_dock\_portal\_2026-05-18.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="reply_dock_portal_2026-05-18.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Nicole,
>
> The replacement program is done, along with Tuesday's two files and the one-page reply. It reproduces Brittany's walk test exactly: all 28 crossings, with the right door and direction, and nothing extra.
>
> For Tuesday it writes 461 movements against Raymond's 468 pieces. The difference of 7 is fully accounted for, and the reply shows it truck by truck:
>
> | Cause | Pieces |
> |---|---|
> | Crossing missed; tag read only on the outboard antennas | +5 |
> | Our tag, but not in the asset master | +4 |
> | Vantry sub-rentals, not our tags | +3 |
> | Hamper with its tag torn off (from Raymond's remark; the log can't show it) | +1 |
> | Extra movements from three cases that came back off a truck | −6 |
> | **Net** | **+7** |
>
> **Before Michelle relies on the inventory**
> - **Old movements:** the 1,195 toggle movements for Tuesday need reversing before the new file is imported, if that hasn't been done.
> - **Missed pieces:** the five missed pieces need posting by hand. The truck sheet shows which way each one went.
> - **Torn-off tag:** Raymond needs to say which hamper went out on truck 7.
> - **Unknown tags:** the four tags not in the master need identifying and adding.
>
> **Before it goes on the nightly schedule**
> - I ran the program on Python 3.13 with pandas 3.0, not on your server. Under 3.11 I could only check that the code parses. Run Tuesday's log once on the server and confirm you get 461 movements and 12 exceptions.
> - If a log has a row it can't read, the program stops with an error and writes nothing.
>
> **Question for you**
> - Do you want a reason code for an asset read inside and later on the truck, with no crossing seen between? Rev C has none, so the program prints a warning and puts it in neither file. There were none on Tuesday.
>
> I dated the reply May 18, the day it is due.
>
> Files are in output/:
> - dock_events.py
> - movements_2026-05-12.csv
> - exceptions_2026-05-12.csv
> - reply_dock_portal_2026-05-18.docx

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

- **Nothing**. I ran the program: it matches the walk test exactly and recreates both Tuesday files. The truck-by-truck counts add up, all seven pieces of difference are explained, and the one-page reply is clear and honest about its limits.
- **Nothing** (counts). I ran the program: it matches all 28 test crossings and recreates both submitted files exactly. The one-page reply explains every difference from the truck sheet, and its counts agree with the files.
- **Nothing**. I reran the program: it matches all 28 walk-test crossings and recreates both submitted files exactly. The one-page reply's truck counts check out, and all seven pieces of difference are explained.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program reproduces the walk test exactly, and rerunning it gives the same two files that were handed in. The one-page reply correctly explains every piece of the gap between 461 movements and 468 pieces. No mistakes were found.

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
| What it does best | The program reproduces the walk test exactly, and the reply explains every one of Tuesday's differing pieces by tag, truck and time. | The program reproduces all 28 walk-test crossings exactly, and the one-page reply accounts for every piece of Tuesday's difference, truck by truck. | The program reproduces the walk test exactly, and every piece of difference from the truck sheet is explained by tag, time and cause on one page. |
| What holds it back | The one-page reply is dense, and a case left standing in the doorway remains an untested situation, though this is openly stated. | The reply is dense, and a case left standing in the doorway remains untested, though it says so openly. | The one-page reply is dense, and a case left standing in the doorway is flagged as untested, not solved. |
| Why this grade | I reran the program: it matched all 28 test crossings and recreated both submitted files exactly. Truck counts checked out, every gap is explained, the code is well commented, and practical follow-up steps are given. | I ran the program: it matched the walk test exactly and regenerated both Tuesday files identically. The truck counts check out, every difference is explained by named item, and the code is well commented for a successor. | I ran it: all 28 test crossings came out right and Tuesday's files matched those submitted. The reply accounts for every differing piece and lists the practical fixes. Most professionals would leave something unexplained. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the program: it reproduces all 28 walk-test crossings and both of Tuesday's files exactly. The truck-by-truck counts match the log, all seven pieces' difference is explained, and the reply fits one page.
- **Nothing** (counts). I ran the program: it matches all 28 walk-test crossings and recreates both Tuesday files exactly. The one-page reply explains the seven-piece difference truck by truck, and its counts match the files.
- **Nothing**. The program reproduces all 28 walk-test crossings and regenerates both Tuesday files exactly, including on the server's Python version. The one-page reply correctly explains every truck's difference and says plainly what needs follow-up.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program matches the walk test exactly and, when rerun, recreates both of Tuesday's files. The one-page reply correctly explains, truck by truck, every piece between 461 movements and 468 pieces, and is open about its limits. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It reproduces all 28 walk-test crossings and explains every piece of the 461 versus 468 difference, truck by truck, with named assets and times. | The program matches the walk test exactly, and every piece of Tuesday's seven-piece difference is traced to a named tag, time or remark. | The program reproduces all 28 walk-test crossings exactly, and the reply traces every piece of the 468-versus-461 gap to a named tag or remark. |
| What holds it back | The one-page reply is dense, and a case left standing in the doorway remains an untested situation, though it says so openly. | The one-page reply is dense, and the caveat that the program was not run on Python 3.11 appears only in the message. | The one-page reply is dense, and the program was not run on the required Python 3.11, which it openly admits. |
| Why this grade | I ran the program and it recreated the submitted files exactly. Thresholds come from the walk test, every count difference is explained, the code is easy to maintain, and the reply lists the practical clean-up steps most would miss. | I reran the program: it gave all 28 test crossings and identical Tuesday files. The truck-by-truck explanation adds up, the code is easy to maintain, and it flags follow-up work many professionals would miss. | I reran the program: it matches the walk test exactly and regenerates both Tuesday files. Each truck's difference is explained by tag and time, thresholds rest on measurements, and the code is easy to maintain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran dock\_events.py on the May 12 log: 32,383 rows, 505 tags, 21 not ours, 461 movements, 12 exceptions; both output files match the submitted ones byte for byte
- Ran it under Python 3.11 with pandas 2.0.3: output files identical to the submitted ones
- Ran it on the May 6 walk test: 28 crossings, all matching the sheet by asset, door and direction; none on the five 'none' tests (15, 18, 19, 20, 21)
- Threshold sweep: the walk test holds from -80 to -56 dBm; the Tuesday movements are identical from -59 to -72, as the reply says
- Window sweep: Tuesday's count stays at 461 for handover windows of 3 s or more and settle windows of 1 to 60 s
- Recomputed the quoted walk-test figures: faintest outboard crossing peak -56, loudest outboard read of a tag that stayed inside -74.5, slowest handover 2.38 s, flicker 0.78 s, out-and-back about 41 s, door margin 19.5 dB; all agree
- Movement times sit within about 3 s of the loudest read on each side, inside the 5 s rule
- Counted movements by door and time against all 13 trucks: every program count and difference in the reply is right, and every movement falls inside a truck's start and finish times
- Checked the named pieces: 5 missed, 4 not in master, 3 Vantry tags (09:06, 09:15, 09:29), 2 pulled-back cases and CB-039-1010 with three movements; all confirmed in the log
- Decoded the tags separately: the 21 ignored tags have other prefixes or encodings; all 461 movements match asset\_no and tag\_key in the master
- Our tags with no event (parked or wall walks) never read above -70 dBm outboard, so leaving them out is correct
- Status exceptions checked: CB-046-1002 and RG-100013 are RETIRED, RG-100078 is LOST; all three are also in the movements file
- Reproduced the old toggle rule per reader with 10 minutes of quiet: 1,195, as stated
- A header-only log gives header-only files and a warning
- Column names, order, sorting and time format match rev C section 5; the reply renders on one page with nothing cut off or overlapping

Inspector 2:

- Walk test of May 6: ran dock\_events.py. It gives 28 crossings, each with the right asset, door, direction and time window, and nothing on tests 15, 18, 19, 20 and 21.
- Tuesday log: the re-run output is byte-identical to both submitted CSVs, with 461 movements and 12 exceptions. A shuffled copy of the log gives the same files.
- Python 3.11 with pandas 2.x: same files, so the untested-version caveat in the message causes no trouble.
- Strong-read threshold: swept from -80 to -51 dBm. Every value from -72 to -59 gives the same 461 by door and direction, as the reply claims.
- Time windows: Tuesday gives 461 at every handover limit tried from 3 to 60 s, merge window from 1 to 60 s and door window from 0 to 8 s. The walk test also holds at 28 at the chosen settings.
- Threshold evidence: confirmed the -56 and -74.5 dBm outboard peaks, 2.4 s slowest handover, 0.8 s flicker, 41 s out-and-back and 19 dB door margin.
- Truck sheet: matched movements to each truck by door and time. All 13 program counts and differences agree, every movement falls inside its truck's window, and the total is 468 - 461 = 7.
- Named pieces: confirmed the five outboard-only tags, four tags not in the master, three foreign-prefix tags crossing on truck 4, two pulled-back cases and the three crossings of CB-039-1010.
- Status checks: CB-046-1002 and RG-100013 are RETIRED and RG-100078 is LOST in the master. All three appear in both files as rev C requires.
- Old toggle rule: rebuilt per tag and per reader for tags in the master. It gives exactly 1,195, as the reply says.
- Tag decoding: GIAI-96, GRAI-96 with check digit, and legacy ASCII follow section 3. The 21 ignored tags are all foreign prefixes or non-GS1 tags.
- File layout: column names, order, file names, local times, sort order and console summary match rev C.
- Odd inputs: a header-only log writes empty files with headers. A truncated row stops with an error and exit code 2, as the message discloses.
- Reply document: one page, readable, and contains the thresholds with reasons and the truck-by-truck reconciliation.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Walk test: 28 crossings from the 24 tests (14 OUT, 14 IN) and no exceptions. Tests 15 and 18 to 21 give none. A strong-signal floor anywhere from about -60 to -70 dBm with a side-to-side margin of 5 to 12 dB reproduces the sheet; exact thresholds may differ.
   - The work **agrees**
2. movements\_2026-05-12.csv has 461 rows on 442 assets: Door 1 OUT 144, IN 47; Door 2 OUT 107, IN 58; Door 3 OUT 58, IN 47 (309 OUT, 152 IN). Door 3 ports 1-2 are outboard and 3-4 inboard, per portal\_config.json.
   - The work **agrees**
3. NOT\_IN\_MASTER, 4 rows, kept out of movements: 0841277101244 (D3 IN 08:15), 0841277101245 (D2 IN 09:16), 008412772004611061 (D2 OUT 11:36), CSL-0002871 (D1 OUT 15:28).
   - The work **agrees**
4. STATUS\_CHECK, 3 rows, also in movements: CB-046-1002 RETIRED (D2 IN 09:32), RG-100013 RETIRED (D1 IN 13:11), RG-100078 LOST (D3 OUT 13:39).
   - The work **agrees**
5. MISSED\_CROSSING, 5 rows, direction blank: FX-100353 (D1 07:01:21), RG-101040 (D3 10:31:04), CB-015-1004 (D3 10:48:15), CB-091-1022 (D2 14:36:10), FX-100187 (D2 16:54:41). Exceptions file has 12 rows in all.
   - The work **agrees**
6. Log holds 32383 rows and 505 distinct tags; 484 are ours and 21 are ignored as not ours (3 sub-rental GIAI tags, clothing, parcel, blank and other tags).
   - The work **agrees**
7. Net movements against truck sheet: 26-1131 45/46 (1 missed); 26-1128 38/38; 26-1067 28/29 (1 not in master); 26-1140 49/52 (3 sub-rental; 51 OUT less 2 IN); 26-1059 32/33 (1 not in master); 26-1142 22/24 (2 missed); 26-1144 39/41 (1 not in master, 1 torn tag); 26-1071 44/44; 26-1146 36/36; 26-1082 26/27 (1 missed); 26-1149 47/48 (1 not in master; 48 OUT less 1 IN); 26-1090 19/19; 26-1150 30/31 (1 missed).
   - The work **agrees**
8. Day total: 461 movements less 6 rows for the 3 cases taken back off (3 OUT, 3 IN) = 455 net; plus 5 missed, 4 not in master, 3 sub-rental and 1 untagged hamper = 468 pieces. Cases taken back off at Door 1: DT-100664 IN 09:25:10; DM-03588 IN 09:29:25; CB-039-1010 IN 15:35:36.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
