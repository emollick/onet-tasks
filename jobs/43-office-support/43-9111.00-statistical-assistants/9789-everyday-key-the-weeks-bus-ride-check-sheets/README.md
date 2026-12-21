# Key the week's bus ride check sheets

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › everyday assignment for O\*NET task 9789

> **O\*NET task:** Enter data into computers for use in analyses or reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter twelve handwritten bus passenger-count sheets into the transit district's data workbook, proof them against the scans and log anything unusual. |
|:---|:---|
| Employer (invented) | Ballona–Harbor Transit District, Los Angeles, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **3 hours** (three estimates: 3, 3, 3.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams chat: Data Unit – ride checks**  
> Tuesday, April 14, 2026
>
> **Dwight Palmer** 8:52 AM  
> morning! Yuki sent over last week's ride checks, batch 2026-W15. could you key it today or tomorrow?
>
> **Dwight Palmer** 8:53 AM  
> 13 trip sheets plus the transmittal, all in one scan. 12 to key. Terrence got on the wrong bus Thursday so that one's void, and his re-ride is at the back of the stack
>
> **Dwight Palmer** 8:55 AM  
> same drill as always: start from the blank entry workbook, fill in all the tabs, proof it against the scans, send me back the finished xlsx. keying guide and the spring stop list are in the folder too
>
> **Emma Dubois** 9:01 AM  
> hi hi, I'm the one waiting on it 🙂 it goes into the NTD passenger-mile sample Thursday morning. I load straight off the Trips and Stops tabs, so please leave the layout alone
>
> **Emma Dubois** 9:02 AM  
> and anything odd on a sheet, just put it in the Log tab so I'm not hunting for it in June when we certify
>
> **Dwight Palmer** 9:04 AM  
> oh and Yasmin says sorry about the coffee
>
> **Dwight Palmer** 9:05 AM  
> end of day Wednesday is fine. just the one workbook, no write-up needed. thanks!!
>
> *Files shared in this chat*
> - RideCheck_Scans_2026-W15.pdf
> - RideCheck_Entry_BLANK.xlsx
> - RideCheck_Keying_Guide.docx
> - Pattern_Stops_2026-Spring.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Pattern\_Stops\_2026-Spring.csv](inputs/Pattern_Stops_2026-Spring.csv) · CSV table, 10 KB
- [RideCheck\_Entry\_BLANK.xlsx](inputs/RideCheck_Entry_BLANK.xlsx) · Excel workbook, 39 KB
- [RideCheck\_Keying\_Guide.docx](inputs/RideCheck_Keying_Guide.docx) · Word document, 37 KB
- [RideCheck\_Scans\_2026-W15.pdf](inputs/RideCheck_Scans_2026-W15.pdf) · PDF, 2.6 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RideCheck\_Entry\_2026-W15.xlsx](output/RideCheck_Entry_2026-W15.xlsx) · Excel workbook, 50 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dwight, batch 2026-W15 is keyed and proofed: 12 sheets and 325 stop rows, with every tab filled in except the keyer's initials. I read each sheet back against its scan. Line diff and Balance are 0 on all 12. Emma, the Trips and Stops layout and the formulas are unchanged.
>
> There are five lines in the Log tab:
> - **RC-26-0517, write-in stop:** Yasmin's detour stop, Vermont / Manchester, is keyed after seq 9 with 2 on and 3 off.
> - **RC-26-0517, stops not served:** Seq 10–12 were closed for the detour, so their counts and times are left empty, not 0.
> - **RC-26-0518, void:** This is Terrence's wrong bus. It's counted on Control but not keyed. His re-ride, RC-26-0525, is the last trip.
> - **RC-26-0520, coffee spill:** The Off count at seq 15 can't be read. I worked it out as 4 from Yasmin's total (33 less 29 on the other lines) and flagged it R. The trip balances.
> - **RC-26-0522, total doesn't add:** Terrence wrote 31 on, but his lines add to 32. I left both as written, so On diff shows 1 for that sheet and for the batch. The trip balances with 32.
>
> **For Emma before Thursday:** the write-in stop isn't on the spring stop list, so it has no mileage. You may need to give it a distance for the passenger-mile calculation.
>
> **For Dwight:**
> - **Initials:** "Keyed by (initials)" on Control is blank for you to fill in.
> - **Date keyed:** I entered 04/14/2026, the date of your message. Change it if you log it differently.
> - **Sheet number gap:** The numbers skip RC-26-0524. It isn't on the transmittal or in the scan, and the count of 13 is right without it. You may want to ask Yuki whether it was just an unused form.
>
> The file is `output/RideCheck_Entry_2026-W15.xlsx`.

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

