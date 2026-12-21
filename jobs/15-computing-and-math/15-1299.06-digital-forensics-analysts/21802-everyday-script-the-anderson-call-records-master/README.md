# Script the Anderson call records master

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › everyday assignment for O\*NET task 21802

> **O\*NET task:** Write and execute scripts to automate tasks, such as parsing large data files.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable Python script that merges phone records from three carriers into one standard call file, and run it on a current criminal defense case. |
|:---|:---|
| Employer (invented) | Interbay Defense Investigations, LLC, Tampa, FL |
| To hand over | Python script, master CSV, exceptions CSV and run log |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Susan Zhou <susan@interbaydefense.com>  
> **To:** Keoni West <keoni@interbaydefense.com>  
> **Cc:** Stephen Kennedy <stephen@interbaydefense.com>  
> **Date:** Monday, March 16, 2026, 8:42 AM  
> **Subject:** Script for the carrier returns, Anderson (26-0117)
>
> Good morning Keoni,
>
> I hope you got some sun this weekend. You earned it.
>
> The State finally turned over the phone records in Anderson: three phones from three carriers, and no two laid out alike. Last time Stephen and I stacked returns like these by hand in Excel. It took us two days and we still had some calls an hour off. I'd love for us never to do that again!
>
> Could you write us a Python script that reads a matter's intake log, picks up the returns listed there, and builds one call detail master in our house layout? Then please run it on Anderson. The layout and handling rules are in Stephen's Word document, and the carriers' own record keys are together in one PDF.
>
> Please send back:
>
> - the script (.py)
> - the Anderson master (.csv)
> - the exceptions file (.csv)
> - the run log (.txt)
>
> Stephen will run the script himself on other matters as returns come in from these same three carriers, so please don't tie it to Anderson's file names or phone numbers. He'll be at the command line on his Windows laptop, which has Python 3.12 with pandas and openpyxl. A short note at the top of the script on how to run it is all the instruction he needs.
>
> He loads the master straight into the mapping workbook, so the column names and order have to match the layout exactly. He starts the maps for Ashley Garcia, Mr. Anderson's attorney, on Wednesday morning. If you can get everything to us by end of day Tuesday, that would be wonderful.
>
> Thank you, as always. I'm so glad this one is in your hands.
>
> Susan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0117\_intake\_log.csv](inputs/26-0117_intake_log.csv) · CSV table, 1 KB
- [CRW\_LER1107265\_8135550177.csv](inputs/CRW_LER1107265_8135550177.csv) · CSV table, 851 KB
- [PNM\_4418207-S1\_8135550142\_CDRwCELL.csv](inputs/PNM_4418207-S1_8135550142_CDRwCELL.csv) · CSV table, 239 KB
- [PNM\_4418207\_8135550142\_CDRwCELL.csv](inputs/PNM_4418207_8135550142_CDRwCELL.csv) · CSV table, 342 KB
- [SLW\_25-118834\_7275550118.xlsx](inputs/SLW_25-118834_7275550118.xlsx) · Excel workbook, 98 KB
- [SLW\_25-118834\_CELLSITES.csv](inputs/SLW_25-118834_CELLSITES.csv) · CSV table, 30 KB
- [call\_detail\_master\_layout\_rev4.docx](inputs/call_detail_master_layout_rev4.docx) · Word document, 39 KB
- [carrier\_record\_keys.pdf](inputs/carrier_record_keys.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0117\_call\_detail\_master.csv](output/26-0117_call_detail_master.csv) · CSV table, 2.1 MB
- [26-0117\_exceptions.csv](output/26-0117_exceptions.csv) · CSV table, 3 KB
- [26-0117\_run\_log.txt](output/26-0117_run_log.txt) · text, 5 KB
- [call\_detail\_master.py](output/call_detail_master.py) · Python code, 46 KB

Covering note. The graders had it too.

