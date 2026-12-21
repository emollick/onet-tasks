# Write the round scoring program

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › everyday assignment for O\*NET task 24048

> **O\*NET task:** Write code for statistical applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python program that scores interlaboratory wood-pellet testing rounds under a written statistical procedure, then run it on two rounds. |
|:---|:---|
| Employer (invented) | Paint River Interlaboratory Services, LLC, Crystal Falls, MI |
| To hand over | Python program, plus results workbook and mail merge CSV for two rounds |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Schultz <dschultz@paintriverinterlab.com>  
> **To:** Miguel Rivera <mrivera@paintriverinterlab.com>  
> **Cc:** Janet Clark <jclark@paintriverinterlab.com>  
> **Date:** Tuesday, February 17, 2026, 10:52 AM  
> **Subject:** scoring program for WF rounds - need it for 26-1
>
> Miguel,
>
> Two minutes before my next call, so quick. Lucas's scoring workbook is finished. The macros won't run on the new Excel and nobody has the password. I don't want it patched, I want a proper program.
>
> Please write it in Python (the office machine has Python 3 with pandas, numpy and openpyxl, nothing else, so stick to those). I give it a round number, it picks up that round's results and homogeneity files plus the scheme table, does everything in SP-07, and writes:
>
> - the results workbook, `<round>_results.xlsx`, same sheets and columns as the 25-4 one we issued
> - Janet's mail merge file, `<round>_merge.csv`, laid out per her field list
>
> I'll be running it myself for 26-2 in May and Sanjay may add measurands before then, so nothing tied to this round. If it hits an entry or a unit it can't read, I want it to tell me which one, not drop it quietly. Put how to run it at the top of the file, and comment it so whoever comes after you can follow it against SP-07.
>
> Run 25-4 through it first. That one was checked by hand before it went out, so your numbers should match the issued workbook to the last digit. Then run 26-1, which closed Friday.
>
> Send me the .py file and the workbook and merge file for both rounds. Thursday noon if you can. Letters go out Friday and Janet needs the afternoon.
>
> Everything is attached.
>
> Thanks,  
> Denise
>
> *Attachments: SP-07_rev4_Statistical_Evaluation.pdf, WF_scheme_table.csv, WF-25-4_results.csv, WF-25-4_homogeneity.csv, WF-25-4_issued_results.xlsx, WF-26-1_results.csv, WF-26-1_homogeneity.csv, merge_fields.txt*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SP-07\_rev4\_Statistical\_Evaluation.pdf](inputs/SP-07_rev4_Statistical_Evaluation.pdf) · PDF, 122 KB
- [WF-25-4\_homogeneity.csv](inputs/WF-25-4_homogeneity.csv) · CSV table, 2 KB
- [WF-25-4\_issued\_results.xlsx](inputs/WF-25-4_issued_results.xlsx) · Excel workbook, 16 KB
- [WF-25-4\_results.csv](inputs/WF-25-4_results.csv) · CSV table, 11 KB
- [WF-26-1\_homogeneity.csv](inputs/WF-26-1_homogeneity.csv) · CSV table, 2 KB
- [WF-26-1\_results.csv](inputs/WF-26-1_results.csv) · CSV table, 12 KB
- [WF\_scheme\_table.csv](inputs/WF_scheme_table.csv) · CSV table, 1 KB
- [merge\_fields.txt](inputs/merge_fields.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WF-25-4\_merge.csv](output/WF-25-4_merge.csv) · CSV table, 5 KB
- [WF-25-4\_results.xlsx](output/WF-25-4_results.xlsx) · Excel workbook, 16 KB
- [WF-26-1\_merge.csv](output/WF-26-1_merge.csv) · CSV table, 5 KB
- [WF-26-1\_results.xlsx](output/WF-26-1_results.xlsx) · Excel workbook, 16 KB
- [wf\_scoring.py](output/wf_scoring.py) · Python code, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise,
>
> The program is done and both rounds have been run. 25-4 matches the issued workbook in every cell on all four sheets, and the merge file reproduces the two sample rows in Janet's field list. I also recalculated the scores for both rounds with a separate script, and they agreed.
>
> **To run it:** put `wf_scoring.py` in the folder with the scheme table and the round's two files, then type `python wf_scoring.py WF-26-2 --issued 2026-05-22`, using your real issue date. If you leave the date off, it prints today's. I ran it on Python 3.13 here, not on the office machine, so please try it there once before May.
>
> **If it can't read something:** it lists every problem with the file, line, lab, measurand and what was reported, and writes nothing until they are fixed. New measurands only need a row in the scheme table. A new unit conversion is a change to SP-07 section 4 and one line in the program.
>
> **26-1:** 27 labs and 163 accepted entries. Please look at these before the letters go out:
>
> - **Chlorine is not scored for anyone.** Twelve labs reported, but five were below detection. That leaves 7 results and SP-07 needs 8, so the 47.0 mg/kg is indicative only and all twelve letters show NS.
> - **Lab 419, GCV, scores -220.76 (action).** They reported 19.91 / 19.88 as J/g, which is almost certainly MJ/kg. SP-07 says we don't correct units, so it stands. You may want to call them before the letter arrives.
> - **Lab 251, ash:** the replacement values came in Monday 2/16, after closing, with "please use these instead". They were not used, and the on-time result stands (1.07, S).
> - **Lab 608, bulk density:** the resubmission was on time, so it replaced the first entry.
> - **Ash homogeneity** passed only on the expanded limit. Scores are not affected.
>
> **Please check:**
> 1. Is Friday, February 20 the right issue date for 26-1? I assumed so from your note. To change it, rerun with a different `--issued` date.
> 2. Is code B alone right for a below-detection entry in another unit (lab 416, chlorine, "&lt;0.01 %")? SP-07 doesn't say whether it also gets a U. I left the U off because there is no number to convert; scores are the same either way.
>
> **One thing from 25-4, already issued:** lab 749 sent moisture twice. The 15:22 entry (5.91 / 5.89) is marked "corrected - balance tare", but the uncommented 15:42 entry (6.62 / 6.71) was later, so it counted and scored 3.82 (action). That follows SP-07, but they may have sent them in the wrong order. The earlier entry would have scored 0.05.
>
> Files are in `output/`:
> - wf_scoring.py
> - WF-25-4_results.xlsx
> - WF-25-4_merge.csv
> - WF-26-1_results.xlsx
> - WF-26-1_merge.csv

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

