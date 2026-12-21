# Rewrite the meter read validation program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1273

> **O\*NET task:** Write, analyze, review, and rewrite programs, using workflow chart and diagram, and applying knowledge of computer capabilities, subject matter, and symbolic logic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a utility's old Perl meter-read validation script in Python to a revised flow chart, run it on one night's reads, and list what changed. |
|:---|:---|
| Employer (invented) | Patapsco Gas & Electric Company, Baltimore, MD |
| To hand over | Python program, its two output files for one cycle, and a CSV of changed meters |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 12) |
| Left for a person after the AI | **60 minutes**, so 90.9% of a person's time is saved (three judges: nothing, nothing, 45 minutes; three more on the confirmed mistake: 50 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#mtc-apps**, Thursday, March 12, 2026
>
> **Gabriel Jensen** 9:14 AM  
> morning! ok so mtrval.pl, the nightly meter read validation. It's finally your turn with it, sorry 😅
>
> **Gabriel Jensen** 9:15 AM  
> I need it rewritten in Python as mtrval.py, with the rev 4 logic. The flow chart is redone (mtrval_flow_rev4.pdf, 4 sheets) and the numbered triangles are what's new. Anything the chart doesn't cover, do what the Perl does.
>
> **Gabriel Jensen** 9:17 AM  
> same command line, same file names, same layouts and return codes, because the scheduler and the CIS loader aren't changing. New server has Python 3.9 and nothing extra installed, so standard library only please
>
> **Gabriel Jensen** 9:18 AM  
> and please don't just translate it line by line, all the gotos and globals... Jacob and Dylan have to live with this one after us
>
> **Tiffany Tanaka** 9:24 AM  
> hi! billing exceptions here 👋 could I also get a list of what comes out different? Tuesday's cycle 07 is the one I know best. My team worked those holds by hand, and it's the night that 99,991 kWh bill went through on a brand new account 😬
>
> **Gabriel Jensen** 9:26 AM  
> oh yes good idea. So run the new one on 3/10. Inputs are in the folder, plus what the Perl really put out that night (the two old_ files)
>
> **Tiffany Tanaka** 9:29 AM  
> csv is great. One row per meter where the disposition, reason or usage changed, old and new next to each other, and which triangle number did it. I don't need the ones where only the expected usage moved, that'll be nearly everybody
>
> **Gabriel Jensen** 9:31 AM  
> so, to hand over:
> - mtrval.py
> - valout_20260310.dat and valctl_20260310.txt from the new program
> - changes_20260310.csv for Tiffany
>
> Robert wants to look through the code Monday morning, so end of day tomorrow would be lovely. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [hdd\_daily.csv](inputs/hdd_daily.csv) · CSV table, 3 KB
- [mstr\_20260310.txt](inputs/mstr_20260310.txt) · text, 80 KB
- [mtrval.parm](inputs/mtrval.parm) · PARM file, 1 KB
- [mtrval.pl](inputs/mtrval.pl) · PL file, 8 KB
- [mtrval\_flow\_rev4.pdf](inputs/mtrval_flow_rev4.pdf) · PDF, 44 KB
- [old\_valctl\_20260310.txt](inputs/old_valctl_20260310.txt) · text, 2 KB
- [old\_valout\_20260310.dat](inputs/old_valout_20260310.dat) · DAT file, 70 KB
- [reads\_20260310.dat](inputs/reads_20260310.dat) · DAT file, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [changes\_20260310.csv](output/changes_20260310.csv) · CSV table, 26 KB
- [mtrval.py](output/mtrval.py) · Python code, 22 KB
- [valctl\_20260310.txt](output/valctl_20260310.txt) · text, 2 KB
- [valout\_20260310.dat](output/valout_20260310.dat) · DAT file, 70 KB

Covering note. The graders had it too.