> Susan, Stephen,
>
> The script is written, and I've run it on Anderson. The master has 12,367 rows from 13,269 carrier records across the three phones. Every intake hash matches, and every return agrees with the carrier's own count.
>
> | | T1 Anderson | T2 Griffin | T3 Wagner |
> |---|---|---|---|
> | Calls | 686 | 596 | 671 |
> | Texts | 1,641 | 1,602 | 1,824 |
> | Data sessions | 2,450 | 0 | 2,897 |
>
> The 899 merged rows are 333 repeats across the two Peninsular returns and 566 duplicate Crestwave call rows. Three more records had no start time and are in the exceptions file.
>
> To check it, I rebuilt the master a second way, and all 25 columns matched on every row. Every outgoing call or text between two of the phones also appears on the other phone within three seconds, so nothing is an hour off.
>
> **Before the maps start Wednesday**
> - **Missing locations (54 events, all in the exceptions file):**
>   - **Peninsular:** ask for a manual look-up of 8103/20813576, 8103/20813577 and 8103/20813578. They account for 48 of Mr. Anderson's events over eight days between October 20 and November 5.
>   - **Sunline:** ask about TAMPA 2-981-1, which is probably a temporary cell. It covers six Griffin calls on November 1, from 4:03 to 9:39 PM.
> - **No start time:** three Wagner data sessions. Judging by the rows around them, they fall on October 23, October 27 and November 2. Crestwave may be able to supply the times.
> - **Griffin has no data sessions:** Sunline's cover sheet says they were not requested. Only his calls can be mapped, and 502 of them have coordinates.
> - **Griffin in the Panhandle, November 7–10:** Sunline logged 247 of his records in Central time. The master shows them in Eastern, an hour ahead of local clocks there.
> - **Griffin's handset:** his IMEI changes on the afternoon of October 30.
>
> **Where the layout was silent**
> - A group MMS keeps one row per recipient.
> - Calls to *86 are not flagged VM, because the phone's user was checking voicemail.
>
> **For Stephen**
> - Instructions are at the top of the script. If it can't trust an input, it stops, writes no master and says why. Read the warnings in the log after each run; Anderson has none.
> - I tested it on Python 3.12 and on a made-up second matter, but not on a Windows machine.
> - Load the master directly. Saving it from Excel can strip leading zeros and plus signs.
> - The run log is stamped December 11, 2026, from my computer's clock. Rerun it on your laptop if you want the right date in the case file; the master should come out identical.
>
> Files are in output/:
> - call_detail_master.py
> - 26-0117_call_detail_master.csv
> - 26-0117_exceptions.csv
> - 26-0117_run_log.txt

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

