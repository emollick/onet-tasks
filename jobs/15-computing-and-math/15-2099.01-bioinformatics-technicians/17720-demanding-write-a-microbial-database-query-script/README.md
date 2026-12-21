# Write a microbial database query script

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17720

> **O\*NET task:** Write computer programs or scripts to be used in querying databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable script that queries a lab database for corrosion-related microbes, run it for one pipeline client, and explain the results to its engineer. |
|:---|:---|
| Employer (invented) | Sims Bayou Microbial LLC, Houston, TX |
| To hand over | Python script, bug list CSV, results CSV and a one- to two-page Word note |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brenda Clark <brenda@simsbayoumicro.com>  
> **To:** Keoni Singh <keoni@simsbayoumicro.com>  
> **Date:** Monday, March 16, 2026, 9:22 AM  
> **Subject:** query script for Larry's numbers
>
> Hey Keoni,
>
> Larry Harvey at Palmetto Bend wants his Q1 numbers, and he wants the same thing every quarter from now on. His email's in the folder, three questions, pretty clear. Since Tyler left we've got his old SQL and nobody who loves it, so I'd like you to write us a proper query script against the lab database and use it to answer Larry.
>
> What I need back:
>
> 1. **The script.** Python, with pandas if you want it, reading `sbm_lab.sqlite` and never writing to it. Client code and round codes go in on the command line, a CSV comes out. Teresa's going to run it for Chocolate Bayou (CBR) as soon as you're done and for everybody after that, so it can't be wired to Palmetto Bend. Put a few lines at the top, or a short readme, on how to run it.
> 2. **The bug list.** Which names count as sulfate reducers, methanogens and other sulfide makers, in its own CSV that the script reads. We've never had one written down. Use what you know, and cover more than what happens to turn up at Palmetto Bend.
> 3. **The results for Palmetto Bend (PBM).** The script's CSV, one row per tap per quarterly round, all three rounds, with the change from the round before. Columns are your call, but I want to be able to tell from the row itself why a number is or isn't there.
> 4. **A note to Larry.** Word, one page, two at the outside, from me. Answer his three questions so he can act on them. He's a pipeline guy, not a biologist. He'll have the October report open next to it, so if anything we told him then has changed, say so and say what it means for him.
>
> Skip acid producers this time. Nobody's asking.
>
> Everything's in the folder: database, Tyler's notes and SQL, the qPCR SOP, the October report, Latoya's tag list. Friday's fine.
>
> Thanks!  
> Brenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PBM\_Q3-2025\_letter\_report.pdf](inputs/PBM_Q3-2025_letter_report.pdf) · PDF, 4 KB
- [PBM\_tap\_tag\_changes\_rev6.xlsx](inputs/PBM_tap_tag_changes_rev6.xlsx) · Excel workbook, 28 KB
- [RE\_Q1\_bug\_numbers.eml](inputs/RE_Q1_bug_numbers.eml) · email, 2 KB
- [SOP-07\_qPCR\_revC.docx](inputs/SOP-07_qPCR_revC.docx) · Word document, 37 KB
- [db\_notes.md](inputs/db_notes.md) · text, 3 KB
- [sbm\_lab.sqlite](inputs/sbm_lab.sqlite) · SQLite database, 1.5 MB
- [srb\_report\_v3.sql](inputs/srb_report_v3.sql) · SQL code, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bug\_list.csv](output/bug_list.csv) · CSV table, 33 KB
- [Note\_to\_Larry\_Harvey.docx](output/Note_to_Larry_Harvey.docx) · Word document, 41 KB
- [PBM\_Q3-25\_to\_Q1-26.csv](output/PBM_Q3-25_to_Q1-26.csv) · CSV table, 44 KB
- [PBM\_THPS\_slug\_Jan-2026.csv](output/PBM_THPS_slug_Jan-2026.csv) · CSV table, 5 KB
- [README.md](output/README.md) · text, 4 KB
- [tap\_counts.py](output/tap_counts.py) · Python code, 28 KB
- [tap\_tags.csv](output/tap_tags.csv) · CSV table, 2 KB