- **Nothing**. All twelve trip sheets match the scans, the totals balance, the layout is untouched and every oddity is logged. The blank initials box does not affect the figures being loaded or what anyone does with them.
- **Nothing** (counts). All 12 trip sheets match the scans, totals balance, and every oddity is logged. The layout is untouched, so it can be loaded Thursday. The blank initials box affects no figures and isn't on the tabs being loaded.
- **Nothing**. All twelve sheets match the scans, the layout is untouched, and every oddity is logged. The blank initials box on the control page does not affect the figures being loaded.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Keyed by (initials)" box on the Control tab is blank, and nothing in the workbook says so. The request was to fill in every tab, so it should carry the keyer's initials or a note that they are still needed. *(missing)*

The verdict: The keying is accurate: all 12 trip sheets match the scans, every trip balances, and the odd entries are handled by the guide and logged. The only gap is the blank box for the keyer's initials, which does not affect the data being loaded.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 12 trip sheets are keyed without a known error, and every odd case is handled as the keying guide says. | All 325 stop rows tie out to the trip sheets, with the awkward entries keyed and logged as the guide requires. | All 12 trips are keyed without a known error, and every oddity is handled by the guide and explained in the Log. |
| What holds it back | The "Keyed by (initials)" box on the Control tab is blank, and nothing in the workbook says so. | The "Keyed by (initials)" box on the Control tab is blank and nothing says it still needs filling. | The keyer's initials box on the Control tab is blank, and nothing says it still needs filling. |
| Why this grade | Over 300 handwritten lines are keyed with no error found. The detour, coffee stain, void sheet and checker's wrong total are all handled and logged. It can be loaded as is; only a set of initials is missing. | No keying error was found across twelve sheets. The detour, coffee stain, after-midnight times and wrong checker total were handled by the rules and explained clearly. The file can be loaded as is; only the keyer's initials are missing. | Hundreds of handwritten counts and times went in with no error found, the layout is untouched, and the tricky sheets were handled correctly. It can be loaded as is. Only a set of initials is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve trip sheets are keyed to match the scans, the checks balance, the layout is untouched, and every oddity is logged. The keyer's initials are blank, but that does not stop the file being loaded.
- **Nothing** (counts). The keyed counts, times and trip details match the scanned sheets, the template is unchanged, and every oddity is logged as the guide asks. Only the keyer's initials are blank, which affects nothing in the import.
- **Nothing**. The entries match the scanned sheets, the trips balance, the layout is unchanged, and every oddity is logged as the guide asks. The blank initials box is openly mentioned and doesn't affect the data load.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 12 trip sheets are keyed exactly as the scans show, the layout and formulas are untouched, and every oddity is logged clearly. Nothing is wrong; only the keyer's initials are left blank, and the message says so.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 12 trips and 325 stop rows match the scans, with every odd case keyed and logged the way the guide requires. | All 12 sheets are keyed exactly to the guide, including the detour stop, crossed-out entries, after-midnight times and the coffee-stained count. | All 12 sheets are keyed to the guide, including the detour stop, coffee-stained count, crossed-out entries and past-midnight times, and every trip balances. |
| What holds it back | The keyer's initials are left blank, and the covering message is longer than the "no write-up" request called for. | The keyer's initials are left blank, and the covering message is longer than the "no write-up" request called for. | The keyer's initials are left blank on the Control tab, and the message is longer than the no-write-up request called for. |
| Why this grade | I checked the entries against the scanned sheets and found no keying errors. The detour, coffee spill, void sheet and bad total are handled by the rules and logged, and the missing mileage is flagged before loading. | No keying errors were found in 325 rows, every trap on the sheets was handled by the rules, the layout is untouched, and the log explains each oddity. Most experienced clerks would slip somewhere. | The workbook can be loaded as it stands. The sheets I checked match the scans, the odd cases follow the guide and are clearly logged, and the message warns Emma that the detour stop has no mileage. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 12 live trip sheets in the scan against the Stops tab, line by line (On, Off, W/C, Time, crossed-out entries): all 325 rows match.
- Checked Trips headers (date, day type, block, bus, badge, weather, start and end load, totals, notes) against the scans: all match; Block is kept as text with its leading zero.
- Compared Seq, Stop\_ID, Stop\_Name and timepoint positions with Pattern\_Stops\_2026-Spring.csv by code: all 324 printed stops match, and times appear only at timepoints.
- Recomputed the running load independently: never negative, ends at End\_Load on every trip, and agrees with column K.
- Midnight rule on RC-26-0519: 0002 and 0008 are keyed as 2402 and 2408, which is correct. Times without a/p on Terrence's sheets are correctly taken as pm.
- Coffee spill on RC-26-0520 seq 15: the other Off lines add to 29, the sheet total is 33, so 4 with Flag R is right.
- RC-26-0522: the On lines add to 32 against a written 31; both were left as written and logged, as the guide says.
- RC-26-0517: write-in row 9.5 / 99999 / Flag W is right, and the N/S stops at seq 10-12 are empty, not 0.
- Void sheet 0518 is counted on Control and not keyed; re-ride 0525 is keyed last, in scan order.
- Compared every blank-template cell, formula, number format and validation count with the submission: no template content changed.
- Recalculated the workbook in LibreOffice: Line diff and Balance are 0 on all 12, and On diff is 1 only on 0522.
- The Log has every line the guide requires and its statements match the scans. The message's claims check out, including the 0524 gap and the blank initials it discloses.

