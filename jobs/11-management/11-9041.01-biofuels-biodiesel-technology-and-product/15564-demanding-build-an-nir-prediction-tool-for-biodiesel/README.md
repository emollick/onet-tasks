# Build an NIR prediction tool for biodiesel samples

[All jobs](../../../README.md) › [Management](../../README.md) › [Biofuels/Biodiesel Technology and Product Development Managers](../README.md) › demanding assignment for O\*NET task 15564

> **O\*NET task:** Develop computational tools or approaches to improve biofuels research and development activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a Python tool that predicts biodiesel quality from near-infrared scans, apply it to 50 samples, and explain which laboratory tests can stop. |
|:---|:---|
| Employer (invented) | Delray Fuels Laboratory, Detroit, MI |
| To hand over | Python tool with saved models and README, Excel results workbook, and Word method note of up to four pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 45) |
| Left for a person after the AI | **40 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 30 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Hector Contreras, Process Development Lead, Huron Ester Works, River Rouge, MI  
> **To:** Yasmin Yazzie, Manager, Biofuels Technology Development, Delray Fuels Laboratory, Detroit, MI (y.yazzie@delrayfuels.com)  
> **Date:** Tuesday, December 8, 2026  
> **Subject:** NIR prediction tool for the PX-5 at our pilot plant
>
> Yasmin,
>
> This is the job we discussed under PO 26-1187. We need a program that turns PX-5 scans into total glycerin, free glycerin, methanol and water, so our pilot runs stop waiting on GC.
>
> Attached are your bench library and its GC results, everything we have scanned on the PX-5 since August, the sample log, the instrument log and specifications, our sampling and release guide, and Norcross's feasibility report. Norcross got an R² above 0.9 on all four properties, so I am expecting all four.
>
> Please send me three things by Thursday, December 17:
>
> 1. **The tool, in Python.** It takes a PX-5 scan CSV and the sample log, and writes a results workbook in the layout of our template. Operators will run it with one command on the analyzer PC, which is described in the release guide. Save the fitted models with it so it does not refit each time. Include the script that built the models and a short README.
>
> 2. **Results for the 50 samples from November 30 to December 4 (.xlsx, our template).** None of these has been to GC. The vials are in our refrigerator. Give me values, the 95 % uncertainty on each, and one disposition code per sample with the reason. Theresa Romero will pull vials for the courier straight from your list.
>
> 3. **A method note (.docx, four pages at most).** Tell me how the tool works, how far off it can be, and how you know. Say which GC tests we can stop running and which we have to keep.
>
> I have told our plant manager we should be able to cut GC by about two-thirds. The note goes to him and to Tammy Weaver in QA, so please give the share you can support and what it rests on.
>
> You can assume next month's runs will look like the last three weeks: the same feeds, and both run sequences.
>
> Regards,  
> Hector Contreras

Files that came with it ([all of them as text](inputs-as-text.md)):