- **Nothing**. The program reproduces the hand-checked 25-4 workbook exactly, follows the written procedure for 26-1, and names any entry it cannot read. The letter file matches Janet's field list, so everything can go out as it is.
- **Nothing** (counts). The program reproduces the hand-checked earlier round exactly, follows the written procedure, and handles the new round's odd entries correctly. It names anything it cannot read, and both rounds' files are ready for the letters.
- **Nothing**. The program reproduces the hand-checked earlier round exactly, and an independent recalculation of the new round agreed on every score. It names unreadable entries instead of dropping them, and its instructions are clear.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program reproduces the hand-checked 25-4 workbook exactly and scores 26-1 as the written procedure requires. It names any entry or unit it cannot read, accepts new measurands, and produces a correctly laid out mail merge file. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It reproduces the hand-checked 25-4 workbook exactly in every cell, then scores 26-1 correctly under the written procedure. | It reproduces the hand-checked 25-4 workbook exactly, cell for cell, and applies every SP-07 rule correctly to 26-1. | The program reproduces the hand-checked 25-4 workbook exactly, cell for cell, and applies every SP-07 rule correctly to round 26-1. |
| What holds it back | No cover note tells Denise that 25-4 matched, chlorine went unscored, or lab 419 probably reported calorific value in the wrong unit. | No covering note tells Denise that 25-4 matched, chlorine went unscored, or lab 419 probably reported in the wrong unit. | No cover note confirms the 25-4 match or points Denise to the 26-1 oddities, such as lab 419's likely unit slip. |
| Why this grade | The program runs, matches the issued round exactly and handles the new round's awkward entries by the rules. It names unreadable entries instead of dropping them, and is documented well enough for a successor. | The program ran first time, matched the checked round with no differences, handled a renamed measurand and new round, and named every unreadable entry instead of dropping it. Instructions and comments are clear enough for a successor. | I ran it: the old round matches the issued workbook with no differences, and the new round's files reproduce. Unreadable units stop the run and are named. Instructions and comments are clearer than most professionals would supply. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, reproduces the hand-checked earlier round exactly, and an independent recalculation agreed with the new round's scores. It names entries it cannot read, and the message flags the few judgement calls clearly.
- **Nothing** (counts). The program runs, reproduces the hand-checked earlier round exactly, and applies the written procedure correctly to the new one. Unreadable entries are named, not dropped, and the message flags the few results worth a look before letters go out.
- **Nothing**. The program reproduces the hand-checked earlier round exactly. A separate recalculation agrees with the new round's scores. It names unreadable entries instead of dropping them, and accepts new measurands. The letters file follows Janet's layout.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs, reproduces the hand-checked 25-4 workbook in every cell, and scores 26-1 correctly under the written procedure. It names unreadable entries instead of dropping them, and the message flags the cases needing a decision. No mistakes were found.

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
| What it does best | The program reproduces the hand-checked 25-4 workbook in every cell and stops with an exact list of any entry or unit it cannot read. | The program reproduces the hand-checked 25-4 workbook in every cell and names every unreadable entry by file, line and lab. | The program reproduces the hand-checked 25-4 workbook in every cell and stops with a clear list when it cannot read something. |
| What holds it back | It was not tried on the office machine, and the issue date silently defaults to today if left off. | At roughly a thousand lines, the program is long for an office user, and it was not tried on the office machine. | The program is long for a small office to maintain, and it was not tried on the office machine. |
| Why this grade | I reran it: the old round matches exactly, bad entries are named, and an added measurand works without code changes. The message flags the odd lab results Denise should see before letters go out. | The program ran first time, matched the issued round exactly and refused bad entries with clear messages. The covering note flags the cases Denise must decide on before letters go out, which most people would miss. | I reran it: the earlier round matched the issued workbook exactly and the new round follows the written procedure. Bad entries are named, not dropped, and the message flags the few results needing attention before letters go out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate SP-07 calculation (entry selection, conversions, blunders, Algorithm A, u(xpt), sigma\_pt, homogeneity, scores). Every assigned value, s\*, u, sigma\_pt and score I compared for WF-26-1 and WF-25-4 agreed with the submission.
- Compared WF-25-4\_results.xlsx with the issued workbook cell by cell on all four sheets: 1,615 cells, no difference in value, type, number format or sheet layout.
- Ran wf\_scoring.py on a clean copy of the inputs for both rounds: merge files came out byte-identical to those submitted, and the 26-1 workbook cells were identical.
- Checked the two sample merge rows (labs 272 and 654) against merge\_fields.txt: exact match, with the right field order and decimals.
- 26-1 counts confirmed: 27 labs, 163 accepted, 1 late (251 ASH), 1 replaced (608 BULK), 1 blank (708 DUR), and 17 exception lines with correct codes.
- Chlorine confirmed: N 12, five below detection, p = 7, so the median of 47.0 is indicative only and all labs are NS.
- Ash homogeneity confirmed: ss 0.0187 is above 0.3 sigma\_pt (0.0147) and below the expanded limit (0.0229), so Pass (expanded).
- z' use confirmed for VM and DUR only in 26-1, where u(xpt) is above 0.3 sigma\_pt.
- Message claims checked: 419 GCV -220.76, 251 ASH 1.07, 749 MOIST 3.82, and 0.05 if the earlier 749 entry had been used. All correct.
- Ran a made-up WF-26-2 round with an added measurand: scored correctly with only a new scheme table row.
- Fed in bad numbers, unknown and blank units, an unknown measurand, a missing lab code and a bad date: the program listed each one with file, line, lab and reported value, and wrote nothing.
- Tested variants such as '&lt; 50', 'bdl' and '1,234,567', a measurand with no entries, and a missing input file: all handled sensibly.
- Looked at the 26-1 Summary and Exceptions page images: readable, nothing cut off.