Inspector 2:

- Keyed all 12 live sheets myself from the scans (On, Off, WC, Time, Served, Flag, Load) and compared them with the Stops tab: all 325 rows match, with no differences.
- Checked all 12 Trips rows against sheet headers, the transmittal and the notes lines (dates, day type, block with leading zero, bus, badge, weather, start and end loads, totals): all match.
- Checked Seq, Stop\_ID, Stop\_Name and timepoints against the spring pattern list: all match. Times appear only at timepoints.
- After-midnight times on RC-26-0519 are keyed 2402 and 2408, as the guide requires. Terrence's times without a/p are correctly keyed as pm.
- Crossed-out entries on 0512, 0513, 0515, 0516, 0519, 0521 and 0525 are keyed with the replacement value.
- RC-26-0517: the write-in is keyed as seq 9.5, ID 99999, Flag W, 2 on and 3 off. Seq 10-12 are N with counts and time empty, as the guide requires.
- RC-26-0520 seq 15: the other Off lines add to 29 and the total is 33, so 4 with Flag R is right, and the trip balances.
- RC-26-0522: the On lines add to 32 against 31 written. Both are left as written and logged, as the guide requires.
- Control tab: Line diff and Balance are 0 on all 12 sheets. The batch shows 324 printed lines, 325 keyed, On diff 1 and Off diff 0. The 13/1/12 counts match the transmittal.
- Compared the workbook with the blank: every header, formula, number format, freeze pane, column width and validation count is unchanged.
- Log tab: all five required items are there, and their quotations and arithmetic are correct. The file name follows the guide.
- Checked the message's claims (325 rows, five log lines, missing number 0524, blank initials, assumed date keyed): all are true and disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Trips tab has 12 rows and Stops tab has 325 rows: 324 printed stops plus 1 write-in. Void sheet RC-26-0518 is not keyed. Control tab shows 13 sheets in the batch, 1 void, 12 to key, 12 keyed.
   - The work **agrees**
2. Keyed ons / offs by sheet: 0512 47/47; 0513 44/47; 0514 39/37; 0515 41/41; 0516 52/52; 0517 36/36; 0519 21/21; 0520 33/33; 0521 27/27; 0522 32/32; 0523 25/25; 0525 43/43. Batch total 440 on, 441 off, 13 ramp boardings, 141 timepoint times.
   - The work **agrees**
3. Every trip balances to 0 (start load + ons - offs - end load). Sheet 0513 has start load 3 and sheet 0514 has end load 2; all other start and end loads are 0. Maximum loads in the same sheet order: 22, 18, 17, 18, 20, 13, 11, 13, 12, 13, 9, 15.
   - The work **agrees**
4. Sheet 0520, seq 15 (La Brea Av / San Vicente Bl): the Off entry is hidden by a coffee blot. The other offs add to 29 and the checker's total is 33, so Off = 4, Flag R, logged. The trip then balances.
   - The work **agrees**
5. Sheet 0522: the lines add to 32 on but the checker wrote 31. Tot\_On\_Sheet is keyed as 31, the lines stay as they are, On diff is 1, and it is logged as the checker's addition error (offs are 32 and the trip balances at 32).
   - The work **agrees**
6. Sheet 0517: seq 10, 11 and 12 (76th St, Manchester Av, 92nd St) are Served = N with On, Off, WC and Time empty, not 0. Write-in VERMONT / MANCHESTER is its own row at seq 9.5, Stop\_ID 99999, On 2, Off 3, Flag W. Both are logged.
   - The work **agrees**
7. Sheet 0519 runs past midnight: times written 0002 (seq 29) and 0008 (seq 31) are keyed 2402 and 2408 on service date 04/09/2026. Terrence Yang's times have no a/p and are pm: 0515 runs 1422 to 1515, 0522 runs 1854 to 2005, 0525 runs 1521 to 1623.
   - The work **agrees**
8. Crossed-out entries are keyed at the replacement value: 0512 seq 12 On 3; 0513 seq 11 Off 2; 0515 seq 7 On 2 and seq 15 Off 3; 0516 seq 20 Off 6; 0519 seq 13 On 1; 0521 seq 11 On 1; 0525 seq 8 On 2 and seq 15 Off 3.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
