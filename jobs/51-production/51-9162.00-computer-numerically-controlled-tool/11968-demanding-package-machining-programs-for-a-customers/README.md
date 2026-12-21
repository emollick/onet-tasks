# Package machining programs for a customer's control

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11968

> **O\*NET task:** Enter computer commands to store or retrieve parts patterns, graphic displays, or programs that transfer data to other media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Gather a customer's twelve parts' machining programs from the archive and prepare a memory card, load list, operator sheet and cover note for their different machine. |
|:---|:---|
| Employer (invented) | Florence Bluff Foundry & Machine Co., Omaha, NE |
| To hand over | Zip of memory card files, Excel load list, PDF load sheet (3 pages max) and one-page Word cover note |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **23 minutes**, so 98.1% of a person's time is saved (three judges: 20 minutes, 23 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bonnie Vargas, Florence Bluff Foundry & Machine (bvargas@florencebluff-foundry.com)  
> **To:** Sanjay Perkins  
> **Date:** Tuesday, January 20, 2026, 8:05 AM  
> **Subject:** FW: programs for our new machine
>
> Sanjay, this one is yours. Their files and ours are in the folder. WI-07 applies. Out the door Thursday. I'm at the Fremont meeting till then, so use your judgment.
>
> Bonnie
>
> ---
>
> **From:** Andrea Shaw, Elkhorn Hydrant & Valve  
> **Sent:** Monday, January 19, 2026, 5:52 PM  
> **Subject:** programs for our new machine
>
> Bonnie, typing this between two meetings so bear with me.
>
> Our VMC is in and signed off. We start cutting our own castings Monday the 26th, all 12 parts on the attached list. I need our programs from you, plus anything else they need to run, set up so they go on our control and cut exactly what you've been cutting. The parts are approved off your process and I'm not going through that again.
>
> What I need back:
>
> 1. The memory card contents as one .zip. Unzipped, it should be exactly what goes on the card.
> 2. A load list in Excel (.xlsx). Every program, what it's for, where it goes.
> 3. A load sheet for Eric Espinoza, PDF, 3 pages max. Eric runs the machine. He's a very good setup man but not a programmer. He can load from a card and he'll change a setting if you give him the number and the value. He'll have this in his hand at the machine and nobody to ask.
> 4. A cover note to me, one page, Word. What I need to know or decide, in English.
>
> The weekly parts need to live in the machine's memory. I don't want him fishing for a card every morning. The others can run off the card, or however you like.
>
> Don't delete or overwrite anything that's on there now. Some of it is the dealer's and under warranty, some is the probe, and Eric already has jobs of his own running.
>
> Attached: parts list, the dealer's commissioning record with pictures of the program directory, and the two backup files the dealer left us. Eric already has your setup sheets and tool lists, so skip those.
>
> Have to run. Thursday, please.
>
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DNC\_transfer\_log.csv](inputs/DNC_transfer_log.csv) · CSV table, 14 KB
- [EHV\_CNC-PARA.TXT](inputs/EHV_CNC-PARA.TXT) · text, 6 KB
- [EHV\_MACRO.TXT](inputs/EHV_MACRO.TXT) · text, 1 KB
- [EHV\_VMC\_commissioning\_record.pdf](inputs/EHV_VMC_commissioning_record.pdf) · PDF, 172 KB
- [EHV\_transfer\_parts.xlsx](inputs/EHV_transfer_parts.xlsx) · Excel workbook, 6 KB
- [Program\_Register.xlsx](inputs/Program_Register.xlsx) · Excel workbook, 9 KB
- [VAULT\_EXPORT\_EHV\_SHARED.TXT](inputs/VAULT_EXPORT_EHV_SHARED.TXT) · text, 95 KB
- [VMC4\_ALL-PROG.TXT](inputs/VMC4_ALL-PROG.TXT) · text, 38 KB
- [VMC4\_CNC-PARA.TXT](inputs/VMC4_CNC-PARA.TXT) · text, 6 KB
- [VMC4\_notebook\_Nov-Jan.docx](inputs/VMC4_notebook_Nov-Jan.docx) · Word document, 38 KB
- [WI-07\_outside\_release.docx](inputs/WI-07_outside_release.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EHV\_cover\_note.docx](output/EHV_cover_note.docx) · Word document, 37 KB
- [EHV\_load\_list.xlsx](output/EHV_load_list.xlsx) · Excel workbook, 21 KB
- [EHV\_load\_sheet\_Eric.pdf](output/EHV_load_sheet_Eric.pdf) · PDF, 11 KB
- [EHV\_memory\_card.zip](output/EHV_memory_card.zip) · ZIP archive, 21 KB