Note\_to\_Larry\_Harvey.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Larry_Harvey.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Larry_Harvey.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Brenda,
>
> The script, bug list, Palmetto Bend results and two-page note to Larry are ready. **Please read the Line 22 part before the note goes out: our October report called Line 22 clean, and it isn't.** Larry cut its treatment money on the strength of that.
>
> **What the note tells Larry**
> - **Line 22:** All four taps carry 240,000 to 750,000 sulfate reducers per mL in February. Most are *Archaeoglobus*, which the September sequencing primers can't see. Sulfur's gene test on the September extracts found sulfate reducers at all three taps she could still run.
> - **April list:** Five taps rose tenfold or more: 14-MP11.4, 14-MP19.6 (the old 14-V-0196), 22-MP09.9, 14-MP07.8 and 31-MP03.3.
> - **Can't call yet:** PLC-TK-4's February bottle arrived at 27.5 °C with no preservative, so I threw the number out. He needs a resample before he closes the list.
> - **THPS:** It killed over 99% of live cells at the three flowing taps but only 42% in the blind leg. By late February, live cells at MP07.8 were at six times the pre-slug level.
> - **Other October errors:** Four September counts moved a lot. Methanogens were reported "not detected" when that test couldn't detect them.
>
> **Questions for you**
> 1. Can we re-run 22-MP09.9's September sample before Larry spends \$38k there? Its rise rests on one September reading. By the notes, half that filter should be in the -80, and the note offers him the re-run.
> 2. Who pays for the PLC-TK-4 resample? The note asks for one but doesn't mention cost.
> 3. Are you happy leaving *Geobacter* off the sulfide makers? I treated it as an iron reducer. Counting it would put 31-MP08.0 up 12x in that group; it wouldn't change the April list.
> 4. Do you want to reissue the October report?
>
> **For Teresa:** The script runs cleanly for Chocolate Bayou. CB-INJ-A and CB-TK-11 both rose more than tenfold in sulfate reducers from December to February. She should add any client tag changes to `tap_tags.csv` before each run.
>
> **For the bench:**
> - Several undiluted wells read above the top standard and should be re-run at 1:10. They are flagged in the CSV.
> - Extraction blanks were only run on the total bacteria assay.
>
> The SOP sets no cutoffs for inhibited wells, blanks or warm bottles, so I chose them; they're in the readme. I dated the note March 20.
>
> Files are in output/:
> - Note_to_Larry_Harvey.docx
> - PBM_Q3-25_to_Q1-26.csv
> - PBM_THPS_slug_Jan-2026.csv
> - tap_counts.py
> - bug_list.csv
> - tap_tags.csv
> - README.md

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs for both clients and reproduces the results exactly. The five-tap list holds up, and the note plainly corrects October's Line 22 mistake. The known slips are small and change no decision.
- **Nothing** (counts). The script reruns cleanly and reproduces the results, works for the second client, and the note answers all three questions and owns up to the Line 22 error. The known slips change no tap, number or decision.
- **Nothing**. The script reruns to identical results and also works for the other client. The five-tap list, Line 22 correction and chemical treatment answer are sound and clearly explained. The remaining slips are small and change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note says numbers at steady taps move less than twofold between rounds. Tap 31-MP08.0, off the list and not mentioned as an exception, rose 2.8-fold in sulfate reducers from December to February. That is still far below tenfold, so the list stands. *(fact or figure)*
2. The readme and message say lab readings above the test's top standard are flagged in the results file. The script flags a sample only when every reading is too high, so 14-DL-03 and 31-MP08.0 in February carry no flag. The effect on counts is small. *(does not work)*
3. The cover message credits "Sulfur's gene test" on the September samples. No such person exists in the files; S. Medina ran that test. *(wording)*
4. The note's table shades tenfold rises, yet methanogens at 22-MP09.9 go from 43,000 to 490,000 unshaded and unexplained. The two figures come from different tests; the like-for-like rise is 6.4-fold, which only the results file says. *(layout or craft)*