- **Nothing**. The script reruns cleanly and reproduces the same files. Record counts match the carriers' own, times line up between phones, including across the clock change, and the columns follow the house layout. Stephen can load it.
- **Nothing** (counts). I re-ran the script and got the same master and exceptions file. Record counts match the carriers' own, times line up between phones, and the layout rules are followed. It also stops if a source file has changed.
- **Nothing**. I re-ran the script and got the same files. Every record is accounted for, the carriers' counts agree, times and columns follow the house layout, and nothing is tied to this case. Stephen can load it as is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The script combines all three carriers' phone records correctly: times, cell locations, merged calls and counts all match the source files. It also runs with other file names and stops if a file has been altered. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every carrier's times, duplicates, cells and numbers follow the house rules, and all 13,269 source records are accounted for against the carriers' own counts. | It turns three differently formatted phone returns into one correctly timed master, with every source record accounted for and checked against the carriers' own counts. | Every carrier quirk, including time offsets, duplicate rows and missing cell sites, is handled correctly, and the record counts balance to the carriers' own totals. |
| What holds it back | The script is long and dense, and no message points Stephen to the 54 missing tower locations he must chase. | The script is long and stops entirely on any unfamiliar code or row, so a small carrier format change would need someone to edit it. | The run log says nothing about what the missing cell sites mean or which carrier to ask, and the script is long for Stephen to maintain. |
| Why this grade | I reran the script and got an identical master. Time zones, repeated records and missing towers are handled correctly, it stops safely on altered files, and Stephen can reuse it on other cases with simple instructions. | I re-ran the script and got identical files. Time zones, duplicate records, split calls and missing tower locations follow the house rules. It refuses altered evidence, works on other matters, and explains itself plainly to Stephen. | I re-ran the script and got identical files. Times, numbers, merges and flags follow the house rules, and calls between the phones match up. It also stops or warns on bad input, which most professionals would skip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the script and got identical results. File checks, record counts and the column layout all hold, calls between the phones line up in time, and the gaps needing carrier follow-up are clearly listed.
- **Nothing** (counts). I re-ran the script and got identical files. Times, merged records, phone numbers and column order follow the house rules, totals match the carriers' counts, and missing locations are clearly listed. The maps can start from it.
- **Nothing**. The script ran cleanly and reproduced both data files exactly. Times, locations, merged records and counts held up against the phone companies' records. Gaps in those records are listed for follow-up, so mapping can start.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The script turns three differently formatted phone records into one accurate master, with times, duplicates, locations and flags handled as the rules require. It reran identically, worked on a made-up second matter, and the covering message's claims checked out. No mistakes were found.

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
| What it does best | The master follows every house rule on times, numbers, merging and cell locations, and rerunning the script reproduces it exactly. | It turns three differently laid-out carrier returns into one correct master, with every record accounted for and the script reusable on other matters. | Every carrier record is accounted for, with correct times, numbers and cells in the exact house layout, and the script reproduces the master identically. |
| What holds it back | The run log carries a December date from the machine's clock, and the script was not tried on a Windows machine, though both are disclosed. | The run log going into the case file carries a wrong December date, and the script was not tried on Windows; both are disclosed. | The run log going into the case file carries a wrong December date, and the script was not tried on Windows; both are disclosed. |
| Why this grade | All four files are right and ready to load. The script works on other matters and stops safely on bad inputs. The message says which missing locations to chase before mapping starts. Most professionals would miss something here. | I reran the script and got identical files. Times, duplicates, withheld numbers and missing tower locations follow the house rules, counts match the carriers', and the message says what to chase before mapping starts. | The script ran cleanly and rebuilt the same master. It handles each carrier's quirks, stops on bad inputs, works for other matters, and the note tells the team exactly what to chase before mapping starts. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own parser from the layout and record keys before comparing: 12,367 rows, all 25 columns identical to the submitted master, no differences
- Re-ran the script on the intake folder: master and exceptions came out byte-identical; the run log differed only in run time and Python version
- SHA-256 of all six intake items matches the intake log, and the output hashes in the run log match the files handed in
- Carrier counts (Peninsular sections, Sunline cover and footers, Crestwave total) and the read = kept + merged + NOTIME balances are correct
- Peninsular overlap: all 333 records in the shared dates pair exactly, with no near-matches left over; 566 Crestwave TAS/ENB pairs merged onto the ENB row
- Exceptions: 3 NOTIME rows (714, 1684, 2941) and 54 NOSITE events (48 for T1, 6 for T2) confirmed, with the correct cells named
- Calls and texts between targets: every one found on the other phone within 3 seconds, so Sunline offsets including Central time are handled correctly
- First-to-last cell distances are all under 2 km, so no sign of a Sunline cell matched to the wrong switch
- Message claims checked: 502 mapped Griffin calls, 247 Central-time records, handset change on October 30, missing-cell dates and times, and NOTIME dates all hold
- Altered one input file: the script stopped, wrote no master and logged the mismatch
- Made-up second matter in a folder with a space in its name (overlapping Crestwave returns, \*67 plus 011, omni antennas, missing start on one call row, clock-change times): rows, flags, SRC and warnings were correct
- Column names and order, flag order, sort order, file names and the usage note match the layout and the request

