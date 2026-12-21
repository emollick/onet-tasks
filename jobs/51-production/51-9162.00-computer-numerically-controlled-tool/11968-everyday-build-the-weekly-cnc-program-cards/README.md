# Build the weekly CNC program cards

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11968

> **O\*NET task:** Enter computer commands to store or retrieve parts patterns, graphic displays, or programs that transfer data to other media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Pull next week's released machining programs from the library, prepare memory card files for three milling machines, and fill in the operators' load sheets. |
|:---|:---|
| Employer (invented) | Atwells Sprinkler & Valve Co., Providence, RI |
| To hand over | Zip of card-ready NC program files and Excel load sheet workbook |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket NCP-2611 | Program transfer, Cell 4, Week 17**  
> Opened: Thursday, April 16, 2026, 7:20 AM  
> Requested by: Jennifer Drummond, Cell 4 Supervisor (jdrummond@atwellssprinkler.com)  
> Queue: NC Programming  
> Needed by: Friday, April 17, 2:00 PM
>
> Good morning!
>
> Could you please put together the program cards for Cell 4 for next week? It's the usual weekly pull for VM3, VM5 and VM7. Noah's Week 17 schedule is attached. The lathes and HM1 are on it too, but they're all set, so you can skip those.
>
> What I need back:
>
> 1. **WK17_CARDS.zip** with a VM3, a VM5 and a VM7 folder, each holding the files ready to copy to that machine's card or stick.
> 2. **NC-F07_WK17.xlsx**, our load sheet, filled in with one tab per machine. Jorge (VM3), Austin (VM5) and Anna (VM7) will each print theirs and work down it at the control, so it needs to tell them what to clear, what to load and what to leave alone.
>
> Robert exported the Cell 4 library and its index for you this morning, and Winona pulled the directories off all three controls just before first shift. I've asked everyone to leave control memory alone until the cards are in, so those listings will still be good on Friday. Linda's transfer procedure and a blank load sheet are in there too.
>
> VM3 is tight on memory again, so some older programs will have to come off to make room. We're still running the 4 inch seat rings on it, and that job carries into Monday.
>
> Jorge loads first thing Monday and the other two follow. Thank you so much for doing this every week. It makes Monday mornings so much easier down here!
>
> Jennifer
>
> Attachments:
> - CELL4_SCHEDULE_WK17.xlsx
> - NC_LIBRARY_INDEX_CELL4.xlsx
> - NCLIB_CELL4_EXPORT_2026-04-16.zip
> - DIR_VM3_2026-04-16.txt
> - DIR_VM5_2026-04-16.txt
> - DIR_VM7_2026-04-16.txt
> - NC-SOP-07_Program_Transfer.pdf
> - NC-F07_Load_Sheet_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CELL4\_SCHEDULE\_WK17.xlsx](inputs/CELL4_SCHEDULE_WK17.xlsx) · Excel workbook, 8 KB
- [DIR\_VM3\_2026-04-16.txt](inputs/DIR_VM3_2026-04-16.txt) · text, 3 KB
- [DIR\_VM5\_2026-04-16.txt](inputs/DIR_VM5_2026-04-16.txt) · text, 3 KB
- [DIR\_VM7\_2026-04-16.txt](inputs/DIR_VM7_2026-04-16.txt) · text, 2 KB
- [NC-F07\_Load\_Sheet\_blank.xlsx](inputs/NC-F07_Load_Sheet_blank.xlsx) · Excel workbook, 7 KB
- [NC-SOP-07\_Program\_Transfer.pdf](inputs/NC-SOP-07_Program_Transfer.pdf) · PDF, 4 KB
- [NCLIB\_CELL4\_EXPORT\_2026-04-16.zip](inputs/NCLIB_CELL4_EXPORT_2026-04-16.zip) · ZIP archive, 104 KB
- [NC\_LIBRARY\_INDEX\_CELL4.xlsx](inputs/NC_LIBRARY_INDEX_CELL4.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NC-F07\_WK17.xlsx](output/NC-F07_WK17.xlsx) · Excel workbook, 16 KB
- [WK17\_CARDS.zip](output/WK17_CARDS.zip) · ZIP archive, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jennifer, the Week 17 cards and load sheets are ready. Each tab prints on one page and runs clear, load, leave alone, with a few notes at the bottom for the operator.
>
> | Machine | Clear | Load | Already there, leave | Free after loading (characters) |
> |---|---|---|---|---|
> | VM3 (Jorge) | 9 | 12 | 4 | 6,293 |
> | VM5 (Austin) | 6 | 9 | 5 | 461,862 |
> | VM7 (Anna) | 4 | 9 | 6 | 999,954,307 |
>
> **Please sort out before Monday**
> - **VM5, O4231 (714-0231 OP10, Austin's first job Monday):** Someone edited this at the control. It shows the released version, D-03, but is 9 characters longer than the library copy. The procedure is to punch it out, clear it and load the library copy, so the edit won't be in what Austin runs. The directory doesn't show what changed. Please ask Austin, and have Linda look at the punched-out copy before he starts OP10.
> - **VM7, O14612 (760-0018 OP20, runs Thursday):** This one was also edited at the control, on the older G-01. The card has the released G-02. Linda should check whether the edit still matters before Thursday.
>
> **VM3**
> - **Seat rings:** The 4 inch program, O4044, matches the library. It stays put, and Jorge shouldn't clear or reload it.
> - **Making room:** Five programs not needed this week come off, oldest first: O0017, O4042, O4116, O4118 and O4117. These are a test cut, the 3 inch seat ring and the 8 inch clapper set.
> - **Punch out first:** O0017 isn't in the library, and O4042 was edited at the machine. Jorge needs to punch both out to HOLD before clearing them.
>
> **Also worth knowing**
> - **4 inch clapper:** The schedule calls for drawing rev F, but the programs are labeled E. That's correct: the library index says rev F was a marking note only.
> - **4 inch deluge cover, 731-0105:** VM5 stays on B-02. B-03 is still pending its first piece, so I left it off.
> - **Directory check:** Each sheet gives the program count and memory used to check before starting. If they don't match, stop and call NC Programming.
>
> I left "Prepared by" blank for a name, and dated the sheets 04/16.
>
> Files are in output/:
> - WK17_CARDS.zip
> - NC-F07_WK17.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every card file matches the released library version, and the clear, load and leave lists, counts and memory totals all check out. The blank "Prepared by" box changes nothing the operators do.
- **Nothing** (counts). I rebuilt all 30 card files from the library and they match exactly. The clear, load, leave and memory figures on every sheet are right. The blank "Prepared by" box changes nothing an operator does.
- **Nothing**. Every program file matches the released library version, and the clear, load and leave lists and memory totals check out on all three machines. The blank "Prepared by" box changes nothing the operators do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The 'Prepared by' box at the top of all three load sheets is blank, with no note that a name is still needed. The form was to come back filled in, so it should name the preparer or say it awaits one. *(missing)*

The verdict: The card files match the released library programs, and the sheets tell each operator correctly what to save, clear, load and leave, with memory totals that check out. The only gap is a blank 'Prepared by' box on each sheet, which does not affect Monday's loading.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 30 card files match the correct released library versions exactly, and the clear, load and leave lists and memory sums are right. | All 30 card files match the correct released library versions exactly, and every clear, load, leave and memory figure on the sheets checks out. | All 30 card files match the correct released programs, converted exactly as the procedure requires, and the clear, load and leave lists are right. |
| What holds it back | The "Prepared by" box is blank on all three load sheets, with no note that a name is still needed. | The "Prepared by" box is blank on all three load sheets, with no note that a name is still needed. | The "Prepared by" box is blank on all three load sheets, with no note that a name is still needed. |
| Why this grade | Every program, version, count and file format checked out. It caught programs edited at the machines, cleared just enough memory on VM3, and gave operators short, useful notes. Only a blank name box is missing. | Every program is the right version in the right format, and VM3 gets enough room without over-clearing. Programs edited at the machine are saved and flagged. Operators can work straight down the sheet; only a name is missing. | Every program, count and memory figure checks out, including three programs edited at the machines and the right ones cleared for room. Operators also get clear start and finish checks. Only a blank name box needs filling. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 30 program files match the released library versions, formatted correctly for each machine. The clear, load and leave lists, memory totals and save-first flags agree with the procedure. Edited programs are clearly flagged for follow-up.
- **Nothing** (counts). Rebuilding the card files from the library gave an exact match on all 30. The clear, load and leave lists, punch-out flags and memory totals also agree with the schedule, machine listings and procedure.
- **Nothing**. I rebuilt all 30 card files from the library and every one matched exactly. The clear, load and leave lists, counts and memory figures follow the procedure, and the two programs edited at the machines are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The cards hold exactly the right released programs, correctly prepared for each machine. The load sheets tell each operator accurately what to clear, save, load and leave, and the memory figures add up. Nothing wrong was found, and the two programs edited at the machines are clearly flagged.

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
| What it does best | Every card file matches the correct released library program, and every version, count and memory figure on the load sheets checks out. | All 30 card files match the released library versions exactly, and the clear, load and leave lists agree with the directories and the procedure. | Every card file is the right released version, correctly prepared, and the sheets catch all three programs edited at the machines. |
| What holds it back | "Prepared by" is left blank, and the operator notes print small at the bottom of each sheet. | "Prepared by" is left blank, and the one-page sheets print in rather small type for reading at the machine. | "Prepared by" is left blank, and the notes print small for someone reading them at a machine. |
| Why this grade | All 30 files were rebuilt from the library and matched exactly. It caught the three programs edited at the machines, cleared only what was needed, and warned about Monday's first job. Most people would slip somewhere. | Every file, count and memory total I checked was right. It caught the three programs edited at the machines, made room on VM3 by the rules, and told the supervisor what to settle before Monday. | I rebuilt all 30 card files from the library and each matched exactly. Character counts, clearing order and memory totals follow the procedure. The message flags the edited programs before Monday, which many busy programmers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Directory listings: program counts and character totals added up for VM3, VM5 and VM7 (41 / 56,607; 34 / 47,818; 32 / 37,606). All match the sheets.
- Schedule to library: picked the RELEASED version for each scheduled op, drawing rev and machine. All mains match, including 722-0110 rev F on the E versions and O4505 staying on B-02.
- Sub calls: traced every M98 and G65 call in each program, including O4323 calling O7210. Every sub needed is on the card or already at the control, and the 'Called by' entries are correct.
- Card files: rebuilt all 30 from the library masters under the SOP rules (header stripped, comments raised, DIA/DEG, LF or CR LF). All are byte-for-byte identical to the zip, with no extra or missing files, and the names are correct.
- Control against library by version and count: the edited programs are O4042 (+14), O4231 (+9) and O14612 (+22). All are flagged Y for punch-out, as is O0017, which is not in the index.
- VM3 make-room: replacements alone leave it over capacity. Clearing O0017, O4042, O4116 with O4118, then O4117, oldest first, is the shortest list that leaves 4,000 free. Result is 6,293 free, as stated.
- Section D formulas and after-load totals recalculated for all three tabs (57,707 / 50,138 / 45,693 used; 44 / 37 / 37 programs). All correct.
- Load sheets: run order, sub order, descriptions and notes checked against the SOP and the blank form, and the page images reviewed. Each tab is one readable page with no form text altered.
- Message: counts, run days, versions and explanations checked against the files. All are true.

Inspector 2:

- Worked out the release set from the schedule, index and SOP, following every M98/G65 call: 12 loads on VM3, 9 on VM5 and 9 on VM7. All match the submission.
- Built card-ready copies from the library masters (header stripped, comments upper-cased, Ø to DIA, ° to DEG, LF or CR LF by machine) and compared them byte for byte. All 30 card files are identical, with no extra or missing files and correct names.
- Compared the directories with the library by version and character count. Sections A, B and C are correct on all three tabs, including the same-version edit of O4231 (1,973 against 1,964).
- Checked the punch-out flags on every program to be cleared. Only O0017, O4042, O4231 and O14612 need a Y, and that is what the sheets show.
- Checked the VM3 make-room list. Replacements alone leave it 4,811 over capacity. Clearing oldest first, with mains and subs together, stops correctly at O4117 with 6,293 free.
- Recalculated the memory blocks and formulas. Free after loading is 6,293 on VM3, 461,862 on VM5 and 999,954,307 on VM7. The program counts after loading (44, 37, 37) are also correct.
- Checked Called by entries, run order of mains, sub order, versions, descriptions and character counts against the index and code. All are correct.
- Confirmed that every 8000 and 9000 series macro the week's programs call is already on its control.
- Checked the rev F clapper, the pending B-03 cover, the running O4044 job and the message's dates and counts against the inputs. All are true.
- Viewed the page images and converted the workbook to PDF. Each tab prints on one page, with nothing clipped or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VM3 card holds 12 files: mains O4110 (E-04), O4111 (E-02), O4320 (C-01), O4362 (D-02), O4113 (E-02), O4114 (E-01); subs O4112, O4115, O4321, O4322, O4323, O7210 (A-02). Found from the schedule, the RELEASED index rows and the M98 calls, including O7210 nested inside O4323. 722-0110 rev F uses the E-04 and E-02 programs, which are good for E and F.
   - The work **agrees**
2. VM5 card holds 9 files: mains in run order O4231 (D-03), O4232 (D-03), O4234 (C-02), O4512 (A-02), O4507 (D-01); common subs O7060, O7140, O7160 (all A-02) and O7213 (A-01). The pending O4505 B-03 is not sent.
   - The work **agrees**
3. VM7 card holds 9 files: mains in run order O14235 (B-02), O14236 (B-02), O14509 (C-01), O14612 (G-02), O14709 (A-01), O14710 (A-01); Haas common subs O07025 (A-01), O07080 (A-02), O07180 (A-01).
   - The work **agrees**
4. Already on control with matching version and count, so left and not on the card. VM3: O4044, O4361, O7212, O7215. VM5: O4233, O4505, O7040, O7210, O7212. VM7: O14237, O14610, O14611, O07060, O07210, O07212.
   - The work **agrees**
5. VM3 clear list: replaced numbers O4113, O4115, O4362, O7210, then oldest loaded for room O0017, O4042, O4116 with O4118, O4117. Clearing stops there: after O4116/O4118 the total would be 64,440, and after O4117 it is 57,707, under the 60,000 limit (64,000 less 4,000).
   - The work **agrees**
6. VM5 clears only the replaced numbers O4231, O4232, O4234, O4512, O7060, O7140. VM7 clears only O14235, O14236, O14612, O07080.
   - The work **agrees**
7. Punch out before clearing: O0017 on VM3 (not in the index), O4042 on VM3 (1,930 at control, 1,916 in library), O4231 on VM5 (1,973 against 1,964), O14612 on VM7 (1,925 against 1,903 for G-01). No other cleared program needs it.
   - The work **agrees**
8. Memory in characters, used now / cleared / loaded / used after / free after. VM3: 56,607 / 15,230 / 16,330 / 57,707 / 6,293. VM5: 47,818 / 10,215 / 12,535 / 50,138 / 461,862. VM7: 37,606 / 6,853 / 14,940 / 45,693 / 999,954,307. Card files drop the filing header, have capital ASCII comments and unchanged code, with LF endings for VM3 and VM5 and CR LF for VM7.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