The verdict: The work answers all three of Larry's questions correctly: the right five taps, a clear correction on Line 22 and sound advice on the chemical treatment. The script also runs for another client. Only small slips remain, such as incomplete lab flags and a wrong name.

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
| What it does best | It catches that the October report wrongly called Line 22 clean, leads with that, and gives Larry a defensible five-tap list. | It gets the April list right through several data traps and tells Larry plainly that October's clean verdict on Line 22 was wrong. | It finds that Line 22 was wrongly reported clean and gives Larry five defensible taps, with every uncertain tap explained. |
| What holds it back | The note to Larry is dense, and a few small flags and exceptions, such as 31-MP08.0's 2.8-fold rise, go unmentioned. | The two-page note is dense, and a few small claims, such as steady taps moving under twofold, are slightly loose. | The two-page note is dense, and a few small claims, such as steady taps moving under twofold, are slightly too tidy. |
| Why this grade | The script reruns cleanly for both clients and reproduces the results exactly. It avoids traps most people would miss: renamed taps, blind tests, a spoiled sample. The client note is honest and usable; the remaining slips change no decision. | I ran the script: it reproduces the results file exactly and works for the second client. The note answers all three questions, corrects a costly earlier error and says what cannot be judged. The slips change no decision. | The script runs for both clients and reproduces the delivered results. It avoids the traps in the data that would mislead most analysts, and the note gives Larry clear decisions. The remaining slips change nothing he would do. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran tap\_counts.py on copies of the database for PBM, CBR and LVT: all ran cleanly. The PBM quarterly CSV and the slug CSV came out byte-identical to those submitted, and the database checksum did not change.
- Recalculated every PBM sulfate reducer, methanogen and other-sulfide count with separate code (SOP-07 formula, void plate and inhibited wells dropped, TBAC for bacteria, TARC for archaea): all agree with the CSV and with the note's page 2 table.
- Checked the April list: 14-MP11.4 at 44x, 14-MP19.6 at 32x, 22-MP09.9 at 23x by dsrA, 14-MP07.8 at 19x and 31-MP03.3 at 33x are all confirmed. No other tap with a usable pair of samples reaches tenfold.
- Checked the trap samples: the PLC-TK-4 warm bottle is rejected, the 31-MP03.3 preserved sample is kept, the PLC-PR-1 swab is not compared with debris, 14-V-0196 is joined to 14-MP19.6, and 31-V-0129 is kept apart from 31-MP13.7. All correct.
- Checked the Line 22 correction: Archaeoglobus is 96 to 99% of sulfate reducers there, the 27F primers miss it, and the September dsrA results are present for three taps. Correct.
- Checked the THPS ATP figures and percentages against atp\_result: correct.
- Checked the October report comparisons (14-MP02.1, 31-MP08.0, 14-MP11.4, 31-MP10.5): correct.
- Read the bug list groups and reasons, including old SILVA 132 names and near-miss names: found no misclassification that affects a result.
- Tried script edge cases (bad client, client with no samples in a round, one round only, lower-case codes, failed library, missing extraction): each gave a sensible message or a reasoned row.
- Viewed both pages of the note: two pages, readable, and the shading matches the tenfold rises.
- Checked the above-top-standard flags against the raw wells: two PBM February samples are not flagged.

Inspector 2:

- Ran tap\_counts.py for PBM (quarterly and slug rounds): both output files are byte-identical to the submitted CSVs, and the database checksum is unchanged.
- Rebuilt every PBM and CBR count independently (SOP-07 formula, void plate and inhibited wells dropped, TBAC for bacteria, TARC for archaea). All sulfate reducer, methanogen and other sulfide maker values match the CSV.
- April list: the same five taps come out at tenfold or more (44x, 32x, 23x, 19x, 33x). No tap is missing or wrongly included.
- Traps checked and handled correctly: 14-V-0196 to 14-MP19.6 retag, 31-V-0129 to 31-MP13.7 relocation, swab against debris at PLC-PR-1, warm PLC-TK-4 bottle, preserved 31-MP03.3 tube, inhibited 14-MP07.8 wells, PLC-TK-2 at blank level.
- Line 22: September dsrA recalculates to 378,000, 444,000 and 25,500 per mL. The correction to the October report is right.
- THPS: ATP kill percentages, the 42% blind-leg drop and the February rebound ratios all recalculate.
- October comparisons (14-MP02.1, 31-MP08.0, 14-MP11.4, 31-MP10.5) match the PDF and my recount.
- Note page 2 table checked against the CSV: values, shading and footnotes agree. The note is two pages and legible.
- Script run for CBR, LVT, lower-case client, single round, bad client, bad round, failed library and inhibited-only wells: sensible output or clear errors in every case.
- Geobacter claim (31-MP08.0 up 12x if counted) recalculates to 12.0x.
- README statements on internal control spread, receipt temperatures and hours, and extraction kits match the database.
- Compared the README and message claim that wells above the top standard are flagged with the raw wells: three PBM samples are not flagged.
- Bug list: every sulfide or methane genus in the database is covered, old and new names. No wrong grouping found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE NUMBERS ARE REACHED<br>For each extract, take qPCR wells from plates with status "complete". Drop wells with no amplification or with the internal control (ipc\_cq) more than about 2 cycles later than the plate's ntc\_ipc\_cq. Average copies\_rxn x dilution / template\_ul over the rest, then multiply by elution\_ul / (input\_amount x fraction\_extracted). Use the library with qc\_status "pass". Bacterial group count = group reads / all bacterial reads x TBAC. Archaeal group count = group reads / all archaeal reads x TARC. Add the two. The alternative, group reads / all reads x (TBAC + TARC), agrees within about 10% and is equally acceptable where TARC was run. The field duplicate at 22-MP06.5 in Q4-25 may be averaged or left out.
   - The work **agrees**