Inspector 2:

- Compared WF-25-4\_results.xlsx with the issued workbook cell by cell (values, types, number formats, column widths, all four sheets): 1,615 cells, no differences.
- Recomputed both rounds from the raw CSVs with my own script (closing time, replacement, unit conversion, blunders, Algorithm A, u(xpt), sigma\_pt, homogeneity, z/z', codes): all Summary, Homogeneity and Scores values agree.
- Reran the submitted wf\_scoring.py on both rounds: merge files are byte-identical to those handed in, and the workbooks have the same contents.
- Checked both sample rows and the header row in merge\_fields.txt against WF-25-4\_merge.csv: exact matches.
- Checked the constants and the F1/F2 table in the code against SP-07 sections 4 to 8: all correct.
- Checked the 26-1 Exceptions sheet against the portal export (L, P, B, U, 1, R, X): 17 lines, all correct. The blank lab 708 DUR entry is rightly left out.
- Fed the program bad input: unknown, blank and spaced units, '6.41\*', 'n.d.', '4,6', '-', an Excel-style date, an unknown measurand. It stops, names file, line, lab, measurand and entry, and writes nothing.
- Added a new measurand, reordered the scheme table and forced a homogeneity failure: the program ran without code changes. A measurand marked Y with no homogeneity data gives a clear stop message.
- Checked the claims in message.md: 27 labs, 163 accepted entries, chlorine with 12 reported, 5 below detection and 7 used, lab 419 at -220.76, lab 251 late at 1.07, lab 749 at 0.05 with the earlier entry. All true.
- Looked at sample page images of the 26-1 workbook (Summary and Exceptions): readable, with no overlaps or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WF-25-4 rerun reproduces WF-25-4\_issued\_results.xlsx to every printed digit, e.g. MOIST assigned 5.901, s\* 0.1716; S homogeneity Fail (ss 7.38 > expanded limit 7.01), so S is scored z' with both u and ss in the denominator; CL lab 654 scores 26.52.
   - The work **agrees**
2. WF-26-1 assigned value / s\* (Algorithm A): MOIST 6.365/0.2077, ASH 0.582/0.0454, VM 83.60/0.752, GCV 19888.6/57.18, N 0.1474/0.01208, S 109.0/11.45, BULK 659.9/6.24, DUR 97.47/0.419.
   - The work **agrees**
3. WF-26-1 CL: N = 12 but 5 entries are below detection (labs 273, 416, 499, 660, 808), so p = 7 &lt; 8: indicative median 47.0 mg/kg and no lab is scored.
   - The work **agrees**
4. WF-26-1 score types: VM and DUR are z' because u(xpt) > 0.3 sigma\_pt (0.251 > 0.180; 0.127 > 0.105); MOIST, ASH, GCV, N, S and BULK are z.
   - The work **agrees**
5. WF-26-1 homogeneity: MOIST, GCV, S Pass; ASH Pass (expanded), ss 0.0187 > 0.3 sigma\_pt 0.0147 but &lt;= expanded limit 0.0229; the rest Not tested.
   - The work **agrees**
6. WF-26-1 action signals, 4: MOIST lab 582 (4.18), GCV lab 419 (-220.76, 19.91/19.88 entered as J/g, left out of the assigned value but scored as reported), GCV lab 843 (-3.94), BULK lab 459 (-3.70).
   - The work **agrees**
7. WF-26-1 warning signals, 6: MOIST 499 (2.33) and 960 (2.20), ASH 198 (2.50) and 650 (-2.49), GCV 228 (2.95), DUR 341 (-2.21).
   - The work **agrees**
8. WF-26-1 exceptions, 17 lines: L ASH 251 (first entry stands); P BULK 608 (656/654 used); 1 DUR 459; R ASH 858; X GCV 419; B S 499 and CL 273, 416, 499, 660, 808; U GCV 122, 292, 608, 778, S 273, BULK 198. Lab 708 DUR blank is not an exception. Merge file has 27 rows, 50 fields.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
