# Link HR, training and shop systems

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3468

> **O\*NET task:** Coordinate and link the computer systems within an organization to increase compatibility so that information can be shared.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the nightly interface that combines an aircraft parts repair shop's HR and training records into its shop system, with the first load file and mapping workbook. |
|:---|:---|
| Employer (invented) | Palmetto Accessory Overhaul, Inc., Miami, FL |
| To hand over | Pipe-delimited load file, Python interface script and Excel mapping workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **70 minutes**, so 94.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 65 minutes, 70 minutes, 1 hour 35 minutes) |
| Judges from other companies say | Kimi K3.1 Pro: 13 minutes; DeepSeek V4.1 Flash: 70 minutes; Muse Ember: 75 minutes |
| Mistakes that matter | **2** |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roger Patterson, Benchline Software  
> **To:** Thuy Castillo <thuy.castillo@palmettoaccessory.com>  
> **Cc:** Donna Chavez, Arthur Le  
> **Date:** Tuesday, February 17, 2026, 8:52 AM  
> **Subject:** Sign-Off Control: need your interface package by noon Thursday
>
> Thuy,
>
> Test load is Friday morning, so I need Palmetto's side of the interface by noon Thursday, Feb 19. Three things:
>
> 1. **The first load file** (.txt), built to the PAI 4.2 spec from the Feb 13 exports. As-of date is Feb 13. The import takes the whole file or none of it, so check it against the spec before you send it.
>
> 2. **The script that builds it** (Python, .py). This is what Arthur schedules on PAO-INT01 every night, so it has to take the folder and as-of date when it's run. If something is wrong it should stop with a clear message, not write a bad file.
>
> 3. **The mapping workbook** (.xlsx), so Donna and I can see how the three systems line up:
>    - field map: every field in the spec, where it comes from, and what you do to it
>    - code maps: cost center to shop, job code to role
>    - ID crosswalk: one row per person in the file, with employee number, Benchline user ID, CourseLedger login(s), and how you matched them
>    - leftovers: every Benchline login that isn't going in the file and why, plus anyone Donna needs to look at before March 2
>
> Arthur's exports, Donna's matrix, our spec and the kickoff notes are attached. The notes have everything we settled on the 5th. Work from those and don't reopen it.
>
> On Friday I'll load your file as is. If it goes in clean, we're on for March 2.
>
> Roger Patterson  
> Implementation Lead, Benchline Software
>
> **Attachments:**  
> harborhr_employees_20260213.csv  
> courseledger_completions_20260213.csv  
> benchline_users_20260213.csv  
> QF-145-12_RevF_Authorization_Matrix.xlsx  
> Benchline_PAI_File_Spec_4.2.pdf  
> Kickoff_Notes_2026-02-05.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Benchline\_PAI\_File\_Spec\_4.2.pdf](inputs/Benchline_PAI_File_Spec_4.2.pdf) · PDF, 8 KB
- [Kickoff\_Notes\_2026-02-05.docx](inputs/Kickoff_Notes_2026-02-05.docx) · Word document, 38 KB
- [QF-145-12\_RevF\_Authorization\_Matrix.xlsx](inputs/QF-145-12_RevF_Authorization_Matrix.xlsx) · Excel workbook, 10 KB
- [benchline\_users\_20260213.csv](inputs/benchline_users_20260213.csv) · CSV table, 11 KB
- [courseledger\_completions\_20260213.csv](inputs/courseledger_completions_20260213.csv) · CSV table, 312 KB
- [harborhr\_employees\_20260213.csv](inputs/harborhr_employees_20260213.csv) · CSV table, 31 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_pai.py](output/build_pai.py) · Python code, 37 KB
- [PAI\_MIA1\_20260213.txt](output/PAI_MIA1_20260213.txt) · text, 24 KB
- [PAI\_MIA1\_Mapping\_Workbook.xlsx](output/PAI_MIA1_Mapping_Workbook.xlsx) · Excel workbook, 41 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Roger,
>
> The load file, the script and the mapping workbook are ready for Friday. I checked the file against PAI 4.2 and found no faults. I also recalculated every authorization with separate code, and all of them matched.
>
> **The file:** 177 people (168 existing logins, 9 new) and 174 authorizations (158 current, 16 lapsed). The hash total is 17877189. Six logins belong to former employees and will close. Eleven of the 179 Benchline logins stay out: six agency, three shared terminals, the auditor and your support login.
>
> **Questions for Roger**
> 1. Does the import accept status T for a login that is already closed? Your export has no open/closed flag, so the script sends those six every night they are still listed. If the import rejects them, every load after the first will fail.
> 2. What happens when someone stamps a step that has no authorization code? Rev F has no codes for machining, plating, paint, teardown or auditing, and 21 stamp holders there have no authorizations in the file.
>
> **For Donna** (details on the "For Donna" tab)
> - **RTS held back:** Marcus King and Carlos Betancourt have the training but no FAA certificate in HR.
> - **Already lapsed:** 11 people have at least one lapsed authorization.
> - **Lapsing February 28:** four more are current in this file but will lapse before go-live. They are Felicia Álvarez, José Rodríguez (101489), Keisha Urrutia (on leave) and Donna herself, whose IFN and RTS depend on her vision exam.
> - **Matched on name only:** eight logins had a blank or unknown badge. Please confirm each is the right person.
> - **Agency technicians:** all six hold stamps, and their authorizations have to be keyed into Benchline by hand.
> - **New technicians and inspectors:** five have no stamp number, and the file can't carry one.
>
> **For Arthur**
> - **Setup:** the Task Scheduler command is at the top of the script. It assumes the 01:00 exports carry that morning's date; if they carry the day before, use the alternative given there. I tested on Python 3.11, but not on PAO-INT01.
> - **When it stops:** it writes no file and lists the reasons. An untagged agency login, an unknown cost center or job code, or a drop of more than 10% from the last file will each stop it. Someone should check the log each morning.
> - **Access:** all 18 office logins load as read only, including Arthur's and Thuy's. If either of them administers Benchline, check that access after Friday's load.
>
> Files are in output/:
> - PAI_MIA1_20260213.txt
> - build_pai.py
> - PAI_MIA1_Mapping_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 70 minutes | 2 | 0 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The load file is sound and the script rebuilds it exactly, stopping clearly when inputs are missing. One teardown worker is missing from Donna's list, but four colleagues there already raise the same question. The mislabelled column changes nothing.
- **5 minutes** (counts). The load file follows the spec, and the script rebuilds it exactly. But Donna's list misses one stamp holder whose stamps could be refused from March 2. The mislabelled column heading changes nothing anyone does.
  - Add Osvaldo Valdés (teardown, stamp 255) to the list for Donna beside his four teardown colleagues, and change the row count from 59 to 60. (5 minutes)