> Gabriel, Tiffany: `mtrval.py` is done and run on 3/10, and the three output files are with it. It ended with return code 4, the same as the Perl that night, from the same 6 duplicates and 4 unmatched reads.
>
> **3/10, old against new**
>
> | | Old | New |
> |---|---|---|
> | BILL | 918 | 982 |
> | ESTM | 109 | 71 |
> | HOLD | 114 | 88 |
>
> **How I checked it:** The Perl reproduces your two old files exactly. I wrote a second, separate version of the logic with each triangle switchable. With all triangles off it matches the old valout, and with all on it matches the new one. I only had Python 3.13 here. The code sticks to 3.9 syntax and the standard library, but run it once on the new server.
>
> **Tiffany, your list**
> - It has 177 meters. 70 are estimates where only the usage changed (triangle 1), and 107 changed disposition or reason.
> - **Released and held:** 47 of the old holds now bill, and 21 meters that went through are now held. 17 of those 21 are ME, too many estimates in a row, so they need a field visit.
> - **The 99,991 kWh bill:** that's account 4107046193. It is now held as NR with zero usage, because the reading slipped from 81352 to 81343 (triangle 5).
> - **Other new accounts:** 12 meters with no history still bill unchecked as BILL NH, the largest at 3,539 kWh (4108472779). Triangle 5 only catches readings that go backwards.
> - Four rows name two triangles. "1 and 4" means it took both, and "1 or 2" means either alone would have done it. I added a plain-words reason and the expected usage to each row.
>
> **Gabriel, before this goes live**
> 1. **Degree days:** `hdd_daily.csv` must have the run date's row before CSMV0410 starts, or the job stops with rc 8. It also stops if any day a meter needs is missing. The file starts 11/01/2025, so one active meter last read before 10/31 would stop the whole cycle. The oldest on cycle 07 is 2/06.
> 2. **Dead meters:** with the minimum difference, a meter showing zero use bills as OK when its expected usage is small. None did on 3/10, but 33 active meters on this cycle are low enough, 32 of them residential gas. Summer gas will have more. Is that what you want, or should zero use always be held? I followed the chart.
> 3. **Stricter than the Perl:** it also stops with rc 8 if the reads file has no header, or if a master line has fewer than 15 fields.
> 4. **Don't load the new valout:** it has the same name as the file that ran on 3/10.
>
> Files are in output/:
> - mtrval.py
> - valout_20260310.dat
> - valctl_20260310.txt
> - changes_20260310.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program follows the new flow chart. An independent rebuild matched all 1,141 result lines, and the change list has exactly the right 177 meters with correct figures. The code is clear enough for others to maintain.
- **Nothing** (counts). The program follows the new flow chart, runs cleanly and reproduces the delivered output files exactly. The list for Tiffany has every changed meter, with correct old and new values and sensible reasons.
- **Nothing**. The new program follows the revised chart. A separate rebuild of the rules matched all 1,141 meter lines, the change list is complete and correct, and the code is clear enough for others to maintain.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The new program follows the revised flow chart, and an independent recalculation matched all 1,141 output lines. The change list has exactly the right 177 meters with sound reasons, and the 99,991 kWh bill is now held. No mistakes were found.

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
| What it does best | The program follows every rule on the new chart, reproduces its delivered outputs exactly, and is cleanly organised for the people who will maintain it. | It follows every rev 4 chart rule correctly in readable, well-structured Python, and its output files reproduce exactly when the program is rerun. | The rewrite follows every rev 4 rule, reproduces its delivered outputs exactly when rerun, and is cleanly structured for the people who will maintain it. |
| What holds it back | It comes without tests or a short note on small behaviour choices, such as stopping on malformed master lines the old script tolerated. | No tests or short handover note come with it, and a few change rows give joint causes like "1 or 2" that Tiffany must interpret. | No handover note or tests; nothing summarises the changes or flags that a missing degree day or bad master field stops the whole run. |
| Why this grade | I reran the program and got identical files. The change list holds exactly the 177 meters that changed, with the right triangle and a plain explanation for each. The code is readable and ready for Monday's review. | The new program follows the revised rules, keeps the file layouts and is easy to maintain. The change list covers all 177 affected meters, each with a plain reason, including the 99,991 kWh bill, which is now held. | The new program runs, matches the redesigned rules and keeps the old file layouts. The change list has exactly the right 177 meters, each with its cause in plain words, including the 99,991 kWh bill now held. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The program follows the new chart, its output reproduces exactly, and Tiffany's list matches every real change. A corrupt master record would stop the run, but with a clear message naming the problem, and the data supplied has none.
- **Nothing** (the middle answer). The program follows the new chart, reruns to identical files, and Tiffany's list matches every real change. Stopping on a corrupt meter record is unannounced, but it names the meter, and none of the 1,162 meters supplied triggers it.
- **45 minutes**. The new rules, the March 10 results and Tiffany's list all check out. But one bad meter record stops a whole night's billing where the old program usually carried on, and nobody was told.
  - Change the program so one meter with a blank or bad date, dial count or multiplier is held or skipped, not stopping the whole night's run; then retest. (45 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**. Make the program handle a meter with a bad date, dial count or multiplier on its own and finish the run, then test such cases and correct the message.
