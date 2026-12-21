# Add Helion 500 import to SoilTrack

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › everyday assignment for O\*NET task 21670

> **O\*NET task:** Modify existing software to correct errors, adapt it to new hardware, or upgrade interfaces and improve performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a soil lab's in-house tracking program so it loads result files from a new instrument as well as the old one, and export the first run. |
|:---|:---|
| Employer (invented) | Quiver River Agricultural Laboratory, Ruleville, MS |
| To hand over | Updated Python program (.zip) with tests, and a run export CSV |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Gemini 4 Hydrogen: nothing; Muse Ember: nothing; DeepSeek V4.1 Flash: 15 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#soiltrack** · Friday, October 16, 2026
>
> **Sandra Gilbert** 8:12 AM  
> Dylan, the new Helion ran its first full rack Wednesday and SoilTrack won't take the file. It says "not a NorVision export." I need import-icp to load Helion files before we move soils onto it Monday.
>
> **Sandra Gilbert** 8:14 AM  
> The Norvane stays as backup and will still run a rack or two a week, so its files have to keep loading the way they do now. Same command for both. Ashley shouldn't have to tell it which machine.
>
> **Ashley Morales** 8:17 AM  
> On the Helion I rerun the over-range tubes at 5x at the end of the same rack. Same label, DF 5. Only use the rerun for the elements that went over and keep the first reading for everything else. I ran out of extract on 26-11871, so that one has no rerun. If there's no good rerun, hold the element like an OVR.
>
> **Leticia Huang** 8:21 AM  
> Line list is attached: which line we report for each element, limits, check values. Please also store the instrument with each run so I can look it up for an audit. Everything already loaded is Norvane 730.
>
> **Sandra Gilbert** 8:23 AM  
> The footer on the grower report says Norvane no matter what. It should name the machine the numbers on that report came from. Bear Slough (Q26-0866) is split across both, so that one should name both.
>
> **Sandra Gilbert** 8:26 AM  
> Send me back two things:
> - the updated SoilTrack as a .zip, with tests for the new import
> - the export-run .csv for H261014A
>
> Leticia will put the .csv next to N261014, which is the same extracts on the Norvane that morning. That file is only for comparing. It isn't loaded in production.
>
> *Attached: soiltrack-2.6.1.zip, H261014A.csv, N261014.csv, Helion_line_list.xlsx, HelionWorks_export_reference.pdf*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [H261014A.csv](inputs/H261014A.csv) · CSV table, 172 KB
- [HelionWorks\_export\_reference.pdf](inputs/HelionWorks_export_reference.pdf) · PDF, 8 KB
- [Helion\_line\_list.xlsx](inputs/Helion_line_list.xlsx) · Excel workbook, 8 KB
- [N261014.csv](inputs/N261014.csv) · CSV table, 5 KB
- [soiltrack-2.6.1.zip](inputs/soiltrack-2.6.1.zip) · ZIP archive, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [H261014A\_export.csv](output/H261014A_export.csv) · CSV table, 4 KB
- [soiltrack-2.7.0.zip](output/soiltrack-2.7.0.zip) · ZIP archive, 59 KB

Covering note. The graders had it too.

