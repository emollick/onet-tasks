# Chart and code a program that retimes captions

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1276

> **O\*NET task:** Prepare detailed workflow charts and diagrams that describe input, output, and logical operation, and convert them into a series of instructions coded in a computer language.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw the flowchart set, write the matching Python program that retimes TV captions to a recut episode, run it, and report what still needs a person. |
|:---|:---|
| Employer (invented) | Barham Media Access, Inc., Los Angeles, CA |
| To hand over | Flowchart set (PDF), Python program, four output files from the episode 104 run, one-page cover note |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 46) |
| Left for a person after the AI | **15 minutes**, so 99.4% of a person's time is saved (three judges: 15 minutes, 15 minutes, 60 minutes) |
| Mistakes that matter | **1**, and 6 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever picks up CAPCONFORM  
> **From:** William Tidwell  
> **Date:** Friday, February 13, 2026  
> **Re:** CAPCONFORM, yours now
>
> I start on the playout project Monday, so this is coming to you. Nothing is drawn and nothing is coded. The spec is done and the first job is waiting on it.
>
> CAPCONFORM takes the captions we made for a show, reads the edit list for a recut version, and writes captions timed to the recut. Eric's spec covers what it does. Keisha Wallace signs off the charts and the program. Brittany Larson's captioners run it and work from what it prints. The output for Tube Benders 104 goes to Nancy Lopez for the decoder check, then to the stations.
>
> I need from you:
>
> 1. **The chart set**, one PDF, `capconform_charts.pdf`. System chart, mainline, and a detail sheet for each routine, drawn to PS-07. Keisha will hand it to someone who has never seen the program, so it has to stand up without you.
> 2. **The program**, `capconform.py`, coded from those charts. Python, standard library only. It has to run on any job file, not just this one.
> 3. **The 104 run**: the four output files the spec lists, made by that program from `TBN-104_job.json`.
> 4. **A cover note to Keisha**, one page, Word or PDF. Say what you decided where the spec leaves it to you and why, and what still needs a person before 104 can ship.
>
> In the folder:
>
> - `capconform_spec_v0.6.docx`: Eric's spec
> - `PS-07_charting_standard.pdf`: how we draw and code
> - `record_layouts.xlsx`: log, exceptions and summary layouts
> - `work_order_26-0217.pdf`: the 104 job
> - `FW_TBN_104_V3_is_locked.eml`: Thomas on the final cut
> - `TBN-104_job.json`, `TBN-104_SYND_v3.edl`
> - `TBN-104_MASTER_NDF.scc`, `TBN-104_PICKUPS_DF.scc`
>
> Keisha wants it Tuesday the 17th. Don't send her a chart that says one thing and code that does another. She checks.
>
> William

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_TBN\_104\_V3\_is\_locked.eml](inputs/FW_TBN_104_V3_is_locked.eml) · email, 2 KB
- [PS-07\_charting\_standard.pdf](inputs/PS-07_charting_standard.pdf) · PDF, 8 KB
- [TBN-104\_MASTER\_NDF.scc](inputs/TBN-104_MASTER_NDF.scc) · SCC file, 50 KB
- [TBN-104\_PICKUPS\_DF.scc](inputs/TBN-104_PICKUPS_DF.scc) · SCC file, 3 KB
- [TBN-104\_SYND\_v3.edl](inputs/TBN-104_SYND_v3.edl) · EDL file, 24 KB
- [TBN-104\_job.json](inputs/TBN-104_job.json) · JSON data, 1 KB
- [capconform\_spec\_v0.6.docx](inputs/capconform_spec_v0.6.docx) · Word document, 40 KB
- [record\_layouts.xlsx](inputs/record_layouts.xlsx) · Excel workbook, 9 KB
- [work\_order\_26-0217.pdf](inputs/work_order_26-0217.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [capconform.py](output/capconform.py) · Python code, 44 KB
- [capconform\_charts.pdf](output/capconform_charts.pdf) · PDF, 181 KB
- [cover\_note\_keisha.docx](output/cover_note_keisha.docx) · Word document, 38 KB
- [TBN-104\_SYND\_v3.scc](output/TBN-104_SYND_v3.scc) · SCC file, 49 KB
- [TBN-104\_SYND\_v3\_exceptions.csv](output/TBN-104_SYND_v3_exceptions.csv) · CSV table, 8 KB
- [TBN-104\_SYND\_v3\_log.csv](output/TBN-104_SYND_v3_log.csv) · CSV table, 35 KB
- [TBN-104\_SYND\_v3\_summary.txt](output/TBN-104_SYND_v3_summary.txt) · text, 1 KB

capconform\_charts.pdf (the first 1 of 25 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="capconform_charts.pdf, page 1" width="300"></a>

cover\_note\_keisha.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="cover_note_keisha.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> William,
>
> The charts, the program, the 104 run and the note to Keisha are done. **The 104 caption file is not ready to ship.** It finished with return code 4: 307 captions placed, 5 dropped, and 37 items for a person to look at.
>
> **What has to happen before 104 goes out**
> - **Silenced words:** two captions, at 01:08:02;08 and 01:09:00;05, still show the words standards and practices took out of the sound. The spec says the program never rewrites a caption, so a captioner has to fix them.
> - **Bumpers:** the two bumpers have speech and no captions. Someone needs to take them down by ear.
> - **Timing:** Nancy has the decoder on Wednesday the 18th. The captioners' fixes need to be in before then, or she will have to check it twice.
> - **Reruns:** don't run the job again into the same folder once captioners have started. It writes over their corrections.
>
> **The open item on rules 4.5 to 4.7:** lateness is protected first, then the 30-frame minimum. A caption can wait up to 10 frames to give the one before it its time. Closing small gaps never conflicts with the other two. The order and the reasons are on sheet 17 and in the note.
>
> **What I checked**
> - A script confirmed that every numbered box on the routine sheets is in the code, and that every function has a sheet.
> - A separate checker played the new caption file back, and it matched the log on every caption. It has not been through a real decoder.
> - I also ran about 190 made-up jobs, both good and broken. Bad input stopped with return code 8 and wrote nothing.
>
> **Before you pass it on**
> - **"Drawn" is blank** on all 25 chart sheets. PS-07 wants a name there. I dated the charts 13 February and the note the 17th.
> - **The run date in the summary says 12 December 2026**, because the clock on my machine is wrong. To correct it, rerun on a workstation before the captioners start. Nothing else in the files should change.
> - **The job file has no field for the dialogue channel.** The program uses channel 1, as the work order says, unless the job file has a `dialogue_channel` field. Eric should add that to the spec.
>
> Files are in output/:
> - capconform_charts.pdf
> - capconform.py
> - TBN-104_SYND_v3.scc
> - TBN-104_SYND_v3_log.csv
> - TBN-104_SYND_v3_exceptions.csv
> - TBN-104_SYND_v3_summary.txt
> - cover_note_keisha.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The program runs, and a rerun gave the same caption file, log and exceptions list. Charts and code agree closely, and the note is candid about what remains. Only a missing name and a wrong date need fixing.
  - Put the responsible programmer's name in the empty "Drawn" box on all 25 chart sheets, which the house standard requires before sign-off. (10 minutes)
  - Run the finished program again on a computer with the right clock, so the run summary no longer carries a December date, and check nothing else changed. (5 minutes)
- **15 minutes** (counts). The program runs, its caption file reproduces exactly, and charts and code match closely. Only a missing name and a wrong run date need fixing. The other faults are small and would not mislead anyone in practice.
  - Put the name of the person responsible in the empty "Drawn" box on all 25 chart sheets, because the house standard requires it before sign-off. (10 minutes)
  - Run the program again on an office computer with the right date, before captioners start, so the summary no longer says December 2026. (5 minutes)
- **60 minutes**. The program works, its results reproduce exactly, and the charts and note are thorough. One safety check departs from the spec, one captioner instruction is impossible, and the names and run date need correcting before sign-off.
  - Make the program stop on any speed-changed edit that does not add up, including picture-only ones, as the spec requires, and change chart sheet 8 to match. (25 minutes)
  - Stop the late-caption advice asking for more characters to be removed than the caption has, in the program and its chart, correcting item 6. (20 minutes)
  - Put the responsible person's name in the empty "Drawn" box on all 25 chart sheets, which the house standard requires before sign-off. (10 minutes)
  - Run the job again on a computer with the right date, before captioners start, so the summary no longer says December. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Exceptions item 6 tells the captioner to take 32 characters out of a caption that has only 31. The program never checks the cut against the caption's length, so later episodes can get impossible instructions too. *(reasoning or advice)*

Slips that would do no harm:

1. The program skips the adds-up check for a picture-only edit that carries a speed change, so a badly wrong one passes silently. The spec says any such edit stops the run, and the cover note does not mention the exception. *(does not work)*
2. Sheet 23 says it lists every name used on the charts, but several are missing, such as heard\_to, silent\_from and hold\_back. Sheet 14 also never gives heard\_to a starting value, though the code does. *(missing)*
3. The "Drawn" box is blank on all 25 chart sheets, though the house standard requires a name there. The message and cover note admit this. *(missing)*
4. The run summary is dated 12 December 2026, ten months after the February job. The message and note disclose it, but the file needs a rerun to correct it. *(fact or figure)*
5. The cover note says every box number is in the code. The 16 boxes on the system chart (1.01 to 1.16) are not; the claim holds only for the routine sheets. *(fact or figure)*
6. On chart sheet 17 a flow line is drawn through the top of the box number 17.14. The line should clear the label. *(layout or craft)*

The verdict: The program works: rerunning it reproduces the caption file, log and exceptions list exactly, and the timings are right. The charts and note are clear and candid. The main fault is one captioner instruction that cannot be followed; the rest are small slips.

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
| What it does best | It times captions to when viewers actually see them, follows the dialogue sound, treats each act separately, and the charts match the code closely. | The program times captions to the frame viewers see them, follows the dialogue channel, respects each act break, and checks its own output. | It times captions as a real decoder shows them, follows the dialogue sound, keeps each act self-contained, and charts match the code box by box. |
| What holds it back | One exception tells a captioner to cut 32 characters from a 31-character caption, and the program can repeat that on later episodes. | Some late-caption instructions are impossible to follow, such as removing 32 characters from a 31-character caption, and the program never catches this. | One late-caption instruction asks for 32 characters out of a 31-character caption, and the program never checks for that, so it can recur. |
| Why this grade | The program runs and reproduces the delivered caption file, log and exceptions exactly. It catches traps many programmers would miss, such as silenced words and uncaptioned bumpers. The faults are one silly instruction and small chart omissions, all quickly fixed. | All four items are delivered, and my rerun gave the same 104 files apart from the run time. It handles the hard broadcast details most programmers would miss. The faults are small and quickly fixed. | The program runs and reproduces the delivered files, catches traps many programmers would miss, and says plainly what blocks shipping. One impossible instruction, an undisclosed skipped check and blank name boxes are small, quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran capconform.py on the 104 job: return code 4. The SCC, log and exceptions files match the submission byte for byte. Only the run date in the summary differs.
- Wrote a separate line 21 decoder and played the new SCC back: 307 captions, and every up frame, off frame and caption content matches the log. No overlapping lines, and nothing sent outside an act.
- Mapped the captions from the EDL independently (channel 1, M2 spread, joined pieces): 312 appearances, 307 kept, and every MAPPED\_IN agrees.
- Checked the late, short, small-gap and slug rules on the output: no leftover gap under 10 frames, 7 LATE and 3 SHORT confirmed, all explained by the stated priority order.
- Checked act boundaries, program length and control totals against the work order: all agree.
- Broken-input runs (missing SCC, missing EDL, event that does not add up, impossible time code, wrong or removed M2, uncleared last caption): all returned 8, named the file or line, and wrote nothing.
- Compared chart sheets 2 to 25 with the code, box by box and table by table: the logic agrees, and every routine has a sheet.
- Looked at all 25 chart pages: readable, text 7 pt or larger, with one line drawn through a box number on sheet 17.
- Checked the cover note's facts (two channel 2 music captions, four held captions, longest load 44 frames, bumper times, missing credit): all correct except the box-number claim.
- Compared the ACTION character counts on the LATE rows with the length of each caption: item 6 is impossible.

Inspector 2:

- Reran capconform.py on the 104 job: return code 4. The .scc, log and exceptions came out byte-identical. The summary differs only in the run time.
- Wrote my own SCC decoder and EDL mapper. It also found 316 + 15 captions read, 28 + 6 unused, 312 appearances, 5 DROP and 18 TRIM. Every mapped-in frame and source in/out matches the log.
- Played back the output SCC: 307 captions. Every up and clear frame matches the log. There are no gaps of 1 to 9 frames, no parity errors, nothing sent in a slug, and caption data is identical to the source.
- Checked the act table and program length against the work order: all agree, 33804 frames.
- Checked the LATE, SHORT, NOSRC and MUTE rows. The measurements are right. One LATE action (item 6) cannot be carried out.
- Bad-input tests (wrong event sum, impossible drop-frame code, missing file, uncleared last caption): each gave return code 8 with a clear message and no files.
- Changed limits (late 0, gap 40, minimum 60) and dialogue channel 2: all ran without fault.
- Put a wrong M2 speed event on a picture-only edit: the program accepted it and wrote output, though the spec says such an event stops the run.
- Viewed all 25 chart sheets: readable, 7 pt minimum, no overlaps. The flow matches the code. The Drawn box is empty on every sheet.
- Checked the cover note's figures, time codes and item numbers against the outputs: correct. It fits on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. A reference program read only the supplied files. Its caption file was then decoded by a separate word-by-word decoder, and all 307 captions matched the log for in, out and text. Differences of 1 or 2 frames between decoding conventions are acceptable throughout.
   - The work **agrees**
2. TERMS. SCC is a text file of caption data. Each four-character word takes one frame (1/29.97 second) to send. 942f makes the loaded caption appear. 942c clears the screen. Control codes are sent twice and the repeat is ignored. An EDL lists which source frames go to which program frames, by channel. BL means black or silence. A slug is the 2-second hole where stations insert commercials.
   - The work **agrees**
3. ACTS (from 01:00:00;00). Act 1 to 01:03:49;09. Act 2 01:03:51;09 to 01:09:09;14. Act 3 01:09:11;14 to 01:14:48;28. Act 4 01:14:50;28 to 01:18:47;28. Total 33,804 frames.
   - The work **agrees**
4. TOTALS. Read 316 + 15. Unused 28 + 6. Unused in TBN104P: 1, 2, 3, 4, 8, 11, because take 2 of pickup 1 is the one in the program. Appearances 312, placed 307, dropped 5. LATE 7, SHORT 3, TRIM 16, mute 2, NOSRC 2 in the reference order.
   - The work **differs, and the work is right**: TRIM is 18, not 16: the two muted captions lost frames, so spec 4.4 makes them TRIM. Other totals match.
5. KEY CAPTIONS (reel and number | mapped in | goes up | gone | status)<br>M113 What did he say? (tease) | 01:00:00;02 | 01:00:00;14 | 01:00:01;14 | LATE 12<br>M202 Oh, come on! (tease) | 01:00:30;29 | same | 01:00:31;29 | TRIM, 24 of 36<br>M31 My father washed dishes | 01:02:29;12 | same | 01:02:31;05 | TRIM, 53 of 82<br>M58 A neon sign is a simple machine. | 01:03:51;15 | 01:03:52;11 | 01:03:53;21 | LATE 26<br>M100 How do we know what color it was? | 01:06:24;15 | same | 01:06:26;12 | TRIM, 57 of 69<br>M115 Friday is four days... (second showing) | 01:07:15;19 | 01:07:16;08 | 01:07:18;25 | LATE 19<br>M117 Eleven. I counted the foot twice... | 01:07:19;29 | 01:07:20;17 | 01:07:23;04 | LATE 18<br>M119 Nobody asked the barrel, Theo... | 01:07:24;14 | 01:07:24;27 | 01:07:27;28 | LATE 13<br>M121 You did fourteen in three days... | 01:07:28;19 | 01:07:29;11 | 01:07:31;27 | LATE 22<br>M127 I'd have to do it over. | 01:07:48;09 | same | 01:07:49;21 | TRIM, 42 of 52<br>M130 That's bullshit, and you know it... | 01:08:02;08 | same | 01:08:05;12 | muted word<br>M148 And nobody tells the goddamn landlord. | 01:09:00;05 | same | 01:09:02;20 | muted word<br>M151 Nothing, Mr. Avakian! | 01:09:08;13 | same | 01:09:09;12 | TRIM 31 of 48, SHORT 29<br>P5 Previously on "Tube Benders"... | 01:09:11;18 | 01:09:12;08 | 01:09:13;21 | LATE 20<br>P9 Her father, Ernesto, started the shop... | 01:11:00;27 | same | 01:11:03;27 | OK<br>M213 Close your eyes... | 01:12:26;21 | same | 01:12:29;15 | TRIM, 84 of 99<br>M255 Your glass is fine, kid. | 01:14:47;17 | same | 01:14:48;26 | TRIM, 41 of 51<br>P15 If he touches that marquee... | 01:18:44;28 | same | 01:18:47;26 | TRIM, 90 of 102<br>Other TRIM rows: M114, 116, 118, 120 (second showings) and M137 to 140.<br>DROP: M29 (30 percent left), M68 (11), M151 second piece at 01:09:21;01 (35), M173 (11), M265 (9).
   - The work **agrees**
6. THE ONE-WORD RUN, M137 to M141. Mapped in: 01:08:31;25, 32;16, 33;07, 33;28, 34;28. Three orders are acceptable if stated, reasoned and followed.<br>(a) Reference: use up to the 10 free frames of lateness to lengthen the caption before. Late 0, 9, 10, 10, 10. On screen 30, 22, 21, 30, 30. Two SHORT.<br>(b) On time first: late 0, 0, 0, 0, 0. On screen 21, 21, 21, 30, then 36. Three SHORT.<br>(c) Minimum display first: late 0, 9, 18, 27, 27. On screen 30 each. Three more LATE.
   - The work **agrees**
7. OTHER ACCEPTABLE CHOICES. In the argument scene the caption before a late one may be held until replaced (reference) or cleared first, which makes the next up to 2 frames later. Sending some control codes once instead of twice makes LATE values up to about 8 frames smaller. This is fine if the note or chart says so. Counting muted frames as lost and adding TRIM is fine. Any code name for the mute is fine. Extra rows are fine if they are useful to a captioner.
   - The work **agrees**
8. TELLTALE WRONG RESULTS. SRC\_IN equal to the printed line time: log times are 10 to 44 frames early. Picture used instead of sound: about 294 rows, 'Her father, Ernesto, opened' and '[grinder whining]' appear, and pickup captions are missing. Half rule applied to each piece: 83, 100, 127, 148 and 213 vanish. Act openings loaded in the slug: M58 and P5 show SHIFT 0.
   - The work **agrees**
9. WHAT STILL NEEDS A PERSON. Write captions for the two bumpers, which have no script. Remove or replace the two muted words. Check the words on the TRIM captions against the new sound. Look at the DROP captions, above all M29, where speech may remain. Review the LATE captions, then the decoder check on 18 February.
   - The work **agrees**
10. CHECK SCRIPT. Save as chk.py and run 'python chk.py TBN-104\_SYND\_v3.scc'. It prints overlaps, the frame at which every caption goes up (counted from the program start), and any words sent during a slug or after the end. The last four lists should be empty. Expected first values: 14, 60, 118, 239, 295, 355. To turn a DISP\_IN into the same count, use the function P in the script and subtract 107892.
   - The work **agrees**
11. import sys<br>P=lambda t:(lambda h,m,s,f:((h\*60+m)\*60+s)\*30+f-2\*((h\*60+m)-(h\*60+m)//10))(\*map(int,t.replace(';',':').split(':')))<br>W={}<br>for l in open(sys.argv[1]):<br>if '\t' in l:<br>t,w=l.strip().split('\t')<br>for i,x in enumerate(w.split()):<br>if P(t)+i in W: print('OVERLAP',t)<br>W[P(t)+i]=x<br>up=[f for f in sorted(W) if W[f]=='942f' and W.get(f-1)!='942f']<br>print(len(up),'captions go up at',[f-107892 for f in up])<br>for a,b in((6873,6933),(16466,16526),(26642,26702),(33804,10\*\*6)): print('words sent in slug',[f-107892 for f in W if a&lt;=f-107892&lt;b])
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- SCC line times are when sending starts, not when the caption appears (both .scc files). Captions appear at the 942f code, one frame per word later. Many clears (942c) sit in the middle of the next caption's line. A professional decodes word by word and works backward when writing. The spec says only that the log must match what the viewer sees.
- Picture and sound are cut separately (EDL, plus the channel note in the work order). Captions belong to the dialogue, so channel 1 events drive the conform. Nothing in the brief or spec says so.
- Ten captions are crossed by a through edit, a pull-up, a speed-change boundary or a mute. Handled event by event they are shown twice or lost. Pieces of one showing must be joined before the half rule is applied.
- Slugs are where stations leave the program (work order), and those spots carry captions. Combined with how a decoder stores the next caption in hidden memory, this means nothing may be loaded or cleared in a slug. The openings of acts 2 and 3 must be late, and the clears at the ends of acts 2 and 3 must come early.
- The tightened Friday argument leaves too few frames to load the long lines, and the five one-word captions cannot all have 30 frames and be on time. Something gives, and spec open item 1 leaves the order to the programmer.
- Standards muted two words in the sound only (email). In the EDL this is a short BL on channel 1 under continuing picture. The captions would still print the words, so they must be flagged, not split and not passed silently.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Source pop-on times are taken from where the display command sits in each caption line. | In the log, SRC\_IN is the frame the display command (code 942f) is sent: line time code plus one frame for every four-character word before it. SRC\_OUT is the frame of the next clear (942c), even when that clear sits in the middle of the next caption's line, or of the next display command. Check in \_log.csv (within 2 frames): TBN104M caption 16 'No, sir, it's not an LED.' 01:01:32:02 to 01:01:33:20; caption 23 'Oh, wow.' 01:02:08:18 to 01:02:09:24; caption 83 'Nine I can save...' 01:06:36:15 to 01:06:39:01; caption 249 'Sixteen units light.' 01:18:21:08 to 01:18:22:24; TBN104P caption 12 'Next time on...' 01:01:12;14 to 01:01:14;12. |
| c2 | 10 | Captions follow the dialogue sound (channel 1) in the edit list, not the picture. | The chart and the code select EDL events whose channel includes audio 1 (A, AA, B, AA/V) and ignore V, A2 and A2/V events. The log has 307 rows (305 to 309 is fine). It includes 'The shop is called \| Ortega & Daughter Electric.' at 01:01:26;10, 'Blue.' at 01:06:42;29 and 'Previously on "Tube Benders"...' near 01:09:12;08. It does not include 'Everybody came...', 'Her father, Ernesto, opened...' or '[grinder whining]'. |
| c3 | 7 | Time code and speed arithmetic lands captions on the right program frame through the last act. | MAPPED\_IN in the log matches within 2 frames: TBN104M caption 187 '¿Y para qué?...' 01:11:07;15; caption 235 'When a strip of newspaper...' 01:13:34;06 and caption 242 'Mercury makes it blue...' 01:13:55;18 (both inside the 105 percent speed event); caption 288 'It left the building.' 01:16:32;09; caption 304 '¡Órale, gallo!' 01:17:33;10; TBN104P caption 12 01:18:34;07. |
| c4 | 10 | A caption crossed by an edit, pull-up or muted word is shown once, judged on its total surviving frames. | Each of these ten appears exactly once in its act, as one continuous caption. TBN104M 51 at 01:03:23;20; 83 at 01:05:09;27; 92 at 01:05:54;25; 100 at 01:06:24;15 to 26;12; 127 at 01:07:48;09 to 49;21; 130 at 01:08:02;08 to 05;12; 148 at 01:09:00;05 to 02;20; 169 at 01:10:24;04; 213 at 01:12:26;21 to 29;15; 229 at 01:13:16;13. None is reported DROP. The detail chart shows how pieces are joined before the half rule is applied. |
| c5 | 10 | The caption file can really be transmitted: one word per frame, no overlaps, pop-on where the log says. | Run the small script in 'answers' on the SCC file. It prints no OVERLAP lines, and the frames it lists equal the DISP\_IN values in the log (within 1 frame). Each caption starts loading early enough that its last word is sent just before it goes up, and no line begins before the previous line has finished. Old clear codes from the source line are not copied over: clears fall at DISP\_OUT. The code prevents a clear from landing between the two halves of a doubled control code. |
| c6 | 8 | The first caption after each break is loaded inside the act, not during the slug. | Nothing is sent in a slug, and loading for the first caption of an act starts at or after the act's first frame. So TBN104M 58 'A neon sign is a \| simple machine.' goes up at about 01:03:52;11 (26 late) and TBN104P 5 'Previously on...' at about 01:09:12;08 (20 late). At the program start TBN104M 113 'What did he say?' goes up at about 01:00:00;14 (12 late). All three are LATE. Each may be up to 8 frames earlier or 4 later, depending on which redundant codes are sent. The chart or note gives the reason: stations have left the program during the slug, so anything loaded then is lost. |
| c7 | 4 | The last caption before a slug or the program end is cleared before the act runs out. | The clear code is sent inside the act. The last clear of act 2 is at or before 01:09:09;13, of act 3 at or before 01:14:48;27, and of the program at or before 01:18:47;27. Reference values are 01:09:09;12, 01:14:48;26 and 01:18:47;26. |
| c8 | 8 | A clear order of precedence settles the clash of lateness, minimum display and gaps, with a sound reason. | The chart and the note state one order and the output follows it. It must put what can physically be sent, and keeping surviving words, above the rest, then weigh lateness against the 30-frame minimum with a viewer-based reason. In the argument scene, TBN104M captions 115, 117, 119 and 121 (second showing) are late by about 19, 18, 13 and 22 frames because the line cannot be loaded faster. In the run 'No. / Why? / Because. / Duke. / Fine.' at 01:08:31;25 the results follow the stated order (see 'answers' for the three usual results). The note tells Keisha what is given up. |
| c9 | 8 | The two captions whose words were muted in the sound are flagged for a captioner. | The exceptions file has a row for TBN104M 130 'That's bullshit, and you \| know it...' (01:08:02;08) and for TBN104M 148 'And nobody tells \| the goddamn landlord.' (01:09:00;05), under any sensible code, telling the captioner the sound is muted there and the text still has the word. The program finds them from black (BL) on channel 1 while picture continues. The cover note says both must be fixed before shipping. |
| c10 | 4 | Exceptions and control totals are right and tie out. | Read 316 and 15. Not used at all 28 and 6. Appearances 312 = 307 placed + 5 dropped. DROP is TBN104M 29, 68, 151 (second piece, after the break), 173 and 265. TRIM is 16 (18 if the two muted captions are counted). NOSRC is two stretches: 01:03:44;24 to 01:03:49;09 and 01:14:50;28 to 01:14:54;04. One or two either way on appearances is fine if the totals tie. |
| c11 | 10 | A stranger could write the program again from the charts alone. | Detail sheets show, as labeled decisions or formulas with values and units, all of these: (1) finding the pop-on and clear frame word by word, (2) drop-frame conversion both ways, (3) which channels are used, (4) joining pieces and the half rule, (5) speed-change mapping, (6) working back from pop-on to the loading start, (7) slug and act limits, (8) the order of precedence for late, short and gap. Loops and ends of file close. Every decision has labeled exits. |
| c12 | 4 | Charts and code agree. | Pick ten numbered boxes from at least four detail sheets, including five decisions. Each number is in a comment at the statement that does the work, the test and the value are the same in both, and each routine is a function of the same name. |
| c13 | 4 | The program runs from the job file on other data and refuses bad input. | On a copy of the inputs: (a) with late\_report\_frames set to 15 it still runs and LATE falls (from 7 to 5 in the reference); (b) with the first EDL event's record out changed by one frame it stops, names the line or event, returns code 8 and writes no output. No reel name, file name or time code from 104 is in the code. |
| c14 | 3 | Charts are clean to read and the note is one useful page. | Standard symbols, main flow down the page, no overlapping text or lines through boxes, readable at print size, title block on each sheet. The note fits one page and leads with what Keisha must decide or get done before shipping, including the bumpers that need captions written. |

Fatal mistakes:

- capconform.py does not run on the supplied job file, or the output files were not produced by it.
- There is no chart set, or the charts describe a different method from the code.
- Captions follow the picture cuts instead of the sound, so dozens of lines appear over the wrong speech and the pickup narration has none.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