- **60 minutes** (counts). Change the program so a bad date, dial count or multiplier affects only that meter and the run finishes, test each case, rerun 3/10, and correct the message.
- **60 minutes**. Make a bad date, dial count or multiplier affect only that meter, holding or passing it as the old program would, then test each case and correct the message.

### Confirmed mistakes

Mistakes that matter:

1. One blank or invalid date, or a zero or blank dial count or multiplier even on an inactive meter, stops the whole night's run with no output. The old program finishes. The message lists only two other added stops, so nobody is warned. *(reasoning or advice)*

The verdict: The new program follows the revised chart, and its March 10 results, control report and 177-row change list all check out. Its one fault is that a single bad date or meter setting can stop a whole night's run, and the message does not say so.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It follows the new flow chart correctly, and gives billing an exact 177-meter change list with the cause of each change in plain words. | It follows the new flow chart exactly, and the change list is complete, with a correct triangle and plain-words reason for each of 177 meters. | It follows every new chart rule correctly, and its change list matches the old and new outputs on all 177 meters with clear reasons. |
| What holds it back | One bad date, or a zero dial count or multiplier, stops the whole night's run where the old program finished, and nobody is told. | One bad date or zero multiplier on a single meter stops the whole night's run, and the message does not warn of it. | One bad date, dial count or multiplier on a single meter stops the whole night's run, and the message never warns of it. |
| Why this grade | The program reran cleanly, matched its own files and followed the chart. The code is easy to maintain and the change list is complete. The unannounced stop on bad data is a real but easily fixed gap. | The program reproduces its outputs, follows the new rules and is easy to maintain. The billing list is complete and well explained. It stops too readily on one bad record, but no 3/10 meter triggers that and the fix is small. | The program runs, follows the new rules and produces correct files. The code is easy to maintain and the message raises useful live risks. The unannounced stop on bad data needs a small fix, but did not affect this run. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran mtrval.py on the 3/10 inputs: rc 4, and valout and valctl came out byte-identical to the submitted files.
- Ran mtrval.pl on the same inputs: it reproduces both old\_ files exactly, as the message says.
- Wrote my own version of the chart (exact fractions, each triangle switchable). With triangles off, all 1,141 lines match the old valout. With all on, all 1,141 match the new one.
- Read all four chart sheets against the code (EXP, HDD window, TOL and minimum difference, MAX\_EST, type C, rollover, OE/NR, cons est): no difference found.
- changes\_20260310.csv: exactly the 177 meters whose disposition, reason or usage changed. Every old and new value, meter number and rate agrees with the two valout files.
- Switched each triangle on and off for all 177 rows: every triangle number is right, including the four rows that name two.
- Checked the numbers in the 'why' texts for the triangle 1 releases and the triangle 2, 3 and 5 rows: they agree with the master, the reads and the parm file.
- Message figures (70 and 107, 47 released, 21 newly held with 17 ME, 12 BILL NH with a top of 3,539 kWh, 33 low-expected meters with 32 gas, oldest read 2/06): all confirmed.
- Failure cases (missing HDD file or row, read before the HDD file starts, no date argument, missing reads file): rc 8. Where I listed the folder afterwards, no output had been written. CRLF input gives the same valout.
- The code parses under Python 3.9 grammar and imports only the standard library.
- Put a bad value in one record (blank read date, MULT 0, blank DIALS): the new program stops with rc 8 where the Perl finishes with rc 4.