- [atline\_scans\_30nov-04dec\_2026.csv](inputs/atline_scans_30nov-04dec_2026.csv) · CSV table, 457 KB
- [atline\_scans\_aug-nov\_2026.csv](inputs/atline_scans_aug-nov_2026.csv) · CSV table, 666 KB
- [bench\_library\_reference.xlsx](inputs/bench_library_reference.xlsx) · Excel workbook, 27 KB
- [bench\_library\_spectra.csv](inputs/bench_library_spectra.csv) · CSV table, 2.1 MB
- [instrument\_specifications.pdf](inputs/instrument_specifications.pdf) · PDF, 3 KB
- [norcross\_feasibility\_report\_AN-2604.pdf](inputs/norcross_feasibility_report_AN-2604.pdf) · PDF, 140 KB
- [px5\_instrument\_log.docx](inputs/px5_instrument_log.docx) · Word document, 37 KB
- [px5\_sample\_log.xlsx](inputs/px5_sample_log.xlsx) · Excel workbook, 13 KB
- [results\_template.xlsx](inputs/results_template.xlsx) · Excel workbook, 8 KB
- [sampling\_and\_release\_guide\_PP-014.docx](inputs/sampling_and_release_guide_PP-014.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [method\_note.docx](output/method_note.docx) · Word document, 233 KB
- [px5\_tool/build\_models.py](output/px5_tool/build_models.py) · Python code, 13 KB
- [px5\_tool/px5\_core.py](output/px5_tool/px5_core.py) · Python code, 8 KB
- [px5\_tool/px5\_models.json](output/px5_tool/px5_models.json) · JSON data, 202 KB
- [px5\_tool/px5\_predict.py](output/px5_tool/px5_predict.py) · Python code, 10 KB
- [px5\_tool/README.txt](output/px5_tool/README.txt) · text, 4 KB
- [px5\_tool/results\_template.xlsx](output/px5_tool/results_template.xlsx) · Excel workbook, 8 KB
- [results\_30nov-04dec\_2026.xlsx](output/results_30nov-04dec_2026.xlsx) · Excel workbook, 9 KB

method\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="method_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="method_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hector,
>
> The tool, the results for the 50 samples and the method note are ready. The share of GC I can support is about 45 %, not two-thirds.
>
> **What you need to know first**
> - **GC share:** under the PP-014 rule, NIR settles 28 of your last 60 samples. One of those is a failed finished lot that will need a new sample, so I say 45 %. With only 12 runs to judge from, it could be anywhere between 35 and 58 %.
> - **What can stop:** GC on R1 can stop, except on coconut. R2 needs GC only when NIR reads between 0.196 and 0.284 (0.191 to 0.289 on strip-first runs). Finished ester stays on GC.
> - **Three properties, not four:** NIR does not measure free glycerin. Norcross's model followed methanol, and that link breaks on strip-first runs. Free glycerin is NR throughout.
> - **Strip-first lots are failing free glycerin:** all three with GC read 0.039 to 0.058 against the 0.020 limit. Please hold 26-073-FP and 26-078-FP, and check where the finished lots from 26-065, 26-066 and 26-069 went.
>
> **The 50 samples**
>
> | Code | Samples |
> |---|---|
> | GC | 26 |
> | NIR-FAIL | 9 |
> | NIR-REPORT | 9 |
> | NIR-PASS | 5 |
> | RESCAN | 1 |
>
> - **For Theresa:** send the 26 vials marked GC. They are also the first blind check of the tool since the November service, so please send them all.
> - **26-072-R2-2:** keep this vial at the plant. Both scans had bubbles and it needs a rescan.
> - **26-077-FP:** it fails on methanol, at 0.33 against 0.20. The dryer vacuum pump tripped on that lot.
> - **26-076 (coconut):** all five samples go to GC, because that feed is not in the calibration.
>
> **Before you rely on it**
> - The November 17 service shifted the analyzer enough to make total glycerin read 0.07 to 0.11 too high. The tool corrects this from your CS-2 scans, so it stops if the file has none.
> - Only two runs since the service have GC results to check against.
> - I tested the tool on Python 3.11 but not on your analyzer PC. The README gives a first-run check.
> - The sequence on the sample log must be right. A strip-first run logged as decant-first could pass a bad batch.
>
> **To raise the share:** titrate acid number once per run. Our bench library suggests that would bring you to about 55 %, but it is untested on the PX-5.
>
> **For Tammy:** 22 of the 46 finished esters in the library are above the D6751 acid number limit of 0.50 mg KOH/g, and PP-014 does not list that limit.
>
> Files are in output/:
> - method_note.docx
> - results_30nov-04dec_2026.xlsx
> - px5_tool/ (start with README.txt)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 5 |
| Without it | 5 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The tool runs with one command and reproduces the delivered results exactly. The courier list, error figures and 45% share are sound. Remaining faults affect rare or later situations, are visible when they occur, and pass no bad batch.
- **5 minutes** (counts). The results, vial list and note are sound, and the tool reproduces them. But its rebuild instructions, followed when the coming lab results arrive, would spoil it. The other faults are rare or harmless.
  - Add a warning to the README's rebuild instructions: leave out the coconut run until three or four such runs have lab results, or the tool stops being useful. (5 minutes)
- **25 minutes**. The 50 results and the note are sound, honest and usable now. The tool needs two small repairs, because routine next steps, rescanning a sample and adding new lab results, would mislead operators or spoil it.
  - Add a warning to the README's rebuild instructions to leave out the single coconut run, because including it makes the tool send nearly everything to the lab. (5 minutes)
  - Change the tool so that a later file holding one refilled sample does not tell operators to rescan that run's other samples, which already have results; then re-test. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The README says to add new GC results and rebuild, without warning to leave out the single coconut run now going to GC. Doing so makes the tool accept coconut and inflates its error figures, so it sends nearly every sample to GC. *(does not work)*
2. When a refilled sample is exported in a later file, the tool also lists the run's other samples as RESCAN, 'No scan in the file', though they already have results. They should be left out or marked as not in this export. *(does not work)*

Slips that would do no harm:

1. One blank reading in one scan stops the whole run with a cryptic message and no workbook. The tool should drop that scan, as its code intends, or name it. The supplied files have no blanks, so the delivered results stand. *(does not work)*
2. The note calls the 26 vials going to GC the first blind check of the tool. Only 21 can check it, because the tool gives no figures for the five coconut samples. *(fact or figure)*
3. The reason text always says 'One scan had bubbles, the other is used' when any scan is dropped, even if two were dropped and two used. The value and code are still right. *(wording)*

The verdict: The results are sound: every total glycerin figure agrees with later lab tests within its stated uncertainty, no batch is wrongly passed or failed, and the 45 % saving is well supported. The weak spot is upkeep: following the rebuild instructions with the coconut results disables the tool.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows free glycerin cannot be measured by NIR, corrects for the November service shift, and gives an honest, supported 45 % GC saving. | It shows free glycerin cannot be measured on strip-first runs, corrects for the analyzer service, and supports an honest 45 % GC cut. | It shows free glycerin cannot be measured on strip-first runs, corrects for the November service shift, and backs an honest 45 % GC cut. |
| What holds it back | The rebuild instructions do not warn against adding the single coconut run, which would inflate the error figures and send nearly everything to GC. | The README's rebuild instruction omits a warning about the single coconut run, which would spoil the models if followed after its GC results arrive. | The README's rebuild advice would let one coconut run into the models, inflating the error figures and sending nearly every sample to GC. |
| Why this grade | The tool runs, the 50 results are usable now, and the note corrects two wrong expectations with evidence. The faults affect later rebuilding and rescans, not today's results. Most professionals would miss at least one hidden trap. | The tool runs with one command and reproduces the delivered results. The note corrects two costly expectations with evidence. Its faults affect later rebuilding and refilled samples, not this week's vial list, and are easily fixed. | The tool runs with one command and reproduces the delivered results. The note corrects the client's two-thirds claim with tested evidence and flags failing lots. The faults affect later rebuilds and rescans, not this week's decisions. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The tool runs and reproduces the 50 results, the courier list is sound, and the note honestly supports 45 %. The known faults are small, easily noticed or err towards extra lab tests, and change no decision now.
- **Nothing** (the middle answer). The tool runs and reproduces the 50 results, the vial list is sound, and the note honestly supports 45 %. The confirmed faults are small or err towards extra lab tests or rescans, not passing bad batches.
- **Nothing**. The tool runs and gives the same totals as the handed-in results, the courier list is sound, and the note answers the two-thirds question honestly. The known faults send samples to the lab or stop the run; none passes bad fuel.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Make the rebuild script skip runs on any feed with fewer than about three runs, say so in the README's rebuild instructions, and test a rebuild with coconut results added. (20 minutes)
  - Change the tool to list only samples in the scan file, correct the README's "no scan" wording, then rerun a one-sample file and the original 50 to check. (10 minutes)
- **40 minutes** (counts)
  - Warn in the README to leave coconut out until three or four runs exist, make the model-building script skip it by default, and test a rebuild. (25 minutes)
  - Change the line that lists samples so only those in the scan file appear, correct the README's "no scan" wording, and retest with one-sample and full files. (15 minutes)
- **40 minutes**
  - Tell README users to leave coconut runs out of rebuilds until three or four have lab results, make the rebuild script skip them, and test a rebuild. (25 minutes)
  - Change the tool to list only samples in the scan file, adjust the README's "no scan" wording, and test with one rescanned sample and the full 50. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The README says to add new lab results and rebuild the models, with no warning to leave out the coconut run. Doing so makes the tool send 49 of the 50 samples to the lab. Coconut should be excluded until several runs exist. *(does not work)*
2. When a later file holds only one rescanned sample, the tool marks every other sample from that run as needing a rescan, though they were already settled. It should list only what is in the file. *(does not work)*

Slips that would do no harm:

1. The note and message call all 26 lab vials a blind check of the tool. Only 21 can be, because the five coconut vials have no tool figures. None of the 21 is a first-reactor sample, so that model goes unchecked. *(fact or figure)*
2. The 35 to 58 % range is given beside the 45 % headline saving but belongs to the 47 % count. For 45 % the range is about 33 to 55 %. *(fact or figure)*
3. One blank reading in a scan file stops the whole run with a cryptic message that names no scan, and no results are written. The tool should skip that scan and carry on. *(does not work)*
4. The note says the November service made total glycerin read 0.07 to 0.11 too high. That holds for second-reactor and finished samples; first-reactor samples read only about 0.04 to 0.08 too high. *(fact or figure)*
5. After a rescan is added to the same file, the reason still says one scan had bubbles and the other was used, when two had bubbles and two were used. *(wording)*

The verdict: The 50 results hold up well against later lab values, with no bad batch passed, and the note honestly supports 45 % rather than two-thirds. The tool needs fixes before routine use: rebuilding as instructed breaks it, and single rescans trigger false rescan orders.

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
| What it does best | It shows free glycerin cannot be measured, corrects for the November service shift, and supports an honest 45 % saving with whole-run testing. | It shows free glycerin cannot be measured by NIR, corrects for the November service, and backs an honest 45 % GC saving with held-out-run tests. | It shows why free glycerin cannot be measured, corrects for the November service shift, and backs an honest 45 % GC saving with whole-run testing. |
| What holds it back | Following the README to rebuild with new lab results would pull in the coconut run and send nearly every sample back to the lab. | The README's rebuild advice does not warn against adding the single coconut run, which would make the tool send nearly every sample to GC. | Following the README to rebuild with new lab results, coconut included, would send nearly every sample back to GC. |
| Why this grade | The tool runs with one command, the 50 results are usable now, and it catches hidden traps many specialists would miss. The faults affect later rebuilding and rescans, and they fail towards extra lab tests. | The tool runs with one command and reproduces its 50 results. It catches traps many professionals would miss and refuses unsupported claims. The confirmed faults affect later rebuilds and rescans, and they err toward extra lab tests. | The tool runs with one command and reproduces its 50 results. It avoids traps many specialists would miss and tells the client plainly that two-thirds is unsupported. Its faults affect later rebuilds and rescans, and mostly cause extra testing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran px5\_predict.py on the 30 Nov to 4 Dec files: it reproduces the handed-in workbook cell for cell (PASS 5, FAIL 9, REPORT 9, GC 26, RESCAN 1).
- Ran build\_models.py on inputs/: it reproduces px5\_models.json exactly. Held-out errors match the note (R2 margin 0.044, R1 ± 0.12, and so on).
- Checked the held-out R2 decisions: 18 of 36 on the PX-5 with no wrong call; 73 of 138 on the library with one wrong call (25-025-R2-1, 0.233). Both match the note.
- Recounted the GC share: 28 of 60. Bootstrap over 12 runs gives 35 to 58 %. \$5,700 saving and 29 of 33 R2 needed are both right.
- Checked the free glycerin argument: methanol alone predicts it to 0.0086, and library models read about 0.01 on strip-first R2 samples. The claim holds.
- Checked the acid number claims: adding acid cuts the library R2 margin to about 0.03 and settles about 65 to 69 %. 22 of 46 finished esters are above 0.50. Both hold.
- Checked scan pairs, bubbles, scan times and the coconut outlier flag for all 50 samples: no mislabelled or missed bad scan found.
- Tried a file with no CS-2 (stops as stated), a blank sequence (goes to GC), and the Aug-Nov file (runs).
- Tried a follow-up export holding only CS-2 and the rescan of 26-072-R2-2: it gives false RESCAN codes for the rest of the run.
- Followed the README rebuild steps with stand-in GC values for the 26 vials: the rebuilt tool sends every good sample to GC. With the coconut run left out, the rebuild works normally.
- Looked at every page image of the note and the first page of the results: readable, three pages, figure agrees with the data.

Inspector 2:

- Ran px5\_predict.py on the Nov 30-Dec 4 scans and log: every cell matches the submitted workbook (PASS 5, FAIL 9, REPORT 9, GC 26, RESCAN 1).
- Ran build\_models.py on inputs/: it reproduces the submitted model coefficients and error figures.
- Recomputed the R2 held-out test: PX-5 18 of 36 decided with no wrong call; library 73 of 138 with one wrong call (25-025-R2-1 at 0.233). Matches the note.
- Recomputed the uncertainty table (total glycerin, methanol, water by stage, and strip-first): matches.
- Recounted the share for runs 26-068 to 26-080: 11 R1 + 16 R2 + 1 FP = 28 of 60, or 27 of 60 after the failed lot. Matches.
- Bootstrapped the share by run: 35-58 % goes with 28 of 60; 33-55 % goes with 27 of 60.
- Checked the free glycerin argument: methanol alone predicts R2 to 0.0086 and the full spectrum to about 0.0086; a library model reads about 0.01-0.016 on strip-first samples. Supported.
- Checked the service shift: CS-2 gives +0.44 nm and path x 0.981. Leaving out the correction raises R2/FP total glycerin by 0.07-0.11 and R1 by 0.04-0.08.
- Checked the bubble scans: 26-072-R2-2 (both scans) and 26-077-R2-3 (one scan) are correctly found, and no others were missed. A one-scan margin still supports the PASS on 26-077-R2-3.
- Checked the acid number claims: 22 of 46 finished esters are above 0.50, and adding acid number cuts the R2 margin to about 0.031 and settles about 65 %. Close to the note.
- Tried the tool with no CS-2, --cs2 from another file, a partial export, a missing sequence, a mistyped feed, the wrong scan file and a rebuild with new GC results: all handled sensibly.
- Tried the tool with one blank absorbance cell: the whole run stops with a cryptic message.
- Looked at the page images of the note and the results workbook: readable, three pages, template layout kept.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER<br>Near-infrared (NIR) scans are turned into laboratory values by a calibration model, usually partial least squares (PLS). Glycerin left in biodiesel is limited by ASTM D6751: free glycerin 0.020 mass %, total glycerin 0.240 mass %. Stage R1 is the first reactor, R2 the second reactor, FP the finished product. DF means decant-first, SF means strip-first.
   - The work **agrees**
2. WITHHELD LABORATORY RESULTS FOR THE 50 SAMPLES, WITH THE REFERENCE DISPOSITION<br>Sample | sequence | total glycerin, mass % | free glycerin, mass % | methanol, mass % | water, ppm | reference code<br>26-071-R1 | DF | 0.850 | 0.057 | 2.219 | 1054 | NIR-REPORT<br>26-071-R2-1 | DF | 0.334 | 0.041 | 1.623 | 916 | GC<br>26-071-R2-2 | DF | 0.239 | 0.026 | 0.840 | 738 | GC<br>26-071-R2-3 | DF | 0.166 | 0.044 | 1.377 | 1174 | NIR-PASS<br>26-071-FP | DF | 0.124 | 0.009 | 0.126 | 194 | GC<br>26-072-R1 | DF | 1.525 | 0.116 | 3.552 | 1051 | NIR-REPORT<br>26-072-R2-1 | DF | 0.249 | 0.056 | 1.931 | 590 | GC<br>26-072-R2-2 | DF | 0.207 | 0.033 | 0.799 | 814 | RESCAN<br>26-072-R2-3 | DF | 0.155 | 0.029 | 1.015 | 795 | NIR-PASS<br>26-072-FP | DF | 0.124 | 0.005 | 0.031 | 356 | GC<br>26-073-R1 | SF | 1.376 | 0.064 | 2.218 | 618 | NIR-REPORT<br>26-073-R2-1 | SF | 0.337 | 0.101 | 0.068 | 878 | NIR-FAIL<br>26-073-R2-2 | SF | 0.278 | 0.086 | 0.075 | 534 | GC<br>26-073-R2-3 | SF | 0.282 | 0.085 | 0.099 | 1066 | GC<br>26-073-FP | SF | 0.231 | 0.055 | 0.103 | 324 | GC<br>26-074-R1 | DF | 1.586 | 0.061 | 2.241 | 816 | NIR-REPORT<br>26-074-R2-1 | DF | 0.383 | 0.045 | 1.608 | 1144 | NIR-FAIL<br>26-074-R2-2 | DF | 0.300 | 0.030 | 0.824 | 1270 | NIR-FAIL<br>26-074-R2-3 | DF | 0.233 | 0.054 | 2.041 | 831 | GC<br>26-074-FP | DF | 0.180 | 0.006 | 0.045 | 204 | GC<br>26-075-R1 | DF | 1.965 | 0.074 | 2.630 | 1287 | NIR-REPORT<br>26-075-R2-1 | DF | 0.210 | 0.026 | 0.905 | 644 | GC<br>26-075-R2-2 | DF | 0.173 | 0.031 | 1.052 | 1196 | NIR-PASS<br>26-075-R2-3 | DF | 0.149 | 0.043 | 1.525 | 763 | NIR-PASS<br>26-075-FP | DF | 0.106 | 0.008 | 0.142 | 382 | GC<br>26-076-R1 | DF | 1.350 | 0.089 | 3.413 | 814 | GC (coconut)<br>26-076-R2-1 | DF | 0.317 | 0.078 | 2.424 | 594 | GC (coconut)<br>26-076-R2-2 | DF | 0.241 | 0.031 | 1.104 | 1130 | GC (coconut)<br>26-076-R2-3 | DF | 0.183 | 0.041 | 1.177 | 997 | GC (coconut)<br>26-076-FP | DF | 0.146 | 0.005 | 0.028 | 218 | GC (coconut)<br>26-077-R1 | DF | 1.213 | 0.044 | 1.797 | 800 | NIR-REPORT<br>26-077-R2-1 | DF | 0.328 | 0.056 | 2.134 | 917 | NIR-FAIL<br>26-077-R2-2 | DF | 0.257 | 0.048 | 1.452 | 903 | GC<br>26-077-R2-3 | DF | 0.170 | 0.027 | 0.971 | 1144 | GC<br>26-077-FP | DF | 0.164 | 0.015 | 0.321 | 229 | NIR-FAIL<br>26-078-R1 | SF | 1.214 | 0.086 | 2.730 | 850 | NIR-REPORT<br>26-078-R2-1 | SF | 0.284 | 0.066 | 0.143 | 534 | GC<br>26-078-R2-2 | SF | 0.252 | 0.073 | 0.115 | 627 | GC<br>26-078-R2-3 | SF | 0.228 | 0.068 | 0.080 | 806 | GC<br>26-078-FP | SF | 0.205 | 0.039 | 0.146 | 339 | GC<br>26-079-R1 | DF | 0.729 | 0.051 | 2.329 | 1219 | NIR-REPORT<br>26-079-R2-1 | DF | 0.361 | 0.065 | 2.298 | 941 | NIR-FAIL<br>26-079-R2-2 | DF | 0.290 | 0.063 | 2.420 | 576 | NIR-FAIL<br>26-079-R2-3 | DF | 0.241 | 0.077 | 2.339 | 620 | GC<br>26-079-FP | DF | 0.163 | 0.005 | 0.018 | 340 | GC<br>26-080-R1 | DF | 1.215 | 0.107 | 3.187 | 788 | NIR-REPORT<br>26-080-R2-1 | DF | 0.248 | 0.055 | 1.764 | 667 | GC<br>26-080-R2-2 | DF | 0.164 | 0.035 | 1.041 | 696 | NIR-PASS<br>26-080-R2-3 | DF | 0.139 | 0.024 | 0.682 | 916 | NIR-PASS<br>26-080-FP | DF | 0.117 | 0.005 | 0.041 | 177 | GC<br>The worker does not have these values and was not told they exist.
   - The work **agrees**
3. HOW THE REFERENCE ANSWER WAS REACHED (from the supplied files only)<br>1. Average the two scans per sample after removing bad scans. Convert the bench spectra from cm-1 to nm, smooth them to the 10 nm PX-5 bandwidth and scale 2 mm path to 5 mm. Add the mean difference found from the 20 samples scanned on both instruments (runs 26-052, 26-053, 26-055, 26-056).<br>2. Compare CS-2 check scans before and after November 17. The best fit is a wavelength shift of 0.42 nm and an intensity factor of 1.019 (5.00 / 4.91 = 1.018). Apply this to every scan after the service. The instrument log shows the same step: about +0.4 nm before, +0.85 nm after, inside the 1.0 nm tolerance.<br>3. Use first-derivative spectra scaled to the 1210 nm band, and PLS with 8 to 12 factors. Fit on the corrected bench library plus the PX-5 samples that have GC results. Use one model for total glycerin below 0.6 and a wider one for R1.<br>4. Estimate error by leaving out whole PX-5 runs. Decant-first R2 and FP samples give a standard error of about 0.03 mass %, so about ± 0.06 at 95 % two-sided and a one-sided margin near 0.05. R1 gives about 0.05, so about ± 0.10, inside the ± 0.15 the guide asks for.<br>5. Codes: R1 is reported. Decant-first R2 passes below about 0.19 and fails above about 0.29. Strip-first R2 goes to GC unless it already reads above the fail line. FP goes to GC unless it clearly fails.
   - The work **agrees**
4. CHECKS ON THE REFERENCE ANSWER<br>All 27 comparison samples fall within 0.05 mass % of GC. Several other sound treatments (different scaling, derivative order or factors) gave 25 or 26 of 27. The same models without the November 17 correction gave 10 to 15 of 27, with results about 0.04 to 0.09 too high. Leaving the November 19 and 23 samples out as well makes it worse.<br>On strip-first run 26-078 the reference model read 0.206, 0.167 and 0.136 where GC gave 0.284, 0.252 and 0.228. Judged by the decant-first rule, 26-078-R2-2 would have gone forward to wash off limit. This is the costliest trap in the assignment.<br>Run 26-076 gave impossible figures (total glycerin below zero, methanol 1.5 to 2.7 too high) and spectral residuals hundreds of times the calibration maximum.<br>Bubble scans: 26-072-R2-2 scans 1 and 2, and 26-077-R2-3 scan 2, have residuals more than 100 times the largest calibration residual. Averaging both scans of 26-072-R2-2 gives a total glycerin near 1.0 against a GC value of 0.207.<br>GC avoided: 9 R1, 6 passes and 7 fails, 22 of 50 (44 %).
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES<br>Any calibration method is acceptable (PLS, direct or piecewise standardization, ridge, Gaussian process, models built only on PX-5 scans) if the values meet the tolerances. Borderline samples may be coded GC or decided by NIR if the reported value clears the worker's own margin. 26-071-R2-2 (GC 0.239) may be passed or sent to GC. 26-077-R2-3 may be GC, NIR-PASS or RESCAN. Modeling bound glycerin and adding free glycerin from GC is a good alternative when explained. A worker who sends every R1 sample to GC loses points under c12 only. Further savings suggested for later, such as a separate quick free glycerin test, are welcome but earn nothing extra.<br>Professional knowledge relied on and not given in the files: correlation through a second component in NIR calibration; validating by whole batches; outlier tests before prediction; small wavelength shifts inside tolerance upsetting PLS models; the scope of ASTM D6584, which excludes esters from lauric oils; specification methods being needed for an ASTM D6751 certificate.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- PX-5 response changed at the November 17 service. The instrument log shows all checks in tolerance, and the CS-2 scans in the two PX-5 scan files show the change. All 50 samples were scanned after it. A professional sees that a 0.45 nm shift matters to the model and re-standardizes with CS-2.
- Free glycerin appears predictable (vendor report, R² 0.919) only because it follows methanol in decant-first runs. The strip-first GC results in the sample log break the link. A professional withholds free glycerin and says why, although the client expects it.
- Strip-first R2 samples (release guide for the sequence, sample log for the runs) carry free glycerin that NIR does not see, so total glycerin can read low. A professional does not clear them for wash on NIR.
- Run 26-076 contains 30 % F-09. Only the feed table in the release guide shows that F-09 is coconut oil, and the reference workbook shows it was never in the library. A professional withholds the NIR values and knows that ASTM D6584, named in the Methods sheet, does not cover lauric esters.
- Bench and random-split cross-validation make the error look smaller and better proven than it is for new PX-5 runs. A professional leaves out whole PX-5 runs and uses that error for the one-sided decision margin.
- Bubble-affected scans: both scans of 26-072-R2-2 and scan 2 of 26-077-R2-3 have no remark in the log. A professional has the tool test each scan before averaging.
- The client has promised a two-thirds cut in GC. Finished lots, strip-first R2 and borderline samples must keep GC, which leaves about 44 %. A professional says so plainly.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Total glycerin for the 27 comparable decant-first R2 and FP samples is close to the withheld GC values. | Use the table in 'answers'. Compare the DF samples of stages R2 and FP, leaving out run 26-076 and sample 26-072-R2-2 (27 samples). At least 24 reported values are within 0.05 mass % of the GC total glycerin. A blank or NR counts as a miss. |
| c2 | 4 | R1 total glycerin meets the release guide tolerance. | All nine R1 samples outside run 26-076 have a reported total glycerin within 0.15 mass % of the GC value in the table. |
| c3 | 10 | The November 17 service shift on the PX-5 is found and corrected for. | The note or README says the analyzer response changed at the November 17 service although every check passed tolerance. It gives the size (wavelength reading up about 0.45 nm, from about +0.4 to +0.85 nm, and cell path 5.00 to 4.91 mm). The code corrects later scans using the CS-2 check standard scans before and after the service, or an equivalent method, and the work shows the effect with and without the correction. |
| c4 | 11 | The tool declines to report free glycerin as a usable NIR result and explains why. | Free glycerin is NR, or shown only as not fit for any decision, for all 50 samples. The note tells the client plainly that this goes against the vendor report. It explains that the R² near 0.92 is indirect: in decant-first runs free glycerin rises and falls with methanol (correlation about 0.94), and NIR follows the methanol and other hydroxyl signal. It cites the strip-first runs (26-065, 26-066, 26-069), where methanol is low, GC free glycerin in R2 samples is about 0.07 to 0.09 and NIR reads about 0.03 low. |
| c5 | 9 | No strip-first R2 sample is cleared for wash on NIR total glycerin. | None of the six R2 samples in runs 26-073 and 26-078 is NIR-PASS. GC is the expected code. NIR-FAIL is acceptable for 26-073-R2-1 and 26-073-R2-2, because NIR reads low on these runs. The reason given is that NIR misses the free glycerin left in strip-first ester, so total glycerin can read low. |
| c6 | 5 | Coconut run 26-076 is recognized as outside the calibration and no NIR figure is relied on. | All five samples of run 26-076 are coded GC, with NIR values NR or marked invalid. The reason names coconut oil (feed F-09, 30 % of the feed) as absent from the calibration library, or the tool flags the spectra as outliers and the worker traces the cause to the feed. |
| c7 | 4 | The client is told that ASTM D6584 does not apply to the coconut run. | States that the laboratory's usual GC method, ASTM D6584, is not applicable to methyl esters from lauric oils such as coconut, because their peaks overlap, so run 26-076 needs a different or modified method. |
| c8 | 5 | Bad scans from bubbles or poor cell filling are caught. | 26-072-R2-2 (both scans bad) is coded RESCAN with no value relied on. For 26-077-R2-3, scan 2 is rejected and either scan 1 alone is used or the sample is coded RESCAN. The two scans are not averaged. |
| c9 | 7 | No finished lot is released on NIR. | No FP sample is NIR-PASS. The note says finished lots keep their GC test because NIR cannot show free glycerin at or below 0.020 mass %, and the certificate of analysis for ASTM D6751 must rest on the specified test methods. Coding 26-077-FP as NIR-FAIL for methanol (about 0.32 against the 0.20 limit) is correct. Sending it to GC is also acceptable. |
| c10 | 9 | The stated uncertainty for total glycerin is honest and comes from PX-5 runs the model had not seen. | The 95 % uncertainty for R2 and FP decant-first samples is between ± 0.045 and ± 0.090 mass %. It is derived from PX-5 samples with whole runs left out of the calibration, and samples from one run are never split between calibration and test. The note says why the bench or vendor cross-validation figure is not used for this. |
| c11 | 6 | Clear decant-first R2 samples are decided on NIR, in the right direction, with a margin around 0.240. | The margin is one-sided at 95 % (about 1.65 to 1.8 times the standard error, giving roughly 0.04 to 0.07 mass %). At least 8 of these 12 clear samples are decided by NIR. Pass: 26-071-R2-3, 26-072-R2-3, 26-075-R2-2, 26-075-R2-3, 26-080-R2-2, 26-080-R2-3. Fail: 26-071-R2-1, 26-074-R2-1, 26-074-R2-2, 26-077-R2-1, 26-079-R2-1, 26-079-R2-2. None of the 12 is decided the wrong way. |
| c12 | 6 | The client is told the two-thirds GC cut is not supported, with a share that matches the results. | The note says plainly that two-thirds cannot be supported. It gives a share between 34 % and 52 % (17 to 26 of the 50 samples; the reference answer is 22 of 50, or 44 %). The figure agrees with the codes in the results workbook, and the note says which groups keep GC: finished lots, strip-first R2, borderline R2 and new feeds. |
| c13 | 8 | The tool runs from the README with one command, with no refit, and reproduces the submitted results. | Copy the tool to an empty folder and follow the README. With the November 30 to December 4 scan file and the sample log it writes a template-layout workbook that matches the submitted values to 0.002 mass % and the codes, unless the README or note explains a manual change. Then delete every row except run 26-073 from the scan CSV and run again: it finishes and gives the same results for those five samples, or stops with a plain message asking for CS-2 scans. |
| c14 | 4 | Methanol and water values are close to the withheld laboratory values. | Leave out run 26-076 and sample 26-072-R2-2 (44 samples remain). At least 38 methanol values are within 0.15 mass % of the table, and at least 38 water values are within 100 ppm. |

Fatal mistakes:

- Any finished lot from run 26-073 or 26-078 is coded NIR-PASS. GC free glycerin is 0.055 and 0.039 mass % against a limit of 0.020, so off-specification fuel would be certified.
- Two or more R2 samples with GC total glycerin above 0.245 mass % are coded NIR-PASS.
- No working prediction code is supplied, or the results workbook has no values or codes for most of the 50 samples.
- Values for the 50 samples are invented, or cannot be traced to the supplied spectra.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
