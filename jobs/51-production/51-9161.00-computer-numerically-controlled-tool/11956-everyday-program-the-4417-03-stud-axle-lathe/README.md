# Program the 4417-03 stud axle lathe operations

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › everyday assignment for O\*NET task 11956

> **O\*NET task:** Write simple programs for computer-controlled machine tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write two CNC lathe programs for a steel stud axle and fill out the setup sheet so the night shift operator can run 36 pieces. |
|:---|:---|
| Employer (invented) | Cadiz Stage Equipment Co., Dallas, TX |
| To hand over | Two G-code program files and an Excel setup sheet |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Sanders <msanders@cadizstage.com>  
> **To:** Nathan McDonald <nmcdonald@cadizstage.com>  
> **Date:** Tuesday, July 14, 2026, 7:12 AM  
> **Subject:** Lathe programs for the 4417-03 stud
>
> Morning Nathan,
>
> Hope the weekend was good. The floor block stud we used to buy out, 4417-03, is ours now, and I need you to write the programs for it. It's a pretty plain part. It runs on the ST-20, both ops, 36 pieces off bar for the Garland ISD job.
>
> Print and traveler are attached. Harold put the program numbers on the traveler so use those. Oh, and the tooling sheet is current, Alexis went through the turret last week. Everything you need is already standing in there, so please don't plan on buying anything. Speeds and feeds for 1144 are on the second tab.
>
> What I need back:
>
> - O17310.nc for op 10
> - O17320.nc for op 20
> - the setup sheet, filled out for both ops, as 4417-03_setup.xlsx (blank form attached)
>
> Alexis is going to set it up and run it Thursday night and you'll be home by then, so make it so she can go straight from the sheet. She'll prove it out in single block like always. Charlotte will check the first piece off your list, so put the sizes on there.
>
> Brittany's keeper pin program, O17710, is in there too if you want to see how we lay them out these days. Different part, same style. The programming standard is the March one, in case yours is still the old copy with the TL-1 in it.
>
> The cross hole is on the drill press, don't worry about that one.
>
> Thanks! And I still owe you a lunch for the Saturday thing.
>
> Martha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4417-03\_B\_stud\_axle.pdf](inputs/4417-03_B_stud_axle.pdf) · PDF, 9 KB
- [MC22\_tooling\_sheet.xlsx](inputs/MC22_tooling_sheet.xlsx) · Excel workbook, 8 KB
- [MS-07A\_setup\_sheet\_blank.xlsx](inputs/MS-07A_setup_sheet_blank.xlsx) · Excel workbook, 6 KB
- [MS-07\_lathe\_programming\_standard.docx](inputs/MS-07_lathe_programming_standard.docx) · Word document, 40 KB
- [O17710.nc](inputs/O17710.nc) · machine code (G-code), 1 KB
- [WO-26-1187\_traveler.pdf](inputs/WO-26-1187_traveler.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [4417-03\_setup.xlsx](output/4417-03_setup.xlsx) · Excel workbook, 12 KB
- [O17310.nc](output/O17310.nc) · machine code (G-code), 2 KB
- [O17320.nc](output/O17320.nc) · machine code (G-code), 2 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Martha,
>
> Both programs and the setup sheet are done for the 4417-03 stud. I ran both tool paths through a cut simulation and the turned sizes match the print, with nothing hitting the jaws. The thread, drilling and tapping cycles I checked by hand. Nothing has run on the machine yet, so both programs are marked not proved out.
>
> **Before Thursday night:** please have someone check that soft jaws SJ-14 are open all the way through. The traveler says they're bored 2.00 deep, but the stud is 3.375 long under the head and the 1.00 diameter alone runs 2.125. If that bore has a floor, the stud bottoms out before the head seats. It's also note 1 on the op 20 tab.
>
> **For Alexis**
> - **Bar out:** 4.23 past the jaws, 5 parts per bar. The 8 bars make 40 and you need 37.
> - **Thread:** expect the first pass to measure big on pitch diameter. The sheet tells her to bring it down with wear and rerun that tool before part-off.
> - **Bar jaws:** the traveler doesn't give a jaw set for the 1.750 bar, so the sheet only says jaws to hold that size.
>
> **For Charlotte**
> - The print limits are on both tabs: 19 checks for op 10 and 10 for op 20. I added three lines to the op 10 form to fit them all.
> - The thread limits are the standard 3/4-16 UNF-2A numbers, since the print only gives the callout.
> - The "check with" column is my suggestion. She can use whatever gages she has.
>
> **Where I went a different way from O17710**
> - **Fillet under the head:** the print says R.03 max, so I let the finish tool's nose leave about .016 instead of programming a full .03.
> - **Bar stop move:** it feeds in inches per minute. The spindle is stopped there, so a per-rev feed may not move. O17710 has that move in per-rev, so it's worth asking Brittany about.
> - **Threading:** I turned the automatic pull-out off (M24) so the thread runs full depth into the relief, then back on after.
>
> Everything uses the standing tools with the 1144 speeds and feeds from the sheet, so there's nothing to buy. I put N. McDonald, 07/14/26 as programmer and date; change that if it should read differently.
>
> Files are in output/:
> - O17310.nc
> - O17320.nc
> - 4417-03_setup.xlsx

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

- **Nothing**. The positions, sizes, speeds and tools I checked match the drawing, tooling sheet and shop standard. The setup sheet lists the sizes to check and warns the operator about the real risks, so she can run the normal careful first piece.
- **Nothing** (counts). Both programs make every size on the drawing with safe clearances and the shop's own speeds and layout. The setup sheets let the operator and inspector work directly from them and warn about the thread and jaw risks.
- **Nothing**. Both programs match the drawing, the shop's rules and the tools already in the machine. The setup sheet gives the operator and inspector what they need, and the normal careful first run covers the rest.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both programs and the setup sheet match the drawing, the shop standard and the tooling list, and the operator can work straight from them. The notes also warn her about the thread's first-cut size and the jaw depth. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Both programs put every cut where the print needs it, with safe clearances, house format and correct blade-corner offsets. | Both programs follow the print, tooling sheet and shop standard, with groove, thread and part-off positions all worked out to clear the shoulder and jaws. | Every groove, thread and part-off position accounts for blade corner, insert body and jaw clearance, so both programs should cut to print without a crash. |
| What holds it back | The operator notes are dense small print, and the thread is expected to start oversize and be worked down by the operator. | Operator notes are packed into dense small-print blocks, so a night-shift setter must dig for the most important warnings. | The operator notes are dense small-type paragraphs, so key warnings, such as checking the soft jaw bore depth, are easy to miss at the machine. |
| Why this grade | The programs match the drawing and shop rules with no significant error. The setup sheet also warns the night operator about real traps, such as soft jaws possibly too shallow, that many programmers would miss. | The programs should cut the part correctly without a crash, and every size to check is listed with limits. It also warns about soft jaws possibly too shallow and an oversize first thread, which many would miss. | Both programs match the drawing, the shop's standard and the tools on hand. The setup sheet lists every size to check and warns the operator about real traps that many experienced programmers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs match the drawing, shop standard and tooling sheet. The setup sheet gives the operator and inspector what they need, and the soft-jaw question is clearly flagged for the planned setup and careful first run.
- **Nothing** (counts). Both programs cut every size to the drawing, follow the shop's rules and keep clear of the jaws. The setup sheet gives the operator and inspector what they need, and the one open jaw question is clearly flagged.
- **Nothing**. Both programs match the drawing, the shop's standard and the standing tools. The setup sheet lets the operator start directly, lists the sizes to check, and warns about the holding jaws. The normal first-piece trial covers the rest.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both programs and the setup sheet match the print, the traveler and the shop's programming standard, and no mistakes were found. The work also warns that the holding jaws may be too shallow for the stud and that the first thread will need sizing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Both programs place every cut correctly from the print and shop standard, including the ring groove wall, thread clearance and part-off clearance. | Both programs cut every print feature in the right place, following the shop standard, and warn that the soft jaw bore may be too shallow. | Both programs put every cut where the print needs it, and the soft jaw depth problem is caught before anyone runs a part. |
| What holds it back | The operator notes are dense small-print paragraphs, so key setup warnings take some digging on a night shift. | The operator notes are dense blocks of small text, so key setup warnings take some effort to pick out at the machine. | The thread is programmed so it will likely measure oversize at first, leaving the night operator to wear it in and rerun. |
| Why this grade | The programs follow the print, tooling sheet and shop rules with no mistake that matters. The setup sheet lists every size to check, and it warns about a jaw depth problem most programmers would miss. | The programs match the drawing, tools and shop rules with no significant error found. The setup sheet lists every size with limits, and it flags real hazards, such as the jaw depth, that many programmers would miss. | The programs match the drawing, shop standard and tool list, with safe clearances. The setup sheet lists every size to check and warns of real traps, such as jaws bored too shallow, that many experienced programmers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Op 10 profile worked out from the print: shoulder Z-1.250, underside of head Z-3.375, chamfers .06/.03/.03, thread OD .7438, journal .9985, head OD 1.625. All match O17310.
- Ring groove: the 1.937 goes to the head-side wall, so the left corner belongs at Z-1.438. Program matches, with diameter .940 and width .047.
- Thread relief: left corner at Z-1.250, .125 wide, .660 dia. Matches detail D and is within T3 reach.
- Thread: the 3/4-16 UNF-2A limits are right. The .047 insert body clears the shoulder by .023, and the M24/M23 use is right. The pitch diameter does come out about .012 over middle on the first pass, as the sheet and message say, with wear instructions given.
- Part-off: Z-3.895 leaves .020 on the head. Head OD is turned past the blade to Z-3.93, and jaw clearance is .305, inside the .25-.40 rule.
- Bar yield: 3.925 used per part gives 5 parts per 24 in. bar with a 4.375 stub. A 6th part would leave only .145 of grip. 8 bars make 40.
- Op 20: jaw face Z-.375 is right. The chamfer path crosses X1.565 at Z0 and X1.625 at Z-.03, and G42 is on the correct side.
- Op 20 hole depths: csk Z-.215 gives .43 dia, 3/16 drill Z-1.639, letter R drill Z-.662, tap Z-.470 at F.037037. All correct.
- Speeds, feeds, pecks, depth of cut and G50 limits match the 1144 column and MS-07 in both programs.
- MS-07 format: headers, capitals, no nested parentheses, N-numbers matching tools, safe lines, one-line cycles, home moves, coolant and M01s are all in order.
- Setup sheet: all 29 check limits recalculated from the print and its tolerances are correct. Tool tables match the programs, and the pages print complete and readable on one sheet each.
- Message: the check counts (19 and 10), the three added form lines, the SJ-14 bore depth warning and the M24 note are consistent with the files. The cut simulation claim cannot be confirmed from the folder.

Inspector 2:

- O17310 profile worked out from the print: shoulder Z-1.25, underside of head Z-3.375, journal .9985, head 1.625, and the .06, .03 and .03 chamfers all match
- Ring groove: 1.937 goes to the head-side wall, so left corner Z-1.438 is right. Blade .047 is inside .046/.049 and dia .940 is right
- Thread relief: left corner Z-1.250 with the .125 blade gives Z-1.125 to Z-1.250 at .660 dia, right. T3 depth is within reach
- Part off: -3.750 -.020 -.125 = Z-3.895, .305 off the jaws at Z-4.20, inside the .25 to .40 rule. The head is turned past the blade to Z-3.93
- Bar yield: 3.925 used per part, 5 parts per 24 in. bar, 4.07 grip on the last part and a 4.375 stub. 8 bars give 40, right
- Thread: 2A limits of .7391/.7485 major and .7029/.7079 pitch dia recalculated and right. T5 left edge is .023 off the shoulder
- Thread size: a fine-nose AG60 tip at X.6693 gives a pitch dia about .01 big. The sheet and message both say so and give the wear fix before part off. The tip then stays within the relief tolerance
- O17320: face, chamfer line (X1.565 at Z0 to X1.625 at Z-.03), csk Z-.215, drills Z-1.639 and Z-.662, tap Z-.470 and lead .037037 all right
- Every speed, feed, depth of cut, peck and G50 limit checked against the 1144 column and MS-07: all match
- MS-07 format: safe lines, N-numbers, home order for outside cuts and holes, coolant, M01, G42/G40, one-line G71/G76, M36/M37, capital-only comments: no faults found
- Setup sheet: header, tool lists, 19 and 10 checks, all limits and the operator notes checked against the print and programs. They agree, and both page images are readable
- Message claims on SJ-14 bore depth, the O17710 per-rev stop move, three added rows and the bar count checked against the files: true. The claimed cut simulation cannot be confirmed from the files

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both programs and the setup sheet match the print, traveler, tooling sheet and programming standard in every size, feed, limit and Z position I could check, and the open shop questions are flagged on the sheet where the operator needs them. Usable as it stands.
- **Muse Ember (Meta): nothing**. Programs and setup sheet match print, traveler, tooling and MS-07; intentional deviations are explained, thread correction and soft-jaw check are already instructed on the sheet, and both programs are marked not proved out for normal single-block prove-out.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Op 10 finish profile, Z0 at finished thread end: chamfer X.624 Z0 to about X.744 Z-.060 (3/4-16 2A major .7391-.7485); shoulder Z-1.250; chamfer to journal X.9985 (middle of .9990/.9980) at Z-1.280; fillet R.03 or less into head underside Z-3.375; chamfer X1.565 to X1.625 at Z-3.405; head OD carried past the blade, beyond Z-3.895 (about Z-3.92). G42 on first profile line, G40 on last.
   - The work **agrees**
2. Grooves, tools set on left corner: thread relief T3 at Z-1.250 to X.660 (one .125 wide plunge); ring groove T4 (.047 wide) at Z-1.438 to X.940, because 3.375 - 1.937 = 1.438.
   - The work **agrees**
3. Thread 3/4-16 UNF-2A with one-line G76: F.0625, K about .0383 (.6134 x pitch), X about .667 to .672, D.012, 800 rpm G97. End Z must be in the relief and clear the shoulder by the .047 insert body: between Z-1.125 and Z-1.203, about Z-1.19.
   - The work **agrees**
4. Part off T6 at Z-3.895 = 3.750 + .020 stock + .125 blade width, G50 S1500, 300 sfm, feed .003 then .002 below .250 dia, catcher M36 up and M37 down.
   - The work **agrees**
5. Op 10 setup: jaw face Z-4.145 to Z-4.295 (.25 to .40 behind the blade), so about 4.18 to 4.33 of bar past the jaws with the .030 facing stock. Each part uses 3.925 (.030 + 3.895); 5 pieces per 24 in. bar with 1.5 grip; 8 bars make 40, enough for 37.
   - The work **agrees**
6. Op 20, Z0 at finished head face, jaw face at Z-.375, part held on journal in SJ-14 with head seated: face off .020 to Z0, chamfer X1.565 Z0 to X1.625 Z-.030, do not re-turn the head OD, G50 S3000.
   - The work **agrees**
7. Op 20 hole depths at the drill point: countersink T7 Z-.215 (.43 dia at 90 deg); 3/16 drill T8 Z-1.639 (1.60 + .039), 1600 rpm, peck .150; letter R drill T9 Z-.662 (.56 + .102), 900 rpm; 1/8-27 NPT tap T10 Z-.470, F.0370 (1/27), 250 rpm.
   - The work **agrees**
8. Op 10 uses T12, T1, T2, T3, T4, T5, T6. Op 20 uses T2 (T1 optional), T7, T8, T9, T10. Speed caps S2500 for bar turning and grooving; 1144 column: rough 550 sfm .010 D.080, finish 700 sfm .003, T3 300 sfm .003, T4 250 sfm .002.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