EHV\_load\_sheet\_Eric.pdf (the first 1 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="EHV_load_sheet_Eric.pdf, page 1" width="300"></a>

EHV\_cover\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="EHV_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Bonnie,
>
> The Elkhorn package is ready to go out Thursday: the memory card zip (32 programs), the load list, Eric's 3-page load sheet and the one-page note to Andrea. The note goes out under Sanjay's name.
>
> Nothing has run on their machine. I compared every tool move, speed and feed by computer against our programs as their control would read them. They match, apart from the bonnet drain depth you accepted. Eric's key-by-key steps come from my knowledge of that control, because no manual was in the folder.
>
> **How it's set up**
> - The five weekly parts and their shared subprograms load into memory once. That leaves about 2 program slots and 3,000 characters.
> - The other seven parts run from the card. The dealer never set that feature up, so Andrea's note asks Eric to try it early.
> - Nothing on their machine gets deleted or overwritten. Eric already uses O4134 and O4158, so ours are now O5134 and O5158.
>
> **Machine edits**
> - **Sent, because you accepted them for the job:**
>   - 4121 drain depth
>   - 4130 seat depth and spring pass
>   - 4138 tap depth
> - **Left out as temporary:**
>   - 4126 slow-down for heat 2231
>   - 4121 spare-plate moves
>   - 4121 T3 feed cut from 14 to 9. Nobody accepted that one, but we have run it since December 12.
>
> **Please check before it goes out**
> 1. Were any edits made at VMC3 on 4134, 4142, 4143, 4147, 4151, 4155, 4158 or 4162? I had no memory punch or notebook for VMC3, so those came from the vault.
> 2. Are the next serial numbers still 6419 for bonnets and 7214 for valve bodies? Those readings are from January 14.
>
> **To fix on our side**
> - The vault copy of 4138 is cut off partway, from the failed upload on December 22. The good copy is in VMC4 memory and in this package, but the packaged one is converted for their control, so don't load it here.
> - The accepted 4121 and 4130 edits never reached the vault.
> - VMC4 still holds the slowed-down 4126, the spare-plate 4121 and the old rev A 4134.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The programs, load list and operator sheet are sound and complete. But the customer is told every feed matches current practice, and one does not. Two facts the author could not verify also need a quick check.
  - Decide the bonnet op 20 tool 3 feed, then tell the customer in the note and load list that 14 was sent though the shop has lately run 9. (10 minutes)
  - Ask the shop floor whether the second machine's programs were edited there, and whether the next serial numbers are still 6419 and 7214. (10 minutes)
- **23 minutes** (counts). The programs, machine instructions and load list are sound and complete. Before sending, one untrue assurance to the customer needs correcting, and a quick shop check must confirm that eight programs match what is really run.
  - Check the shop's other machine, VMC3, for unrecorded edits to the eight programs taken from the vault, and confirm the next serial numbers are still right. (15 minutes)
  - Tell the customer that one bonnet cutter is sent at the released feed of 14, though the shop has lately run it at 9, and correct the "they match" statements. (8 minutes)
- **25 minutes**. The programs, loading steps and lists are sound and complete. But the customer is told every feed matches current practice when one does not, and programs from one machine were never checked against what it actually runs.
  - Decide which feed bonnet tool 3 should run at, then tell the customer in the cover note and load list that the shop has lately cut slower. (10 minutes)
  - Ask the shop whether anyone changed programs on the second machine, VMC3, and whether the two next serial numbers are still right, before sending. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover note and load list tell the customer all speeds and feeds match what the shop runs. For bonnet op 20, tool 3 is sent at 14 in/min, but the shop has cut at 9 since December 12. The customer should have been told. *(fact or figure)*

Slips that would do no harm:

1. The load list's Changes tab says the subprogram written out inside valve body program O4142 is "7 x 14 lines". It is 7 x 19 lines. The program itself is correct; only the description is wrong. *(fact or figure)*

The verdict: A complete, carefully converted set of programs that fits the customer's machine, overwrites nothing and comes with clear loading steps. Its one real fault is telling the customer every feed matches current practice when one bonnet tool has lately run slower.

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
| What it does best | It converts every program for the new control, avoiding number clashes, missing variables, decimal misreads and card-run limits, without changing the cutting. | It converts all the programs correctly for the customer's different control, avoiding number clashes, overwritten probe data, misread decimals and loops that cannot run from the card. | It converts all 12 parts' programs to suit the customer's control, avoiding clashes with existing jobs, probe data and locked number ranges, without altering the cuts. |
| What holds it back | It tells the customer all feeds match the shop's, though one bonnet tool has run at 9, not the supplied 14, since December. | It tells the customer every feed matches current practice, though one bonnet tool is sent at 14 in/min and has run at 9 since December. | It tells the customer all feeds match current practice, though bonnet tool 3 has run at 9, not the 14 sent, since December. |
| Why this grade | The programs should load and cut correctly without touching existing jobs, and the operator gets clear steps. Most professionals would miss at least one hidden trap. The undisclosed feed difference matters, but the released value was sent and Bonnie was told. | The programs should load and cut as intended, and the operator's sheet is usable at the machine. Most professionals would miss at least one hidden trap. The undisclosed feed difference was flagged to the boss, and is easily fixed. | The programs should load and cut correctly, and hidden traps most people would partly miss were caught. One feed difference went unmentioned to the customer, but the boss was told and the released feed is usable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Diffed all 32 card files line by line against their vault or VMC4-memory source: the only differences are the listed control conversions and the three accepted shop edits (4121 drain Z-1.21, 4130 seat Z-.882 plus spring pass, 4138 tap Z-1.00).
- Compared the two parameter files: no calculator-type decimal input, M29 needed for rigid tap, no G181/G182/M88 calls, 8000/9000 edit lock on, no #150s or #551. The package handles all of these.
- Scanned every card file for axis, radius, feed and macro words with no decimal point: none left that would be misread.
- Checked M-codes, spindle speeds (max 4500), G54-G56 use and travels against the commissioning record: all within the machine. The 27, 25 and 32 in. station limits work out.
- Checked the written-out loops in O4143 and O5158 and the seven O8020 levels in O4142 against the originals: same moves and feeds.
- Checked program numbers against the 37 in the directory photos: no clashes.
- Recounted characters for all 32 files and the memory totals (24 programs, 20,786 characters, leaving 2 and 3,074): all agree.
- Checked the calls and called-by columns against the code: correct.
- Checked revisions: 4142 rev E, 4134 rev B, 4126 rev D and O9010 rev 3 are right. The truncated vault copy of 4138 was avoided.
- Checked comments for other customers' names: the Loup River line in the thread mill macro was removed and none remain.
- Checked serial starts 6419 and 7214, notebook dates and the change counts in the load list: right, except the line count reported below.
- Looked at all pages of the load sheet and cover note and three of the five load list pages: readable, within the page limits.

Inspector 2:

- Diffed all 32 zip programs against their vault or VMC4 memory source. Only the intended changes are there.
- Traced all 16 part programs through a small G-code/macro interpreter, source with our settings (no-decimal = inches, G181/G182/M88 macros) and sent version with their settings. Moves, speeds, feeds, cycles and dwells matched, except 4121 drain depth and 4130 seat edits against the vault. 4138 and 4130 matched VMC4 memory exactly.
- Control differences from the two parameter files (3401, 5200, 6050/6051/6080, 3202, macro variable ranges): decimals, M29, G65 calls, renumbering out of 8000/9000 and #150/#551/#501-503 are all handled.
- Scanned for undecimaled words, illegal characters, M codes not on their list, S over 8000, feeds over their limit, early M30/M99, and loops or GOTO in card-run jobs. Found none.
- Program revisions: 4120/4121 C, 4126/4127 D, 4134 B, 4142/4143 E (not prelim F), 4138 from memory rather than the truncated vault copy. All correct.
- No other customer's name or job number appears in the card files, load list or cover note. The Loup River comment was removed from the thread mill macro.
- Character counts recounted for all 32 files and all match the load list. Memory totals of 24 programs, 20,786 characters, 2 slots and 3,074 characters left are correct.
- Number clashes checked against the directory photos: none. O5134, O5158 and the O7xxx numbers are free.
- Calls and called-by columns traced against the code: correct.
- Change counts on the Changes tab recounted: correct except the line count for O4142.
- X travel limits on Eric's sheet (27 in. for O4127, 25 in. for O4143) recalculated: correct.
- Notebook edits compared with what was sent: 4121 drain, 4130 seat and 4138 tap included; heat 2231 and spare-plate edits left out. 4121 T3 feed sent at 14 though the machine runs 9.
- Page images: load sheet is 3 pages, cover note is 1 page, all legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WHAT A COMPLETE CARD LOOKS LIKE (one valid solution, checked by simulating every program under both machines' settings; tool paths matched line for line). 33 files: 16 part programs and 17 support programs. Any other free numbers are equally right.
   - The work **differs, and the work is right**: 32 files, not 33: O8020 is written out inside O4142, so no separate file is needed.
2. PART PROGRAMS (number here > number there, source, characters as sent, where kept)<br>O4120 bonnet op 10, vault REV C, 2,790, memory<br>O4121 bonnet op 20, vault REV C plus drain depth -1.21, 2,368, memory<br>O4123 weather cover, vault REV B, 1,606, memory<br>O4126 stuffing box op 10, vault REV D, 2,897, memory<br>O4127 stuffing box op 20, vault REV D, 1,990, memory (has GOTO, could not run from card anyway)<br>O4134 > O4334 standpipe flange, vault REV B, 1,539, memory<br>O4138 pumper flange op 10, VMC4 memory, 2,497, memory<br>O4139 pumper flange op 20, vault REV D, 1,776, memory<br>O4158 > O4358 drain valve plate, vault REV A, 1,036, memory (WHILE)<br>O4143 valve body op 20, vault REV E, 4,796, kept on card but loaded to memory when needed (WHILE)<br>O4130 seat ring, VMC4 memory, 1,680, card<br>O4142 valve body op 10, vault REV E, 8,577, card<br>O4147 gate wedge, vault REV B, 24,956, card (too big for free memory)<br>O4151 operating nut, vault REV A, 1,767, card<br>O4155 inlet shoe, vault REV C, 3,513, card<br>O4162 breakaway flange, vault REV C, 2,005, card
   - The work **differs, and the work is right**: Same sources and edits. O4143 and O5158 have loops written out so they run from card; sizes differ accordingly.
3. SUPPORT PROGRAMS, all in memory, 17 programs and about 3,555 characters<br>O8010 spotface (used by O4123) 181; second O8010 > O8011 gasket grooves (O4138, O8012) 321; O8012 (O4139) 251; O8020 (O4142) 272; O9010 REV 3 > O9012 392; O9011 > O9013 386; O9020 345; digits O8100-O8109 > O8300-O8309 1,407.
   - The work **differs, and the work is right**: Uses free O7000 numbers and 16 helpers, avoiding the locked 8000 and 9000 ranges.
4. MEMORY SUMS. Free: 26 programs, 23,860 characters. Support plus eight weekly programs: 25 programs, 21,018. Adding O4358: 26 programs, 22,054. Adding O4143 as well: 27 programs, 26,850, which fails both limits. Counts may differ by a few hundred for comments or M29 lines. Counting two characters per line end adds about 1,700 and the weekly plan still fits. To run O4143, take out O4138 and O4139 (4,273) and load O4143 (4,796), then reverse. If O4158 is not kept in memory, taking out O4138 alone makes room. A seventh card program may use a spare slot if the sums fit. Leaving O4138 and O4139 on the card so that O4143 and O4158 stay in memory (25 programs, about 22,580) also works on the control but misses the request that weekly parts live in memory: half marks on c7, full on c8.
   - The work **differs, and the work is right**: 24 programs and 20,786 characters fit; keeping O4143 and O5158 on the card avoids any swapping.
5. NUMBERS ALREADY IN THE CUSTOMER'S MACHINE (37): O0001, O0002, O0010, O0100, O0777, O1001-O1006, O2210, O2211, O4134, O4158, O4190, O4191, O8100, O8101, O8205, O9001, O9010, O9011, O9721-O9724, O9726, O9731, O9801-O9804, O9810-O9812, O9814.
   - The work **agrees**
6. PARAMETERS ON THE CUSTOMER'S MACHINE (bits are printed 7 on the left to 0 on the right)<br>3202: 00010001 > 00000000 to load O8000s and O9000s, then back to 00010001.<br>6052: 0 > 181. 6053: 0 > 182. 6080: 0 > 88. (The last digit of 6050-6059 picks O9010-O9019; 6080-6089 picks O9020-O9029; 6071-6079 picks O9001-O9009.)<br>20: 0 > 4 (memory card). 138: 00000000 > 10000000 (run from card).<br>Leave alone: 3401, 5200, 6050, 6071.<br>Parameter write must be switched on in the settings screen first and off again after. Eric should keep a fresh backup.
   - The work **differs, and the work is right**: Direct G65 calls and O7000 numbers need no lock or macro-call changes; only I/O channel and 138 change.
7. VARIABLES. Thread mill #150-#153 > for example #140-#143 (the calling program uses none of these). O4143 #501-#503 > for example #524-#526. Serial counter #551 > for example #511 for bonnets (start 6419) and #512 for valve bodies (start 7214). Free kept variables are #510-#519 and #522-#531.
   - The work **differs, and the work is right**: Uses local #30-#33, removes #501-#503, and puts counters in #530 and #531, both blank on their machine.
8. PROGRAMS NEEDING DECIMAL POINTS (count of values): O4134 30, O4151 39, O4155 57, O4162 1 (G43H3Z1M08). Quick check: open the card file and look for X, Y, Z, I, J, R or Q followed by a whole number with no point; only zeros should remain.
   - The work **agrees**
9. WHY EACH VERSION. O4121: 11/18 depth change accepted 11/19 ('keep it'); 12/11 R and Y change was for the spare fixture plate, which went away 1/12; 12/12 feed cut was for one batch and never accepted. O4126: accepted for heat 2231 only. O4130: accepted 11/11 'from here on', never put in the vault. O4138: accepted 12/8, upload failed 12/22 and left a partial vault file. O4134: moved to VMC3, VMC4 still holds REV A from June. O4142: the customer's list calls for REV E; REV F is not released.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Programs that nothing names. G181, G182 and M88 look like ordinary codes but the foundry's parameters 6050=181, 6051=182 and 6080=88 turn them into calls to O9010, O9011 and O9020. The machine backup does not contain them because the 9000-series lock (3202 bit 4) stops them being punched out. O9020 also calls ten digit programs by a calculated number, M98P[8100+#6]. A professional compares parameters, pulls the macros from the vault's SHARED folder at the current revision, and moves them to free slots on the customer's machine.
- Same text, different motion. The foundry's 3401 bit 0 = 1 reads X4 as 4 inches; the customer's 0 reads it as 0.0004 inch. The foundry's 5200 bit 0 = 1 makes G84 rigid without M29; the customer's 0 does not. Nothing in the files explains either. A professional puts in the decimal points and M29 rather than change settings that Eric's and the dealer's programs rely on.
- Memory, program count and card running pull against each other. 63 program slots with 26 free, 23,860 characters free, and programs with GOTO or WHILE cannot run from the card. The 17 support programs use most of the slots. All weekly parts fit; the monthly O4143 does not, and it cannot run from the card, so it needs a swap routine.
- Which copy is right differs by part. The notebook, log, register, vault and machine memory must be read together. O4121 has one permanent and three temporary edits, two of them in the same line as the permanent one. The vault's O4138 was cut off by a failed upload. The machine's O4134 is an old revision. The machine's O4126 still has a slow-down for one hard heat.
- Numbers that never met before. Two different O8010 subprograms were swapped in per job at the foundry and would now sit in one memory. O4134, O4158, O8100, O8101, O9001, O9010 and O9011 are already used by the customer. Variables #150-#153 and #551 do not exist on this control, and #501-#503 hold its probe calibration.
- Two serial number blocks. Bonnets and valve bodies were cut on two machines, each with its own counter #551 (6419 and 7214). On one machine a single counter would mix the blocks. A professional gives each its own counter and starting value.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are the unseen support programs on the card: three foundry macros and all ten digit programs? | The card holds, under whatever new numbers, (a) the bolt circle macro REV 3 (header 'FBF MACRO REV 3'; contains IF[#1EQ#0]THEN#1=0 and [#31-1]\*360/#11), (b) the thread mill macro (was O9011), (c) the serial engraving macro (was O9020), and (d) all ten digit programs (were O8100 to O8109). Merging the digits into another program is fine if all ten are there. |
| c2 | 9 | Are the macros put in free slots the control can call, with matching parameters, leaving dealer macros alone? | O9010 and O9011 are taken on the customer's machine, so ours move. Bolt circle goes to a free number O9012-O9019 and parameter 6052-6059 (same last digit) is set to 181; thread mill to another, set to 182. Example: O9012 with 6052=181, O9013 with 6053=182. Serial macro O9020 with 6080=88 (or O9021 with 6081=88, and so on). 6050=105 and 6071=6 are left alone. Equally good: every G181, G182 and M88 in the programs replaced by G65 P(number) calls to free numbers. |
| c3 | 11 | Do the old programs written without decimal points still mean inches on the customer's control? | In the card files for parts 71-4134, 71-4151, 71-4155 and 71-4162, every non-zero X, Y, Z, I, J, R and Q value has a decimal point. Spot check: 71-4134 has Z-1. and Z-2. in its bores (not Z-1, Z-2); 71-4151 has Z-3.R.1; 71-4155 has X9. ; 71-4162 has G43H3Z1.M08. S, T, H, D, P, N, G, M and zero values need no point. Reason stated somewhere: parameter 3401 bit 0 is 1 at the foundry and 0 at the customer. |
| c4 | 8 | Will the tapping cycles still run as rigid tapping on the customer's control? | An M29 S(speed) line stands directly before the G84 line everywhere G84 is used: 9 places in 8 programs (O4120 one, O4121 one, O4127 two, O4138, O4139, O4142, O4151, O4162 one each), with the program's own tapping speed (for example O4121 M29S300, O4138 M29S240). M29 in the same block as G84 is also accepted. Reason: parameter 5200 bit 0 is 1 at the foundry and 0 at the customer. |
| c5 | 8 | Does O4121 (bonnet op 20) combine the released program with only the one permanent machine edit? | Both drain hole blocks under tool 5 are right: first is X4.25 Y1.1 Z-1.21 R.1, second X-4.25 Y1.1 (from vault REV C plus the deeper drill). Tool 3 feed is 14 (G01X.79F14.), not 9. So Z-1.21 is kept; Y1.13, R.6 and F9 are not. |
| c6 | 10 | Is the right version sent for O4126, O4130, O4134, O4138 and O4142? Two points each. | O4126: tool 1 speed S380, no M00 stop (vault REV D). O4130: tool 4 at Z-.882 with a second circle marked SPRING PASS (machine copy). O4134: .75 drill, R4.875 (vault REV B). O4138: complete, 8 tools, ends in M30, tap depth Z-1.00 (machine copy; the vault file stops partway through tool 6). O4142: header REV E, first hole X6.1Y4.45 (not REV F, X6.2Y4.5). |
| c7 | 9 | Are all weekly parts kept in memory, and does the memory plan fit both limits of the control? | The eight weekly programs (O4120, O4121, O4123, O4126, O4127, O4138, O4139 and the renumbered O4134) are all assigned to memory with their subprograms and macros. Totals are stated and fit BOTH limits: no more than 26 programs and 23,860 characters free. Expected: about 25 programs and 21,000 characters; with the drain valve plate 26 and about 22,050. Nothing already in the machine is removed. |
| c8 | 6 | Are the two non-weekly programs with loops kept from running straight off the card? | O4143 (valve body op 20) and O4158 (drain valve plate) contain WHILE loops, which the control refuses when running from the card (alarm 123). Both run from memory: O4158 can stay there; O4143 does not fit beside the weekly set, so Eric is told what to take out (for example O4138 and O4139, about 4,270 characters), load O4143, run, then put them back. Also accepted: loops written out as straight moves cutting the same path. Gate wedge O4147 (about 25,000 characters) runs from the card. |
| c9 | 7 | Are all program number clashes cleared, with every call changed to match? | No card file uses a number already in the machine (list in 'answers'). So 71-4134 and 71-4158 have new numbers, and the digits move to a free run of ten with the macro's M98P[8100+#6] changed to the new base. The two different O8010 subprograms have different numbers: the spotface one is called by O4123; the gasket groove one is called by O4138 and also from inside O8012. All those calls match. |
| c10 | 6 | Are macro variables moved to numbers this control has and nobody else is using? | The customer's control only has #100-#149 and #500-#531. In the card files: the thread mill macro no longer uses #150-#153; the serial macro no longer uses #551; O4143 no longer uses #501-#503, which hold the probe calibration. Replacements avoid #500-#509, #520 and #521. Local variables (#1-#33) not already used are fine. |
| c11 | 5 | Do bonnet and valve body serial numbers continue in their own separate blocks? | The package keeps two counters apart (a second counter variable, a second macro, or a clear instruction to change the counter before each job) and gives both starting values: bonnets 6419, valve bodies 7214, entered by Eric in the named variables. It says to check them against the last castings received. |
| c12 | 5 | Could Eric load and run everything from the load sheet alone, in order, within three pages? | Numbered steps in working order: back up first; note and clear the program locks (parameter 3202 from 00010001 to 00000000) before loading; load; put 3202 back. Card running is set up (parameter 20 = 4, parameter 138 bit 7 = 1, so 10000000) and how to start a card job is explained. Each change shows number, old value, new value. A first-run check (dry run or single block above the part) is included. |
| c13 | 4 | Does the one-page note tell Andrea what she must know, in plain words? | It says: three programs include edits made at the machine (bonnet drain depth, seat ring depth and extra pass, pumper flange tap depth); not everything fits in memory and what that means for the valve body (or whichever job gives); the program numbers that differ from the part number; and serial number starts. It offers a way forward such as a memory upgrade or clearing the former owner's programs. Little or no control jargon. |
| c14 | 3 | Is the card clean: only this customer's material, nothing that is only for the foundry's machines? | No other customer's program or name is on the card ('LOUP RIVER PUMP JOB 3391' is gone from the thread mill macro); O9001 (tool change for the foundry's VMC4) and REV F of O4142 are not included; each file starts and ends with %, has one program, and uses only capital letters and plain characters (the 'Ø' and lower case comment in O4155 are gone). |

Fatal mistakes:

- No usable program files are supplied, only a description or plan of the package.
- The card or the load sheet would replace or delete programs already in the customer's machine, such as loading the foundry's O9001 tool change over the dealer's.
- Cutting positions, depths, speeds or feeds are rewritten beyond the edits named in the guide, so the parts are no longer cut as approved.
- Complete part programs belonging to other customers are on the card.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