Inspector 2:

- Ran mtrval.py on the 3/10 inputs under Python 3.13 and 3.9.25: rc 4 both times, and valout and valctl are byte-identical to the files handed in
- Ran mtrval.pl on the same inputs: it reproduces both old\_ files exactly
- Wrote a separate exact-arithmetic version of the rev 4 chart with switchable triangles: all off matches the old valout, all on matches the new valout, all 1142 lines
- Rebuilt the changes list: the same 177 meters, every old/new value matches, and the triangle attribution matches on every row, including the four that name two
- Checked the message figures (918/109/114 to 982/71/88, 70 usage-only, 107 disposition or reason, 47 released, 21 newly held, 17 ME, 12 NH with 3,539 the largest, 33 low-expected meters of which 32 gas, oldest PREV\_DT 2/06): all correct
- Account 4107046193: 81352 to 81343 gives 99,991 under the Perl, and is now HOLD NR with zero usage, as stated
- Compared the code with all four flow chart sheets (rollover limits, ME, customer card type C and cons est, MX and BR order, TOL limits, what each outcome writes): it agrees
- CRLF inputs, a wrong trailer count and a missing HDD run date: handled as the Perl or the chart requires
- Bad-data cases (blank or zero read date, blank PREV\_DT, inactive meter with blank DIALS and MULT): the Perl finishes rc 4, the Python stops rc 8 with no output

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New valout\_20260310.dat has 1,141 detail lines in 62-byte layout, in master order, plus trailer TRAILER0001141000001477719 (total usage 1,477,719). The old run also has 1,141 lines, total 2,946,321.
   - The work **agrees**
2. New dispositions: BILL 982 (OK 970, NH 12); ESTM 71 (SK 37, MR 26, BR 8); HOLD 88 (ME 17, HI 16, OE 14, LO 11, ZU 9, MX 8, NR 7, UI 3, NH 3). Old: BILL 918, ESTM 109, HOLD 114.
   - The work **agrees**
3. New usage by disposition, kWh / therms: BILL 1,190,739 / 41,428; ESTM 199,142 / 5,521; HOLD 38,026 / 2,863.
   - The work **agrees**
4. Control report run counts are unchanged from the old run: 1,139 reads, 6 duplicates dropped (last in file wins), 4 reads not on master, 1,162 meters, 21 inactive with no action. Return code 4, because there are unmatched reads and duplicates.
   - The work **agrees**
5. changes\_20260310.csv has 177 rows: 107 with a changed disposition or reason, and 70 still ESTM with the same reason but a different usage because expected usage is now weather based (change 1).
   - The work **agrees**
6. Disposition and reason moves: HOLD HI to BILL OK 33; HOLD LO to BILL OK 14; ESTM CU to BILL OK 20 and to HOLD OE 1 (change 4, the last with 5); ESTM SK/MR/BR to HOLD ME 15/1/1 (change 3); HOLD HI to HOLD OE 13 and to HOLD NR 6 (change 5); BILL NH to HOLD NR 1 (change 5); BILL OK to HOLD HI 2 (change 2). Of the 47 HI/LO releases, 41 follow from change 1 alone, 5 from change 2 alone, and 1 from either.
   - The work **agrees**
7. Account 4107046193 electric, the 99,991 kWh bill: the Perl treated a reading below the previous one as a rollover and had no history to check it against. Under rev 4 it is HOLD NR with usage 0.
   - The work **agrees**
8. Seven true rollovers still bill as OK, for example 4107422346 E, from 99983 to 253, 270 kWh.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