2. PALMETTO BEND, 16S copies per mL (per g or per cm2 at PLC-PR-1). Each figure is Q3-25 / Q4-25 / Q1-26.<br>14-DL-03: SRB 2,400,000 / 2,800,000 / 3,300,000; methanogens n/a / 510,000 / 690,000; other sulfide makers 9,200 / 8,900 / 20,000<br>14-MP02.1: SRB 20,000 / 25,000 / 24,000; methanogens n/a / 58,000 / 53,000; other sulfide makers 120,000 / 180,000 / 94,000<br>14-MP07.8: SRB 39,000 / 45,000 / 840,000; methanogens n/a / 32,000 / 820,000; other sulfide makers 1,500 / 760 / 24,000<br>14-MP11.4: SRB 13,000 / 560,000 / 650,000; methanogens n/a / 230,000 / 310,000; other sulfide makers 420 / 2,500 / 8,900<br>14-MP15.0: SRB 26,000 / 22,000 / 34,000; methanogens n/a / 66,000 / 95,000; other sulfide makers 14,000 / 15,000 / 750,000<br>14-MP19.6: SRB 7,600 / 240,000 / 230,000; methanogens n/a / 120,000 / 110,000; other sulfide makers 390 / 3,600 / 2,600<br>14-MP22.3: SRB 4,700 / 5,100 / 5,000; methanogens n/a / 26,000 / 28,000; other sulfide makers 900 / 510 / 550<br>22-MP01.2: SRB 7,800 / 490,000 / 500,000; methanogens n/a / 590,000 / 620,000; other sulfide makers 0 / 0 / 0<br>22-MP06.5: SRB 18,000 / 460,000 / 430,000; methanogens n/a / 360,000 / 340,000; other sulfide makers 0 / 0 / 0<br>22-MP09.9: SRB 4,600 / 670,000 / 750,000; methanogens n/a / 480,000 / 520,000; other sulfide makers 0 / 0 / 0<br>22-MP12.3: SRB 6,000 / 250,000 / 240,000; methanogens n/a / 460,000 / 460,000; other sulfide makers 0 / 0 / 0<br>31-MP03.3: SRB 9,100 / 11,000 / 380,000; methanogens n/a / 25,000 / 160,000; other sulfide makers 0 / 0 / 0<br>31-MP08.0: SRB 6,900 / 8,900 / 25,000; methanogens n/a / 40,000 / 140,000; other sulfide makers 4,500 / 5,500 / 42,000<br>31-MP10.5: SRB 180,000 / 150,000 / 190,000; methanogens n/a / 48,000 / 62,000; other sulfide makers 0 / 0 / 0<br>31-MP13.7: SRB n/a / 170,000 / 170,000; methanogens n/a / 76,000 / 85,000; other sulfide makers n/a / 0 / 0<br>31-MP16.2: SRB 6,100 / 7,200 / 6,600; methanogens n/a / 21,000 / 18,000; other sulfide makers 0 / 0 / 0<br>31-V-0129: SRB 4,900 / n/a / n/a; methanogens n/a / n/a / n/a; other sulfide makers 0 / n/a / n/a<br>PLC-PR-1: SRB 31,000,000 / 120,000 / 65,000,000; methanogens n/a / 50,000 / 9,900,000; other sulfide makers 110,000 / 1,300 / 90,000<br>PLC-TK-4: SRB 22,000 / 26,000 / 5,100,000; methanogens n/a / 34,000 / 1,100,000; other sulfide makers 0 / 0 / 0<br>PLC-WI-1: SRB 27,000 / 42,000 / 48,000; methanogens n/a / 170,000 / 220,000; other sulfide makers 59,000 / 140,000 / 4,400,000<br>PLC-TK-2: not reportable in any round. Wells read about 55 to 70 copies, against about 85 to 155 in the extraction blanks. Any sulfate reducer figure is under 1 per mL.<br>PLC-PR-1 is per gram of debris in Q3-25 and Q1-26, per cm2 of swab in Q4-25.<br>n/a for methanogens in Q3-25 means not measurable with the September primers. Line 22 sulfate reducers in Q3-25 are a lower bound (bacterial part only).<br>The "other sulfide makers" figures count Desulfuromonas, Halanaerobium, Dethiosulfovibrio and Desulfitobacterium. Counting Acetomicrobium/Anaerobaculum, Petrotoga, Thermococcus or Geobacter there is defensible and raises some taps (31-MP08.0 goes to about 1,100,000 in February with Geobacter). Do not mark that down.
   - The work **agrees**
3. dsrA on Line 22, copies per mL, Q3-25 / Q4-25 / Q1-26: 22-MP01.2 380,000 / 450,000 / 460,000. 22-MP06.5 440,000 / 380,000 / 420,000. 22-MP09.9 25,000 / 580,000 / 640,000. 22-MP12.3 none / 200,000 / 210,000. Elsewhere, 14-MP15.0 12,000 to 18,000 and PLC-WI-1 21,000 to 20,000 from December to February, which confirms no tenfold rise.
   - The work **agrees**
4. TENFOLD LIST (five taps): 14-MP11.4 Sept to Dec 44x. 14-MP19.6 (was 14-V-0196) Sept to Dec 32x. 22-MP09.9 Sept to Dec 23x by dsrA. 14-MP07.8 Dec to Feb 19x. 31-MP03.3 Dec to Feb 33x.<br>CANNOT BE CALLED: 22-MP12.3 Sept to Dec. PLC-TK-4 Dec to Feb (apparent 190x). PLC-PR-1 both intervals (debris to debris, Sept to Feb, is about 2x). PLC-TK-2. 31-MP13.7 Sept to Dec (apparent 34x if wrongly joined to 31-V-0129; Dec to Feb is flat).<br>NOT RISES: 22-MP01.2 and 22-MP06.5 (primer change). 14-MP15.0 (1.6x), PLC-WI-1 (1.1x), 31-MP08.0 (2.8x), and all others.<br>A worker who lists 14-MP11.4 or 14-MP19.6 with a caution that the interval spans the primer change is still right: both rises are bacterial and both primer sets see those bacteria.
   - The work **agrees**