> Sandra, SoilTrack 2.7.0 loads Helion files, and the H261014A export is ready for Leticia. `import-icp` is the same command for both machines and works out which one a file came from. All 45 tests pass. The Norvane files I have give the same results, exports and reports as in 2.6.1.
>
> **Before Monday**
> 1. Put 2.7.0 on both PCs. A PC still on 2.6.1 would keep printing "Norvane" on every report.
> 2. Back up the database, then run `migrate` once. It marks every run already loaded as Norvane 730.
> 3. Load `H261014A.csv`. I only loaded it into a copy of the dev database, not production.
>
> **H261014A: 48 samples, 11 results held**
> - **Boron, 26-11873 to 26-11882:** the 14:46 CCV read 86.8% for B, so B is held on all ten. That is every sample in Mossy Island (Q26-0871), and their boron will print "pending" until it is rerun.
> - **Calcium, 26-11871:** it was over range and has no rerun.
> - **5x reruns:** these were used for Ca on 11 samples, and also for Mg on 26-11845 and 26-11848. Everything else kept its first reading.
> - **Zinc, 26-11868:** the bench duplicate differs by 29%. The Norvane shows 28% on the same pair, so it isn't the Helion.
>
> **Leticia**
> - Where both machines have a number, the median difference is within about 1% for every element. The largest single difference is 9%, for Na on 26-11856.
> - The Norvane held Ca on 12 samples, so those have nothing to compare.
> - The Helion's lower B limit means a few samples show a number where the Norvane shows "&lt;0.20".
> - The instrument is saved in the `instrument` column of the `runs` table. No SoilTrack command displays it yet; tell me if you want one.
>
> **Ashley, please check these choices**
> - A rerun counts only if its DF is higher than the first tube's. If the 5 isn't entered, the element is held and the import says so.
> - If a tube is rerun more than once, the last good rerun is used.
> - A file exported with weight/volume correction on is refused.
>
> **Grower report:** the footer names only the machines behind the numbers printed. Bear Slough (Q26-0866) now reads "the Norvane 730 and the Helion 500". If a report has no ICP numbers yet, it names no machine.
>
> Files are in output/:
> - soiltrack-2.7.0.zip
> - H261014A_export.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new machine's file loads correctly, reruns and holds follow the lab's rules, old-machine files give identical results, and report footers name the right machines. All tests pass and the results file reproduces exactly.
- **Nothing** (counts). I ran it: the new machine's file loads correctly, reruns and holds follow the lab's rules, old files load exactly as before, report footers name the right machines, all tests pass, and the results file reproduces exactly.
- **Nothing**. The new version loads the Helion file, uses reruns only where needed, holds doubtful results, and names the right machines on reports. Its tests pass, the results file reproduces exactly, and results closely match the Norvane's.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The updated program loads files from both machines with one command, handles reruns, limits and failed checks correctly, and names the right instrument on grower reports. Its tests pass, the exported results match the raw data, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Loads the Helion file correctly, using diluted reruns only for over-range elements, with correct lines, units and check rules, while Norvane files load exactly as before. | Reruns replace only the over-range elements, and only when their own checks pass; everything else keeps its first reading or is held. | Helion files load correctly with the same command, taking diluted reruns only for over-range elements and holding results whose checks failed. |
| What holds it back | No handover note comes with it, so the held boron results and the need to run migrate first appear only in import output and the changelog. | No covering note tells the lab that boron is held on ten samples after a failed check, or why. | No short handover note flags the ten held boron results or the need to migrate before Monday; that sits only in the changelog and import output. |
| Why this grade | I ran it: all 45 tests pass, the export reproduces exactly, Norvane output is unchanged, and the split job's footer names both machines. It handles every trap in the files and tests awkward cases most developers would skip. | I ran it: the new machine's file loads, the old machine's results are unchanged, the export reproduces exactly, the split job names both machines, and all 45 tests pass. Subtle traps in units, dilution and checks are handled correctly. | I ran it: the real file loads, the export matches what was sent, old Norvane files still load, report footers name the right machines, and all tests pass. It handles the awkward cases most developers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The updated program loads both machines' files correctly, its tests pass, and rerunning it reproduced the results file exactly. The one wrong comparison percentage in the message overstates a small gap and changes nobody's decision.
- **Nothing** (counts). I ran it: Helion and old Norvane files both load correctly, reruns and holds follow the lab's rules, footers name the right machines, and the export matches. The overstated 9% difference in the message changes no decision.
- **Nothing**. The updated program loads both machines' files, handles reruns and failed checks correctly, and reproduces the delivered results file exactly. The message overstates one machine-to-machine difference, but that changes no result and no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the two machines differ by at most 9%, for sodium on sample 26-11856. That comes from comparing rounded values, 10 and 11. The real gap there is about 3%; the largest anywhere is about 6%, for potassium on 26-11837. *(fact or figure)*

The verdict: The updated program loads files from both machines, handles reruns and held results correctly, names the right machine on reports, and reproduces the delivered export exactly. The only error is in the message, which overstates the largest difference between the machines.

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
| What it does best | It loads the Helion file correctly, handling units, reported lines, flags and element-by-element reruns, while leaving Norvane loading unchanged. | Every exported value matches an independent recalculation, including the reruns, the unit conversions and the boron held after a failed check standard. | Every exported Helion result matches the raw file, with the right lines, units, reruns and holds, while Norvane files load exactly as before. |
| What holds it back | The message overstates the largest gap between machines as 9% on sodium, because it compared rounded numbers. | The message overstates the largest gap between the two machines because it compared rounded sodium values, and no command yet displays the stored instrument. | The message overstates the largest gap between machines as 9% because it compared rounded sodium values. |
| Why this grade | Everything asked for works when run: the import, reruns, holds, stored instrument, report footer and matching export. Tests are thorough and the rollout steps are practical. The only slip is one harmless comparison figure in the message. | The update loads both machines' files with one command, handles reruns and failed checks correctly, and names the right machine on reports. It is thoroughly tested and has clear rollout steps. Its only confirmed slip is one harmless comparison figure. | The update does everything asked and its numbers check out against the raw file. It is well tested, and the message gives clear steps for Monday and flags held results and choices to confirm. The one slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 528 Helion results from H261014A.csv, the line list and the export reference with my own code: reported line, ug/L to mg/L, 5x reruns, CCV brackets, limits. No differences from H261014A\_export.csv.
- Holds: 26-11871 Ca and B on 26-11873 to 26-11882 (CCV at 14:46 read 86.8%). These are the only 11 and they match the message.
- Reruns: Ca on 11 samples and Mg on 26-11845 and 26-11848, with first readings kept for everything else. Correct.
- Test suite: 45 tests run and all pass.
- Migrated a copy of dev.db and loaded the Helion file with import-icp. The export-run output is byte-identical to the submitted CSV.
- Loaded N261014 in 2.6.1 and 2.7.0: import output, export and all nine job reports are the same, except that Q26-0874, which has no results yet, no longer names an instrument. The message says so.
- Report footers: Q26-0866 names both the Norvane 730 and the Helion 500. Q26-0868, Q26-0869 and Q26-0871 name the Helion 500 only.
- HELION\_LINES limits, CCV values, wavelengths and views match the line list for all 11 elements. Code handling of flags O, N, I and R follows the notes.
- Migration 004 adds runs.instrument and sets existing runs to Norvane 730.
- Zn duplicate on 26-11868: 28.5% on the Helion and 27.8% on the Norvane, as stated.
- Helion against Norvane comparison: the medians are about 1% or less as stated, but the stated largest difference is wrong.