- **5 minutes**. The load file follows the spec, and rerunning the script reproduces it exactly. The workbook covers everything asked, but Donna's list misses one stamp holder whose work could be refused on March 2.
  - Add Osvaldo Valdés (teardown, stamp 255) to Donna's list beside his four teardown colleagues, and correct the row count, so she decides about his stamp before March 2. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The list for Donna of stamp holders whose shop work has no authorization code leaves out Osvaldo Valdés (teardown, stamp 255). His only authorization is for forklifts. He belongs beside his four teardown colleagues, because his stamps could also be refused from March 2. *(missing)*

Slips that would do no harm:

1. The field map says its Required column is "as given in the spec", but the spec gives no required marking for header or trailer fields. Those nine Y entries are the author's own sensible assumption and should be labelled that way. *(fact or figure)*

The verdict: The load file follows the spec, its authorizations hold up when recalculated, and the script rebuilds it exactly and stops cleanly when an export is missing. The workbook is thorough, but its review list for Donna misses one teardown technician whose stamp could be refused.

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
| What it does best | The load file meets the spec, and the script rebuilds it exactly and stops with plain reasons when an input is missing or wrong. | The load file follows the spec, and the script rebuilds it exactly, checks it before writing and stops with clear reasons when inputs are wrong. | The load file is right: my separate recalculation matched all 174 authorizations and the hash total, and the script reproduces the file exactly. |
| What holds it back | Donna's list of stamp holders without a matching authorization misses one teardown technician, Osvaldo Valdés, whose stamps could be refused from March 2. | Donna's list of stamp holders with no authorization code omits one teardown technician, Osvaldo Valdés, whose stamps could be refused from March 2. | Donna's list of stamp holders with no authorization code for their shop work misses one teardown technician, Osvaldo Valdés, stamp 255. |
| Why this grade | All three pieces are ready to use. The file should load cleanly, the nightly script is well guarded, and the workbook flags people at risk before go-live. One missed name on a 59-row review list is a small loss. | All three pieces are usable as sent. I ran the script and it reproduced the load file exactly. The workbook warns Donna about far more than most would. One missed name is a real but small gap. | The all-or-nothing file should load cleanly, the nightly script stops safely with clear messages, and the workbook covers everything asked plus useful warnings. One missing name on a follow-up list is a small, easily fixed gap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The load file follows the spec, and my separate recalculation matched all 174 authorizations. The workbook is complete. The script stops on most bad inputs; it misses only exports cut cleanly between rows, which is rare, and its 10% limit is disclosed.
- **Nothing** (the middle answer). The load file is right: I recalculated every authorization and all matched. The script reruns cleanly, including a simulated second night, and catches most bad exports. Missing a neatly shortened export is an unlikely gap that good colleagues' scripts often have.
- **Nothing**. The load file is right: my separate recalculation matched all 174 authorizations, and the script rebuilds the file exactly. The workbook covers everything asked. The script misses only rare exports cut cleanly between rows; it catches most other faults.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **65 minutes**
  - Make the script compare each night's user list with the last good run and stop, naming the missing logins, if any have vanished; then test with a cut-off list. (40 minutes)
  - Replace the 10% allowance with a check that stops when the training export has fewer rows or lost records since the last good run, then test and update the instructions. (25 minutes)