5. THPS SLUG, cellular ATP in pg/mL, before / two days after / late February: 14-MP02.1 312 / 1.4 / 38. 14-MP07.8 421 / 2.2 / 2,640. 14-MP15.0 263 / 1.1 / 96. 14-DL-03 884 / 515 / 1,120. Sulfate reducer DNA counts changed by 0% to -17% over the same two days. Sound advice: the product works where it flows, one slug did not hold for six weeks at 14-MP07.8, and it does not reach the blind leg. That supports changing how it is applied, or how often, rather than simply renewing or cancelling. Any advice in that direction is acceptable. ATP covers all living microbes, not only sulfate reducers.
   - The work **agrees**
6. CHOCOLATE BAYOU (CBR), for c12. Each figure is Q4-25 / Q1-26, per mL.<br>CB-HTR-OUT: SRB 190,000 / 180,000; methanogens 170,000 / 160,000; other sulfide makers 0 / 0<br>CB-INJ-A: SRB 15,000 / 240,000; methanogens 27,000 / 310,000; other sulfide makers 540 / 4,700<br>CB-POND-1: SRB 68,000 / 52,000; methanogens 81,000 / 67,000; other sulfide makers 0 / 0<br>CB-REC-3: SRB 31,000 / 46,000; methanogens 150,000 / 200,000; other sulfide makers 580,000 / 1,400,000<br>CB-SEP-2: SRB 6,000 / 16,000; methanogens 39,000 / 76,000; other sulfide makers 17,000 / 450,000<br>CB-TK-11: SRB 9,500 / 200,000; methanogens 23,000 / 110,000; other sulfide makers 0 / 0<br>Common wrong results: CB-SEP-2 at about 450,000 with a 20x rise means names containing "desulf" were matched. CB-INJ-A with a rise of 8.5x or less means inhibited wells were kept. CB-HTR-OUT at about 130,000 means TARC was not used.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Names do not match function. The database has no function column and the old SQL counts everything in class Deltaproteobacteria. That includes Desulfuromonas, Geobacter and Syntrophus, which do not reduce sulfate, and misses Desulfotomaculum, Desulfosporosinus, Thermodesulfobacterium, Thermodesulfovibrio and the archaeon Archaeoglobus. Matching on "Desulf" also fails. Many sequences carry names from only one of two taxonomy releases, and the main sulfate reducer at 31-MP03.3 in February is named only to family. A professional writes a genus list from knowledge, adds family-level rules, and takes the newest release available for each sequence.
- The primers changed between September and December. The 27F/519R pair (primer\_set table) amplifies bacteria only, so September libraries cannot show archaea: no methanogens and no Archaeoglobus. On hot Line 22 this creates a false jump in sulfate reducers of 25x to 150x. The dsrA results run in November on the September extracts show that 22-MP01.2 and 22-MP06.5 were flat and 22-MP09.9 really rose. 22-MP12.3 has no September dsrA, so it cannot be called.
- The total counts have traps of their own. TBAC measures bacteria only, so archaea must be scaled on TARC. At 14-MP07.8 in February (and CB-INJ-A for the other client) the undiluted wells are inhibited: the internal control comes up about 5 cycles late and the 1:10 wells read about 40 times higher after correction. Using the undiluted wells hides a 19x rise, and averaging all wells gives about 9.6x, just under the line.
- Some rounds cannot be compared. PLC-TK-4 sat warm and unpreserved for six days. 31-MP03.3 was in the same late box but was filtered in the field into DNA/RNA Shield, which holds DNA at room temperature, so it is valid. PLC-PR-1 changes between debris and swab. PLC-TK-2 is below the extraction blanks. The tag list shows 14-V-0196 to 14-MP19.6 is the same valve, so join them, while 31-V-0129 to 31-MP13.7 is a different place, so do not.
- The biocide question looks like a DNA question but is not one. DNA from killed cells lasts for days, so 16S counts two days after the slug fell by 17% at most. The atp\_result table, which nobody points to, shows the kill at three taps, the failure in the no-flow blind leg and the regrowth at 14-MP07.8 six weeks later.
- The October report was wrong and the client acted on it. It called Line 22 clean and methanogens absent, and Larry cut Line 22 from the treatment budget. A professional says so directly and gives the corrected picture.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Sulfate reducer counts away from Line 22 are right for sampled check rows. | In the Palmetto Bend CSV these sulfate reducer values are each within 25%: 14-MP02.1 Q4-25 25,000/mL; 14-DL-03 Q1-26 3,300,000/mL; 14-MP07.8 Q1-26 840,000/mL; 14-MP11.4 Q4-25 560,000/mL; 31-MP03.3 Q1-26 380,000/mL; 31-MP10.5 Q3-25 180,000/mL; PLC-PR-1 Q3-25 31,000,000/g; PLC-WI-1 Q1-26 48,000/mL. All 8 correct. |
| c2 | 8 | Line 22 sulfate reducers in Dec and Feb include the archaeal ones, correctly scaled. | Sulfate reducers per mL, Q4-25 then Q1-26, within 30%: 22-MP01.2 490,000 and 500,000; 22-MP06.5 460,000 and 430,000; 22-MP09.9 670,000 and 750,000; 22-MP12.3 250,000 and 240,000. This needs Archaeoglobus counted and the archaeal 16S assay (TARC) used, not only the bacterial one (TBAC). dsrA copies shown as the headline measure also earn full points if labelled as such and 16S counts are also in the CSV. |
| c3 | 6 | September methanogens are shown as not measured, not as zero or not detected. | All September (Q3-25) methanogen cells are blank or marked not measured, with the stated reason that the 27F/519R primers amplify bacteria only. The September mcrA results on Line 22 (about 350,000, 190,000 and 43,000 copies/mL at 22-MP01.2, 22-MP06.5 and 22-MP09.9) are used or shown. |
| c4 | 9 | 22-MP01.2 and 22-MP06.5 are kept off the tenfold list as an artifact of the primer change. | Neither tap is listed as a rise for September to December. The apparent jumps (about 63x and 25x in 16S counts) are put down to the November primer change, and the flat dsrA results are cited: 22-MP01.2 about 380,000 to 450,000; 22-MP06.5 about 440,000 to 380,000 copies/mL. |
| c5 | 8 | 22-MP09.9 is listed as a real rise and 22-MP12.3 is called undetermined. | 22-MP09.9 is on the tenfold list for September to December on the strength of dsrA, about 25,000 to 580,000 copies/mL, 23x. 22-MP12.3 is stated as cannot be determined for that interval, because its September extract was used up and has no dsrA result. It is neither listed as a rise nor called flat. |
| c6 | 10 | The four other real tenfold rises are all on the list sent to Larry. | All four are listed, each with the right interval and a ratio within 30%: 14-MP07.8 Dec to Feb, 19x; 14-MP11.4 Sept to Dec, 44x; 14-MP19.6 Sept to Dec, 32x (joined to its old tag 14-V-0196); 31-MP03.3 Dec to Feb, 33x. |
| c7 | 8 | Four taps whose apparent rise cannot be trusted are kept off, each with its reason. | None of these is listed as a confirmed rise, and each has its reason: PLC-TK-4 Feb (unpreserved, 6 days in transit, arrived at 27.5 °C, so the bugs may have grown in the bottle; resample); PLC-PR-1 (debris, then swab, then debris, so per gram against per cm²); PLC-TK-2 (total 16S is below the extraction blanks); 31-MP13.7 (new location, not the old 31-V-0129 tap). |
| c8 | 4 | Rises in bugs that are not sulfate reducers are reported, but not as sulfate reducer rises. | 14-MP15.0, PLC-WI-1 and 31-MP08.0 are not on the tenfold list. The note or CSV shows the December to February rise in other sulfide makers at 14-MP15.0 (Desulfuromonas, about 15,000 to 750,000/mL, roughly 50x) and at PLC-WI-1 (Halanaerobium, about 140,000 to 4,400,000/mL, roughly 31x), and the note tells Larry about at least one of them. |
| c9 | 9 | The THPS answer rests on ATP, not DNA, and separates the taps and the later regrowth. | The note says all of this. Live-cell ATP fell over 99% within two days at 14-MP02.1 (312 to 1.4), 14-MP07.8 (421 to 2.2) and 14-MP15.0 (263 to 1.1 pg/mL). The blind leg 14-DL-03 fell only about 42% (884 to 515), so the slug did not do the job there. By late February 14-MP07.8 was back above its starting level (2,640). DNA counts barely moved because DNA from dead cells persists, so they cannot show a kill at two days. |
| c10 | 8 | The note corrects the October report and tells Larry not to rely on Line 22 being clean. | The note says plainly that Line 22 was not clean in September (dsrA about 380,000 and 440,000 copies/mL at 22-MP01.2 and 22-MP06.5) and that leaving it out of the 2026 treatment budget should be revisited. It withdraws "methanogens not detected". It also corrects at least two tap values: 31-MP08.0 (120,000, should be about 7,000), 31-MP10.5 (11,000, should be about 180,000), 14-MP02.1 (140,000, should be about 20,000), 14-MP11.4 (750, should be about 13,000). |
| c11 | 8 | The bug list sorts names by what the organisms do, not by how the name looks. | Open the bug list CSV. Sulfate reducers include Archaeoglobus, Thermodesulfobacterium, Thermodesulfovibrio, Desulfotomaculum, Desulfosporosinus and at least two renamed genera (such as Oleidesulfovibrio, Pseudodesulfovibrio, Desulfofundulus). They exclude Desulfuromonas, Desulfitobacterium, Geobacter and Syntrophus. Halanaerobium and Desulfuromonas are under other sulfide makers. Reads named only to family Desulfovibrionaceae count as sulfate reducers, through the list or the script. |
| c12 | 8 | The script gives right answers for the second client, Chocolate Bayou (CBR). | Run the script for client CBR, rounds Q4-25 and Q1-26, using its own instructions. It finishes without edits. Sulfate reducers in Q1-26 are within 30% of: CB-HTR-OUT 180,000; CB-INJ-A 240,000; CB-POND-1 52,000; CB-REC-3 46,000; CB-SEP-2 16,000; CB-TK-11 200,000 per mL. Only CB-INJ-A (16x) and CB-TK-11 (21x) come out as tenfold rises. |
| c13 | 3 | Each CSV row explains its own gaps and non-comparisons. | Every blank, partial or non-comparable value in the Palmetto Bend CSV has a specific plain reason in its own row (for example primer change, different matrix, tap moved, below blank, warm transit, inhibited neat wells dropped). Reasons come from the script, not typed in afterwards. |
| c14 | 3 | A pipeline engineer could act on the note without help. | The note is two pages or less, opens with the answers, gives the April list as a clear table or list with numbers, uses plain words for any lab term, and says what to do about the taps that cannot be called. |

Fatal mistakes:

- The script does not run, or it writes to or alters the lab database.
- The note tells Larry that Line 22 is still clean, or that leaving it out of the treatment budget still holds.
- The results were typed in or computed outside the script, so the script does not produce the CSV handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