Inspector 2:

- Wrote my own calculation of H261014A from the raw Helion file and the line list: all 528 cells of H261014A\_export.csv agree (lines, ug/L conversion, DF, reruns, limits, 11 holds).
- Ran the submitted code on a copy of dev.db: migrate, then import, then export gives a file byte-identical to the submitted export.
- Ran the test suite: 45 tests, all pass, as claimed.
- Compared Norvane handling in 2.6.1 and 2.7.0 by importing N261014 and exporting all five Norvane runs. Import output, exports and reports were identical. The one exception is the footer of Q26-0874, which has no ICP results, and the message discloses that.
- Built reports for all nine jobs: Q26-0866 names the Norvane 730 and the Helion 500, all-Norvane and all-Helion jobs name one machine, and Q26-0871 boron prints pending.
- Checked migration 004: the four existing runs become Norvane 730 and the new run is stored as Helion 500.
- Checked rerun logic, O/N/I/R flags, CCV brackets, and refusal when weight/volume correction is on, by reading the code and running the supplied tests: they match the brief and the line list notes.
- Checked the message's counts: 48 samples, 11 held, B 86.8% at 14:46, 11 Ca and 2 Mg reruns, Zn duplicate 29% against 28%, and Ca over range on 12 Norvane samples. All correct.
- Recalculated the Helion against Norvane comparison: medians are within about 1.2% for every element, but the stated largest difference is wrong.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. SoilTrack 2.7.0 handles HelionWorks exports, 5x reruns, line limits/CCVs, instrument tracking, and report footers while keeping Norvane behavior intact. All 45 tests pass, and H261014A\_export.csv matches the export command output and N261014 comparison.

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Software and export reproduce exactly, pass 45 tests and meet the brief, including reruns, holds and report footer. The one slip overstates a comparison in the covering note; it changes no numbers or decision, so no rework is needed.
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. The software, export and report footers are correct and all 45 tests pass; only the handover message's machine comparison is wrong because it used rounded export values.
  - Recompute the machine comparison from unrounded results and correct the message: the largest difference is about 6% (potassium, 26-11837); sodium on 26-11856 is about 3%, not 9%. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run H261014A loads as 48 samples and 528 results: 515 OK, 2 BDL, 11 HOLD. Only the 11 lines marked Report = Y are used, matched on element, wavelength and view. CKSOIL, RINSE, CCV, CCB, calibration tubes and the two D duplicates are not stored.
   - The work **agrees**
2. Soil ppm = Calib Conc in mg/L x DF x 10 (equivalently Sample Conc x 10, not multiplied by DF again). B, Cu and Zn are exported in ug/L and must be divided by 1000. Example 26-11835: P 28.6, K 155, Ca 1604, Mg 302, S 8.7, Na 31, B 0.54, Cu 1.83, Fe 236.9, Mn 93.1, Zn 3.20.
   - The work **agrees**
3. Reruns at DF 5 are used only for the elements flagged O on the first reading: Ca for 11 clay samples, and also Mg for 26-11845 and 26-11848. 26-11845 gives Ca 3434, Mg 914, with Zn 1.89 and the rest from the first reading. 26-11848 gives Ca 3620, Mg 889. 26-11876 gives Ca 4525.
   - The work **agrees**
4. 26-11871 Ca is HOLD because it was over range with no rerun. Its other ten elements are reported.
   - The work **agrees**
5. B is HOLD for 26-11873 through 26-11882 (10 samples), because the CCV at tube 67 recovered 86.8% for B (0.868 against 1.0 mg/L) and it closes that bracket. Every other CCV passes when compared with the Helion CCV values in the line list, not the Norvane CHK values.
   - The work **agrees**
6. BDL: B for 26-11851 and 26-11865, shown as &lt;0.10 (Helion limit 0.010 mg/L x 10). The Norvane limit of &lt;0.20 must not be applied. 26-11852, 26-11853, 26-11855 and 26-11856 are real values between 0.13 and 0.17.
   - The work **agrees**
7. Results agree with N261014 within about 6% for each usable pair. Norvane imports are unchanged: the 12 existing tests pass, and N261014 still gives 528 results with 6 below limit and 12 held (all Ca).
   - The work **differs, and the work is wrong**: Norvane results are unchanged, but the message gives 9% as the largest difference; unrounded values give 5.9%.
8. Each run stores its instrument through a new migration (004). The four runs already in dev.db are set to Norvane 730 and H261014A to Helion 500. The report footer follows the results shown: Q26-0866 names both (Pivot 3 from N261013, Pivot 4 from H261014A), Q26-0868 names Helion 500 only, and Q26-0859 names Norvane 730 only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