- **70 minutes** (counts)
  - Make the script compare each night's Benchline user list with the previous one and stop, naming the missing logins, if any have vanished; test it and update the instructions. (45 minutes)
  - Extend that comparison to training records, stopping if any earlier completion or authorization has disappeared, however few; test with the shortened export and correct the 10% wording. (25 minutes)
- **1 hour 35 minutes**
  - Make the script compare each night's Benchline user list with the previous run, stop if known logins have vanished, and test it with shortened lists. (60 minutes)
  - Record the training export's row count each night, stop on any unexplained fall or lost authorizations, retest with rows removed, and correct the 10% wording in the instructions. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The nightly script misses a partly cut-off Benchline user list. With 99 of 179 logins it reported success but sent 61 existing users as new, some under different IDs. It should stop, since one bad record rejects the whole load. *(does not work)*
2. A slightly short training export also passes unnoticed. With the last 171 of 2,671 rows missing, the script reported success but dropped ten authorizations, because it only stops on a fall of more than 10%. Affected staff could not stamp work. *(does not work)*

The verdict: The first load file is correct: every person, login match and authorization checks out, and the workbook is thorough. The nightly script is less safe: if an export arrives partly cut off, it can write a bad file and report success.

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
| What it does best | The load file follows the spec and matching rules with no confirmed fault, and the delivered script rebuilds it exactly. | The load file follows the spec and kickoff decisions, reproduces exactly from the script, and handles rehires, name changes and lost badges correctly. | The load file is right: all 174 authorizations matched my independent recalculation, and all 153 required shop employees are included. |
| What holds it back | The nightly script can report success on partly cut-off user or training exports, sending existing users as new or dropping authorizations. | The nightly script can accept a cleanly shortened user or training export and report success, sending wrong new users or dropping authorizations. | The nightly script can accept a cleanly shortened login or training export and report success, sending wrong new users or dropping authorizations. |
| Why this grade | Friday's file looks ready to load, and the workbook shows Donna exactly who needs attention. The script stops on most bad inputs but misses some shortened exports, a gap many professionals would also leave. | Friday's file is ready to load, and the workbook and message flag the people and questions that matter. The script has many safety stops but misses some shortened exports, a gap most professionals would also leave. | Friday's file is correct, and the workbook gives Donna a clear list of people to fix before go-live. The script stops on most bad input but misses some shortened exports, a gap most professionals would also leave. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Feb 13 load file from the three exports, the matrix, the spec and the notes with my own code: byte-for-byte identical to PAI\_MIA1\_20260213.txt (177 P, 174 A, hash 17877189)
- Ran build\_pai.py on the inputs: it reproduces the submitted file exactly
- Compared all 177 crosswalk rows (IDs, badges, names, CourseLedger logins, match method) with my own matching: no differences
- Checked the cost center and job code maps and their people counts: all correct
- Checked the For Donna tab: RTS held back, 11 lapsed, 4 lapsing Feb 28, 8 name matches, 21 stamp holders without a code, agency expiries: all correct
- Checked the leftover logins: 11 of 179, types and reasons correct
- Script, simulated second night with EXT\_EMP\_NO filled and the 9 new IDs present: correct, 0 A actions
- Script, rehire after the first load, unknown cost center, and header-only export: handled correctly or stopped with a clear message
- Script, Benchline user export cut short at a line end (169, 149, 99 and 59 logins instead of 179), with the previous file in the folder: the first three wrote a bad file with exit 0; only the 59-login case stopped
- Looked at three of the page images (summary, crosswalk, For Donna): readable, nothing overlapping