Inspector 2:

- Re-ran the script on the Anderson inputs: the master and exceptions files came out byte-identical. The run log differs only in run time and Python version.
- Built the master separately from the raw returns and the layout rules: 12,367 rows, with all 25 columns matching on every row (times, offsets, numbers, cells, coordinates, flags, SRC, sort order).
- Checked the column names and order, file names and flag order against Layout Rev. 4: they match.
- Checked the intake hashes, the carriers' own counts and the read = kept + merged + NOTIME balance: all correct.
- Checked the repeats across the two Peninsular returns: 333 merged. Every November 4-5 record is in both returns, so none were left unpaired.
- Checked the Crestwave call pairs: 566 TAS/ENB pairs merged with the cell-site row kept. The 64 voicemail rows and 41 Wi-Fi calls stand alone.
- Checked Sunline cells by switch, cell and face: only TAMPA 2-981-1 is unlisted. First and last cells are never more than 3 km apart, so no first cell was matched to the wrong switch.
- Checked the exceptions file: 3 NOTIME and 54 NOSITE, with correct rows, EVENT\_IDs and details.
- Checked the message's claims: cross-phone matches within 3 seconds, 48 events over 8 days, 502 calls with coordinates, 247 Central-time rows, the October 30 IMEI change and the dates of the NOTIME rows. All are true.
- Ran a made-up second matter covering a bad hash (stops, no master), overlapping Crestwave returns, \*67 plus 011, blank and 1970 start times, the daylight saving changes, a missing site, an omnidirectional antenna, a wrong carrier count and target T10. All were handled correctly.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The master has 12,367 rows: T1 4,777 (686 VOICE, 1,641 TEXT, 2,450 DATA), T2 2,198 (596 VOICE, 1,602 TEXT), T3 5,392 (671 VOICE, 1,824 TEXT, 2,897 DATA). Confirmed by an independent parse of the inputs that matched the generated events field by field.
   - The work **agrees**
2. Source records by intake item are 01 = 2,995, 02 = 2,115, 03 = 2,198, 05 = 5,961 (13,269 in all), each equal to the carrier's stated count. 13,269 = 12,367 kept + 899 merged + 3 NOTIME.
   - The work **agrees**
3. 899 rows are merged: 333 item 02 records repeat item 01 because both returns cover Nov 4-5, 2025, and 566 Crestwave TAS rows share a Call ID with the ENB row that is kept. So T1 has 333 MERGED flags and T3 has 566.
   - The work **agrees**
4. The exceptions file has 57 lines: 3 NOTIME (05:714, 05:1684, 05:2941, start shown as 01/01/1970) and 54 NOSITE. NOSITE is 48 for T1 (PNM cells 8103/20813576, 8103/20813577, 8103/20813578, given as 0:0) and 6 for T2 (TAMPA 2-981-1, not on the cell site list).
   - The work **agrees**
5. START\_LOCAL changes from -04:00 to -05:00 at 2025-11-02T06:00:00Z. In the repeated 1 AM hour there are 54 rows at -04:00 and 40 at -05:00. Sunline rows from switch PENSACOLA 1 carry GMT offset -6 (Central) and must still show Eastern: UTC is the time shown minus the offset.
   - The work **agrees**
6. Flag counts: VM T1 61, T2 52, T3 64; BLOCKED 27, 26, 25; CLIR 26, 9, 13; NOCELL 68, 88, 105.
   - The work **agrees**
7. First and last START\_UTC: T1 2025-10-20T04:01:03Z to 2025-11-15T04:38:29Z; T2 2025-10-20T04:01:03Z to 2025-11-15T04:23:27Z; T3 2025-10-20T04:16:25Z to 2025-11-15T04:58:13Z.
   - The work **agrees**
8. Total VOICE DUR\_SEC is 89,203 for T1, 78,113 for T2 and 95,006 for T3, after merging, with Peninsular ET read as minutes:seconds.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