Inspector 2:

- Ran build\_pai.py on the supplied inputs (on Python 3.13; 3.11 not available): output is byte-identical to the submitted load file.
- Rebuilt all authorizations with my own code from CourseLedger and matrix Rev F: 174 of 174 match on code, status, effective date and expiry date.
- Checked who is in the file: every active or on-leave person in cost centers 4300 to 4799 is there, and 168 C, 9 A, 6 T and 3 L are all correct. The 11 logins left out are the right ones.
- Checked every P record against HR: names and suffixes, shop, hire date, certificate number and supervisor all agree. New user IDs, including LVEGA2, follow section 6 of the spec.
- Recounted the trailer: 177 P records, 174 A records and hash total 17877189 are right.
- Checked the workbook: all 177 crosswalk rows, the cost center and job code counts, the tie-out figures I recounted and the leftover logins agree with the exports. The field map covers every field in the spec.
- Checked the For Donna tab: 2 RTS held back, 11 people lapsed, 4 lapsing February 28, 2 one course short, 8 matched on name, 5 new without stamps, 6 agency and 21 stamp holders with no code. All confirmed, including the causes and dates given for lapsed, expiring and agency people.
- Simulated the second night with EXT\_EMP\_NO filled and the new logins present: it ran clean with 177 people, 174 authorizations and no duplicate adds.
- Fed the script bad inputs: missing email, bad date, unknown status, pipe in a name, short HR export and short CourseLedger export. Each stopped with a clear message and no file.
- Changed a first name in Benchline so it no longer matched HR on a badge match: the script stops and asks for a correction. This is a cautious choice, does not occur in the supplied data, and stops applying to a login once EXT\_EMP\_NO is filled.
- Checked the figures and names in the message against the files: no errors found.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Kimi K3.1 Pro (Moonshot AI): 13 minutes**. The load file and script reproduce cleanly; only the workbook needs these two targeted corrections before Donna has a complete pre-go-live action list and the field map describes its assumptions accurately.
  - Add Osvaldo Valdés (101581/OVALDES, TDC, stamp 255, FLK only) to group 8 of “For Donna,” and change its row count from 59 to 60. (8 minutes)
  - Relabel the nine header/trailer Required=Y entries in Field map as the author's assumption, and correct the sheet's claim that they come from the spec. (5 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 70 minutes**. The load file and the mapping workbook are correct and could go to Roger, and the questions raised are the right ones. But the nightly script would write a corrupting file from a partly missing export, so it cannot go on the schedule yet.
  - Make the nightly script stop, with a clear message, when the Benchline user list is short, instead of loading existing people as new users under new IDs. (45 minutes)
  - Let the script stop when the training export loses rows (no authorization may vanish since the last file, not a 10% fall); check the HR export the same way. (25 minutes)
- **Muse Ember (Meta): 75 minutes**. Feb 13 load file and workbook are correct for Friday, but nightly script silently passes cut-off exports, creating duplicate logins and dropping authorizations. Fix that check before Arthur schedules it nightly.
  - Make the script stop without writing a file when Benchline, CourseLedger or HR export has lost whole rows since the previous night, however small the output change. (45 minutes)
  - Re-run the full Feb 13 exports and both cut-off cases, confirming the original load file is unchanged and each cut-off run stops with a clear message. (25 minutes)
  - Update the covering message and the script's help and comments, which still describe the old ten-percent drop check. (5 minutes)

After they looked for mistakes themselves:

- **Muse Ember (Meta): nothing**. Script reruns to the identical spec-compliant file, workbook ties to it and the exports, and leftovers/attention list are complete. It can be loaded Friday as submitted.
  - It found no mistake that matters.
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. The load file and script are correct and reproduce the 177-person file exactly. The workbook's 'For Donna' list omits one new login needing a stamp and misstates four people as not in the file.
  - Add Angela Cárdenas (101782, ACARDENAS) to the 'For Donna' group 6 new-login/stamp list with her DGS, FLK and KIT authorizations, and update the '59 rows' count to 60. (10 minutes)
  - Change the 'Not in file' entries for Marcus King, Carlos Betancourt, Devon Valdés and Hugo Gálvez so they show they are in the load file, matched or new ID. (5 minutes)
  - It found 2 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here |
|---:|:---|:---|:---|:---|
| 1 | An inspector of this study | The note says Required is "as given in the spec", and every H and T field is marked Y. The spec gives no Required value for header or trailer fields. The Y values are the author's inference and should be described that way. | no | **confirmed**: Spec sections 2 and 5 have only #, Field and Value columns. The note says Required is as given in the spec. Harmless, but untrue for H and T. |
| 2 | An inspector of this study | The list of stamp holders whose shop work has no matrix code leaves out Osvaldo Valdés (OVALDES, 101581), a Component Technician I in Teardown & Cleaning with stamp 255. He should be listed with the other Teardown & Cleaning stamp holders. The list appears to pick only people with no A record at all, so his forklift authorization hid him. | yes | **confirmed**: OVALDES holds stamp 255 in TDC and his only authorization is FLK. His four stamped TDC colleagues are in group 8; he is nowhere on the sheet. |
| 3 | DeepSeek V4.1 Flash | The list of new logins that need a stamp number from Donna omits Angela Cárdenas (101782, ACARDENAS, STR / STOR). She is the only new-ID person with current authorisations who was left out, so the list of 'anyone Donna needs to look at before March 2' is incomplete. | yes | **not confirmed**: None of the 14 existing Stores and Shipping users has a stamp number, including those with the same authorizations. A new shipping clerk needs none. |
| 4 | DeepSeek V4.1 Flash | The column says 'Not in file' for people who are in the load file, and contradicts itself for the same person: DVALDES and HGALVEZ are 'Not in file' in group 4 and 'In file, new ID' in group 6. MKING and CBETANCOUR (group 1) are also in the file (P records, status A) but marked 'Not in file'. What is not in the file is their authorisation. | no | **confirmed**: DVALDES and HGALVEZ read "Not in file" in group 4 and "In file, new ID" in group 6. The column switches between authorization and person. Wording only. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The load file PAI\_MIA1\_20260213.txt ends with the trailer T|177|174|17877189: 177 person records, 174 authorization records, and the sum of employee numbers as the hash total. With the header and trailer it has 353 records.
   - The work **agrees**
2. Person records: 168 with action C (existing Benchline logins matched to HR) and 9 with action A (shop employees with no login). By status: 168 active, 3 on leave (EHODGE, SSUAREZ, KURRUTIA) and 6 left.
   - The work **agrees**
3. Matching the 168 existing logins to HR: 160 by badge once leading zeros are removed, 5 by name because the Benchline badge is blank, and 3 by name because the badge is not in HR. Two badge matches (FELIX FRANCOIS and IVAN NGUYEN) land on an old terminated HR record and must be carried to the active rehire number.
   - The work **agrees**
4. The 9 new user IDs are OORDONEZ, ACARDENAS, VDELRIO, LVEGA2, SVEGA, FGERMAIN, DVALDES, TSINGH and HGALVEZ. Luis Vega gets LVEGA2 because LVEGA is already in the user table.
   - The work **agrees**
5. 11 Benchline logins stay out of the file: 6 agency technicians (ABOFILL, CFONTAINE, DPRYCE, MARCE, RCOLEMAN, YCORRALES) and 5 shared or support logins (AUDIT, BLSUPPORT, RECVDOCK, SHIPDOCK, TESTBAY1).
   - The work **agrees**
6. Six former employees still have open logins and go in with status T and no authorization records: HHERNANDEZ, MZAMORA, CTOLEDO, MLONDONO, KINFANTE and SFUENTES.
   - The work **agrees**
7. Of the 174 authorizations, 158 are current and 16 are lapsed on February 13, 2026, across 11 people. Eight of the current ones expire February 28, before the March 2 go-live: DCHAVEZ (IFN, RTS), FALVAREZ (HYD, TST, WHB), JRODRIGUE2 (WHB) and KURRUTIA (HYD, TST).
   - The work **agrees**
8. Marcus King (100292) and Carlos Betancourt (100423) have all the return-to-service training but no FAA certificate in HR, so no RTS record is sent and both names go to Quality.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [3468-everyday](../../../../grader-tests/3468-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
