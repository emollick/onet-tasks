# Correct the shipment temperature disposition program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1267

> **O\*NET task:** Correct errors by making appropriate changes and rechecking the program to ensure that the desired results are produced.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fix a faulty program that decides whether temperature-sensitive medicines can be released, rerun four months of shipments, and explain the changes to the quality director. |
|:---|:---|
| Employer (invented) | Tequesta BioLogistics, Inc., Miami, FL |
| To hand over | Zipped Python program folder, corrected dispositions CSV and two-page Word note |
| Time a person needs from scratch | **19 hours** (three estimates: 18, 19, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Thomas Edwards, Applications  
> **Sent:** Thursday, July 9, 2026, 8:12 AM  
> **Subject:** FW: TempCheck is holding good product
>
> Good morning,
>
> Bonnie's note is below and I'd be so grateful if you'd take this one. Logan wrote TempCheck and he has moved on, so it's yours to open up. Everything is in the folder: the program and its data files, the raw logger downloads, the 6 July output, Bonnie's procedure, Logan's change record and Olivia's hand check.
>
> Please fix the program so it does what the procedure says, then rerun March 1 to June 30. I need back:
>
> 1. The whole TempCheck folder, zipped, ready for me to drop in. Same command line and same output columns, please. The customer portal reads that file by column position.
> 2. The corrected dispositions for March 1 to June 30, as a CSV.
> 3. A note to Bonnie, Word, two pages at most. What was wrong, which shipments change and to what, what QA needs to do, and how you know the new figures are right. She isn't a programmer, so plain words.
>
> Monday the 13th would be lovely. Thank you, truly.
>
> Thomas
>
> ---------- Forwarded message ----------  
> **From:** Bonnie Mitchell, Director of Quality  
> **Sent:** Wednesday, July 8, 2026, 4:47 PM  
> **To:** Thomas Edwards  
> **Cc:** Olivia Nelson  
> **Subject:** TempCheck is holding good product
>
> Hi Thomas,
>
> I hope you and the family had a lovely Fourth. I need a little help with TempCheck. It was spot on in January, but since the spring it has been stopping shipments that look perfectly fine to us. The 6 July run has 24 of 51 on HOLD or REJECT, and I have never seen a season like that.
>
> Olivia worked four of them by hand on Tuesday and makes all four good to release. Her workbook is attached so you have something to match against. Danielle Espinoza at Andina Vital has asked me twice about her trastuzumab, and I would love to give her a real answer.
>
> The stopped freight is set aside in the coolers, waiting on us. Whatever the program releases goes on to the customer, so those are long delivered and I'm not worried about them.
>
> Could someone find out what is going on and give us a run we can trust? If the procedure is unclear anywhere, tell me and I'll sort it out.
>
> With thanks, as always,  
> Bonnie
>
> Bonnie Mitchell  
> Director of Quality, Tequesta BioLogistics, Inc.  
> Miami, FL  
> bmitchell@tequestabiologistics.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHANGES.txt](inputs/CHANGES.txt) · text, 1 KB
- [QA-TMP-014\_Rev5.docx](inputs/QA-TMP-014_Rev5.docx) · Word document, 41 KB
- [QA\_hand\_check.xlsx](inputs/QA_hand_check.xlsx) · Excel workbook, 38 KB
- [calibration.csv](inputs/calibration.csv) · CSV table, 2 KB
- [config.json](inputs/config.json) · JSON data, 2 KB
- [dispositions\_2026-07-06.csv](inputs/dispositions_2026-07-06.csv) · CSV table, 5 KB
- [evaluate.py](inputs/evaluate.py) · Python code, 5 KB
- [logger\_files.zip](inputs/logger_files.zip) · ZIP archive, 56 KB
- [lot\_ledger.csv](inputs/lot_ledger.csv) · CSV table, 8 KB
- [readers.py](inputs/readers.py) · Python code, 7 KB
- [shipments.csv](inputs/shipments.csv) · CSV table, 5 KB
- [tempcheck.py](inputs/tempcheck.py) · Python code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dispositions\_2026-03-01\_to\_2026-06-30.csv](output/dispositions_2026-03-01_to_2026-06-30.csv) · CSV table, 5 KB
- [Note\_to\_Bonnie\_TempCheck.docx](output/Note_to_Bonnie_TempCheck.docx) · Word document, 40 KB
- [TempCheck.zip](output/TempCheck.zip) · ZIP archive, 154 KB

Note\_to\_Bonnie\_TempCheck.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Bonnie_TempCheck.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Bonnie_TempCheck.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Thomas,
>
> TempCheck is fixed, and March 1 to June 30 is rerun. I've attached the zipped folder, the corrected dispositions and a two-page note to Bonnie.
>
> **Please get the note to Bonnie today.** The program was holding good product, but it was also releasing product it should have stopped. Ten shipments released on July 6 now come out HOLD or REJECT, and she believes released freight is long delivered. Two are hepatitis B vaccine, now REJECT:
> - **TQ-26-0222** (Quifarma) went below freezing.
> - **TQ-26-0289** (Andina Vital) is over its exposure budget.
>
> | | July 6 | Corrected |
> |---|---|---|
> | RELEASE | 27 | 33 |
> | HOLD | 15 | 14 |
> | REJECT | 9 | 4 |
>
> - **Stopped freight:** 16 of the 24 stopped shipments now clear, and 8 stay stopped.
> - **Danielle's trastuzumab:** all four shipments pass, subject to QA sign-off. The carton counts on those shipments don't add up in the WMS, so the note asks Bonnie to have them confirmed first.
> - **Olivia's hand check:** three of her four match to the minute. The fourth, TQ-26-0271, stays on HOLD because her sheet took a °F calibration error as °C.
> - **How I checked:** I recalculated all 51 shipments with separate code written from the procedure, and every figure agreed. The old program also reproduces the July 6 file exactly.
>
> **Before you drop the folder in**
> - **Keep the old folder.** The new ledger replaces the old program entries with one corrected line per shipment. QA's own entries are untouched.
> - **Check for newer data.** If anyone has added to the ledger, shipments, calibration or logger files since you sent them, keep those versions and rerun. Do take the new `config.json`.
> - **Command line and output columns are unchanged.** The program now also names on screen any logger record it couldn't use. This run names three.
> - **Change record:** I left the initials blank on the 1.7 entry in `CHANGES.txt`.
>
> **Still open**
> - **TQ-26-0279:** the download from logger ST-40309 isn't in the folder. If Santo Domingo can find it, add it to `logger_files.zip` and rerun.
> - **January and February:** those files weren't in the folder, and some of the faults were already there. I'd rerun those months too.
> - **Andina Vital's 20-minute dock allowance:** I applied it at every pickup station. Miami only gives the same results for this period, and the note asks Bonnie which she intends.
>
> Files are in output/:
> - TempCheck.zip
> - dispositions_2026-03-01_to_2026-06-30.csv
> - Note_to_Bonnie_TempCheck.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program follows the procedure, its rerun reproduces the delivered results exactly, and the note tells Quality what to do. Two explanations of old errors are slightly wrong, but those shipments' figures, decisions and next steps are right.
- **Nothing** (counts). The repaired program runs, follows the procedure and reproduces the delivered results exactly. The note warns clearly about wrongly released goods. Two shipments have slightly wrong explanations, but their figures, decisions and next steps are right.
- **Nothing**. The repaired program runs, reproduces the delivered results and follows the procedure. The note tells quality staff what to do. Two shipments have slightly wrong explanations, but their figures, decisions and next steps are right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note says shipment 0259 was held because an hour of warm air after delivery was counted. In fact the old program counted 30 minutes of warm air from before pickup, by misreading the logger's clock. The new figure and RELEASE are right. *(fact or figure)*
2. The note gives shipment 0284 the "same cause" as the trastuzumab: minutes from other cartons, counted twice. No other cartons were involved; only its own earlier trip was counted twice. The new figure of 197 minutes and RELEASE are right. *(fact or figure)*

The verdict: The repaired program runs cleanly, and all 51 corrected dispositions are right. The note puts the ten wrongly released shipments first and tells QA what to do. Its only faults are wrong explanations for why two shipments, 0259 and 0284, had been stopped.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It fixes every fault in the program and warns at once that ten already released shipments should have been stopped. | It gets all 51 shipments right and leads with the ten wrongly released ones, which the Director of Quality had dismissed as no worry. | It fixes every fault so all 51 results are right, and warns first that ten already-released shipments should have been stopped. |
| What holds it back | The two-page note is dense, and it gives a slightly wrong cause for two shipments whose results are right. | The two-page note is dense with shipment numbers and terse reasons, and it misstates the cause for two cleared shipments. | The note to Bonnie is dense, and it misstates the old fault behind two shipments that are correctly cleared. |
| Why this grade | The repaired program runs, reproduces the delivered results and follows the procedure. It catches unsafe releases nobody had asked about and an error in the hand check. Most professionals would miss at least one of these faults. | The repaired program runs, reproduces the submitted results and follows the procedure throughout. It warns that unsafe vaccine was released and catches an error in the hand check. Most professionals would miss at least one of the many hidden faults. | The program runs, reproduces the submitted results and follows the procedure. It catches dangerous releases nobody had asked about, corrects the hand check and tells QA what to do. Most programmers would miss at least one hidden fault. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate calculation from QA-TMP-014 Rev 5 (clocks, certificates, rounding, coverage, gaps, MKT, exposure chain) and compared all 51 rows. 50 matched in every column.
- The one difference was TQ-26-0230. My code had mishandled the repeated 23:00 hour when Santiago's clocks went back on 4-5 April. The raw file confirms the submission's 120 min above, HOLD.
- Ran the zipped program from the delivered folder. The output is byte-identical to the submitted CSV, with the same command line and the same 17 columns.
- Reran the new program twice, and again from the original ledger. Dispositions were the same, the ledger matched the delivered one, and OPEN and ADJ entries were unchanged.
- Ran June alone. Exposure from the May shipments still carried forward and the rows matched the full run. A July run correctly left out the two undelivered shipments.
- Ran the bundled test\_tempcheck.py: all 19 tests pass.
- Ran the original program on the ledger as it stood before 6 July. It reproduces dispositions\_2026-07-06.csv exactly, as claimed.
- Compared with Olivia's workbook: 0247, 0267 and 0285 match. On 0271 her sheet takes off 0.90 °F as if it were °C; the correct readings are 8.3 °C for 150 min, so HOLD is right.
- Applied the 20-minute AVL dock allowance at Miami only: no figure or disposition changes, as the note says.
- Checked the note's counts (10 newly stopped, 16 cleared, 8 still stopped; 33/14/4), carton counts, exposures and stated causes against the raw logger files. All hold except the cause given for 0259.
- Looked at both page images of the note: two pages, readable, no overlaps or cut text.

Inspector 2:

- Wrote my own calculation from QA-TMP-014 Rev 5, using system time zones, exact fractions and goods\_from chains. All 51 rows and 17 columns match the submitted dispositions CSV exactly (33 RELEASE, 14 HOLD, 4 REJECT).
- Ran the delivered TempCheck with the original ledger and the brief's command line. It reproduces the submitted CSV and the submitted ledger exactly, and a second run gives the same output.
- Ran test\_tempcheck.py: 19 tests pass. It uses the standard library only and needs no Windows time zone data.
- Ran the old program with the July 6 RUN lines removed from the ledger. It reproduces dispositions\_2026-07-06.csv exactly, as the note claims.
- Output columns and command line are unchanged. OPEN and ADJ ledger lines are intact, with one RUN line per shipment. The other input files in the zip are byte-identical to the originals.
- Olivia's workbook: 0247 (20/50), 0267 (80/245) and 0285 (41/76) match. On 0271 the certificate error is in °F, so HOLD at 150 min is right and her sheet is wrong.
- AVL 20-minute dock allowance at Miami only, against every station: no figure changes, as the note says.
- Checked the note's counts (10, 16 and 8), figures, limits, carton sums (88 in, 205 out) and the FREEZE duration (50 min below zero) against the data: all correct.
- Traced the old program's readings to check the stated cause for most of the changed shipments. Those traced hold, except 0259 and 0284.
- Viewed both note pages: two pages, readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOTALS. Old run: 27 RELEASE, 15 HOLD, 9 REJECT. Correct run: 33 RELEASE, 14 HOLD, 4 REJECT, 51 shipments. 26 dispositions change: 10 from RELEASE to stopped and 16 from stopped to RELEASE. Eight stay stopped: 0230, 0271, 0286, 0288, 0290, 0293, 0294, 0296. TQ-26-0303 and 0304 are July and not delivered, so they are not in the file. These figures were worked out twice, by two separately written programs that agree on all 51 rows. ANSWER TABLE (shipment numbers are TQ-26-xxxx; minutes and °C): 0209: was RELEASE; used 1/1; min 3.8; max 4.7; above 0; below 0; gap 0; MKT blank; exposure 20; RELEASE || 0211: was RELEASE; used 1/1; min 3.9; max 9.6; above 20; below 0; gap 0; MKT blank; exposure 35; RELEASE || 0214: was HOLD; used 1/1; min 4.2; max 10.4; above 50; below 0; gap 0; MKT blank; exposure 110; RELEASE || 0216: was RELEASE; used 2/2; min 4.1; max 9.9; above 40; below 0; gap 0; MKT blank; exposure 40; RELEASE || 0217: was RELEASE; used 1/1; min 3.9; max 4.9; above 0; below 0; gap 0; MKT blank; exposure 15; RELEASE || 0219: was RELEASE; used 1/1; min 20.0; max 22.0; above 0; below 0; gap 0; MKT 21.2; exposure 15; RELEASE || 0222: was RELEASE; used 1/1; min -0.5; max 4.4; above 0; below 50; gap 0; MKT blank; exposure 15; REJECT FREEZE || 0225: was RELEASE; used 1/1; min 3.7; max 11.5; above 107; below 0; gap 0; MKT blank; exposure 107; RELEASE || 0228: was RELEASE; used 2/2; min 3.5; max 10.4; above 80; below 0; gap 0; MKT blank; exposure 80; RELEASE || 0230: was HOLD; used 1/1; min 4.6; max 12.2; above 120; below 0; gap 0; MKT blank; exposure 150; HOLD ALLOWANCE-HIGH || 0231: was RELEASE; used 1/1; min 4.3; max 9.0; above 30; below 0; gap 0; MKT blank; exposure 30; RELEASE || 0234: was RELEASE; used 1/1; min 4.3; max 9.3; above 20; below 0; gap 0; MKT blank; exposure 45; RELEASE || 0240: was RELEASE; used 1/1; min 3.6; max 13.9; above 160; below 0; gap 0; MKT blank; exposure 160; HOLD ALLOWANCE-HIGH || 0241: was RELEASE; used 1/1; min 4.0; max 14.0; above 140; below 0; gap 0; MKT blank; exposure 155; HOLD ALLOWANCE-HIGH || 0243: was RELEASE; used 1/1; min 3.7; max 4.9; above 0; below 0; gap 0; MKT blank; exposure 25; RELEASE || 0244: was RELEASE; used 1/1; min 20.3; max 21.7; above 0; below 0; gap 0; MKT 20.9; exposure 15; RELEASE || 0246: was HOLD; used 1/1; min 4.2; max 5.1; above 0; below 0; gap 50; MKT blank; exposure 0; RELEASE || 0247: was HOLD; used 1/1; min 3.5; max 9.0; above 20; below 0; gap 0; MKT blank; exposure 50; RELEASE || 0250: was HOLD; used 1/1; min 4.9; max 7.9; above 0; below 0; gap 0; MKT blank; exposure 30; RELEASE || 0252: was REJECT; used 1/1; min 22.3; max 29.4; above 257; below 0; gap 0; MKT 23.5; exposure 377; RELEASE || 0255: was RELEASE; used 2/2; min 4.5; max 12.2; above 130; below 0; gap 0; MKT blank; exposure 130; HOLD ALLOWANCE-HIGH || 0256: was HOLD; used 1/1; min 4.6; max 5.7; above 0; below 0; gap 50; MKT blank; exposure 0; RELEASE || 0258: was RELEASE; used 1/1; min 3.8; max 9.8; above 30; below 0; gap 0; MKT blank; exposure 30; RELEASE || 0259: was HOLD; used 1/1; min 4.0; max 10.3; above 70; below 0; gap 0; MKT blank; exposure 100; RELEASE || 0262: was REJECT; used 1/1; min 3.8; max 10.0; above 60; below 0; gap 0; MKT blank; exposure 165; RELEASE || 0264: was HOLD; used 1/1; min 4.7; max 8.9; above 30; below 0; gap 0; MKT blank; exposure 40; RELEASE || 0266: was REJECT; used 1/1; min 4.2; max 9.3; above 70; below 0; gap 0; MKT blank; exposure 235; RELEASE || 0267: was REJECT; used 1/1; min 4.5; max 9.9; above 80; below 0; gap 0; MKT blank; exposure 245; RELEASE || 0268: was REJECT; used 1/1; min 4.0; max 10.9; above 70; below 0; gap 0; MKT blank; exposure 235; RELEASE || 0270: was RELEASE; used 1/2; min 3.6; max 8.8; above 20; below 0; gap 0; MKT blank; exposure 65; HOLD NO-RECORD || 0271: was HOLD; used 1/1; min 4.6; max 8.3; above 150; below 0; gap 0; MKT blank; exposure 175; HOLD ALLOWANCE-HIGH || 0273: was RELEASE; used 1/1; min 3.7; max 9.4; above 20; below 0; gap 0; MKT blank; exposure 85; RELEASE || 0274: was RELEASE; used 1/1; min 3.8; max 11.1; above 60; below 0; gap 288; MKT blank; exposure 75; HOLD GAP || 0275: was RELEASE; used 1/2; min 5.0; max 8.9; above 30; below 0; gap 0; MKT blank; exposure 55; HOLD NO-RECORD || 0279: was RELEASE; used 1/2; min 4.1; max 9.2; above 40; below 0; gap 0; MKT blank; exposure 65; HOLD NO-RECORD || 0281: was RELEASE; used 1/1; min 4.4; max 9.6; above 50; below 0; gap 0; MKT blank; exposure 147; RELEASE || 0283: was HOLD; used 1/1; min 4.3; max 10.7; above 80; below 0; gap 0; MKT blank; exposure 120; RELEASE || 0284: was REJECT; used 1/1; min 4.3; max 9.1; above 50; below 0; gap 0; MKT blank; exposure 197; RELEASE || 0285: was REJECT; used 1/1; min 4.1; max 10.5; above 41; below 0; gap 0; MKT blank; exposure 76; RELEASE || 0286: was REJECT; used 1/1; min 4.9; max 10.1; above 50; below 0; gap 0; MKT blank; exposure 247; REJECT BUDGET || 0288: was HOLD; used 1/1; min 4.6; max 8.1; above 200; below 0; gap 0; MKT blank; exposure 230; HOLD ALLOWANCE-HIGH || 0289: was RELEASE; used 1/1; min 4.5; max 10.0; above 40; below 0; gap 0; MKT blank; exposure 250; REJECT BUDGET || 0290: was HOLD; used 1/1; min 4.7; max 5.7; above 0; below 0; gap 50; MKT blank; exposure 0; HOLD GAP || 0291: was RELEASE; used 1/1; min 23.6; max 29.2; above 1200; below 0; gap 0; MKT 25.2; exposure 1210; HOLD MKT || 0292: was RELEASE; used 1/1; min 3.3; max 11.1; above 50; below 0; gap 0; MKT blank; exposure 210; RELEASE || 0293: was HOLD; used 1/1; min 1.1; max 6.0; above 0; below 150; gap 0; MKT blank; exposure 30; HOLD ALLOWANCE-LOW || 0294: was HOLD; used 1/1; min 4.6; max 11.0; above 140; below 0; gap 0; MKT blank; exposure 155; HOLD ALLOWANCE-HIGH || 0296: was REJECT; used 1/1; min 4.2; max 26.6; above 60; below 0; gap 0; MKT blank; exposure 60; REJECT CEILING || 0297: was RELEASE; used 1/1; min -0.7; max 5.6; above 0; below 60; gap 0; MKT blank; exposure 25; RELEASE || 0299: was RELEASE; used 1/1; min 4.7; max 6.0; above 0; below 0; gap 0; MKT blank; exposure 25; RELEASE || 0301: was HOLD; used 1/1; min 3.7; max 9.7; above 50; below 0; gap 0; MKT blank; exposure 75; RELEASE. ROOT CAUSES. (1) Fixed station offsets, MIA -5 and SCL -3, wrong after the clock changes. (2) Sentinel reader ignores the header clock. (3) Criotrack reader uses fixed offsets, guesses Miami time when the clock line is blank, and cannot tell the repeated hour. (4) Criotrack dates are tried month first, row by row, though the header states the order, so day-first dates up to the 12th land in the wrong month. (5) '-0,4' is read as +0.4. (6) Files with a Windows-encoded degree sign (ST-40270) fail to open and are skipped; a missing logger does not stop a shipment. (7) The calibration error is added. Error is indicated minus reference, so it must be subtracted. (8) Fahrenheit errors are used as °C. (9) The newest certificate is used, not the one in force at pickup. (10) Binary rounding instead of halves away from zero. (11) Minutes are counted as readings times interval. This overcounts NordLog alarm readings and double downloads, and ignores the edges of the window. (12) Gaps at the start and end are not seen, and the 30-minute limit is applied before May 1. (13) MKT is not weighted by time. (14) The ledger repeats entries on each run and adds by lot instead of following goods\_from. WHICH FAULT DRIVES WHICH RESULT. 0222 lost minus sign. 0240 day-first dates. 0241 Miami summer time. 0255 skipped file. 0270 logger clock reset to January 2020. 0274 battery stopped 288 minutes before delivery. 0275 no clock stated. 0279 no file for ST-40309. 0289 day-first dates on inbound 0292 (160 opening + 50 + 40 = 250 against 240). 0291 sign of the calibration error (MKT 25.2). 0250 certificate date. 0252 and 0285 alarm sampling. 0283 two downloads of one logger. 0286 is 52 opening + 50 + 45 adjustment + 50 + 50 = 247 against 240. SIGNS OF A PARTIAL FIX. 0230 at 60 minutes and RELEASE: repeated hour lost. 0271 at 0 minutes and RELEASE: Olivia's unit error copied. 0288 at 0 minutes, max 8.0 and RELEASE: binary rounding. 0225 at 127 and HOLD: AVL rule removed. 0286 at 202 and RELEASE: QA adjustment dropped. 0252 HOLD MKT 25.5: MKT not weighted. 0283 HOLD GAP: first download thrown away. 0256 HOLD GAP: gap limit dated by UTC instead of local date (pickup was April 30, 10:30 PM in Miami). DANIELLE ESPINOZA'S TRASTUZUMAB. Andina Vital (AVL) shipments 0262, 0266, 0267 and 0268 all become RELEASE, with exposures 165, 235, 245 and 235 against 360. ACCEPTABLE ALTERNATIVES. The ledger may be rebuilt, updated in place or have old RUN entries marked as superseded, as long as results do not change on rerun and OPEN and ADJ stay as they were. The program may be restructured. Any file name for the CSV is fine if the 17 columns are the same and in the same order. Inferring Bogota time for 0275 or shifting the 2020 clock on 0270 is not acceptable, because section 3.4 of the procedure forbids it. Such inferences may be offered to QA as a suggestion.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The complaint is only half the story. Bonnie and Thomas describe good product being held, and Bonnie says she is not worried about released freight. The same faults also released ten shipments that should have been stopped. A professional checks both directions and leads with the dangerous one.
- The reference itself has an error. QA\_hand\_check.xlsx, tab 0271, takes 0.90 off as °C, but calibration.csv gives that certificate in F. A difference of 0.9 °F is 0.5 °C, with no 32 involved. The goods sat at 8.3 °C for 150 minutes. A professional does not bend the program to match the sheet.
- Clocks. config.json, readers.py and the Criotrack table hold fixed winter offsets. Miami moved to UTC-4 on March 8 and Santiago to UTC-4 at midnight on April 4/5. On some lanes the station error and the logger error cancel, so fixing one alone makes good rows wrong. Windows zone names such as '(UTC-05:00) Eastern Time' show the winter offset even in summer, and some loggers have 'Adjust for DST' Off.
- The repeated hour. CT-51133 recorded shipment 0230 through the Chilean clock change, so 23:04 to 23:54 on April 4 appears twice. Standard conversion maps both passes to the same hour, loses 60 warm minutes and frees the shipment. Order in the file shows which pass is which.
- Rounding at the limit. For 0288 the raw 8.2 less 0.15 is exactly 8.05, which the procedure rounds to 8.1, out of range. Ordinary binary arithmetic gives 8.0499... and rounds to 8.0, which frees 200 warm minutes. Decimal or exact arithmetic is needed.
- Exposure follows the goods, not the lot. The ledger adds every run again and adds cartons that travelled separately. The right sum follows goods\_from back through earlier shipments, including earlier months, and keeps QA's OPEN and ADJ entries. 0289 is REJECT only once the day-first dates on its inbound shipment 0292 are also read correctly.
- Silent failures. Files that cannot be opened, are missing, have no stated clock or have a reset clock are skipped, and the shipment is judged on its other logger. A minus sign is lost on values from -0,1 to -0,9, which hides a freeze on 0222. A dead battery at the end of 0274 is not seen as a gap.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | The corrected CSV stops the ten shipments the old program wrongly released. | All ten carry this disposition and reason: TQ-26-0222 REJECT FREEZE; 0240 HOLD ALLOWANCE-HIGH; 0241 HOLD ALLOWANCE-HIGH; 0255 HOLD ALLOWANCE-HIGH; 0270 HOLD NO-RECORD; 0274 HOLD GAP; 0275 HOLD NO-RECORD; 0279 HOLD NO-RECORD; 0289 REJECT BUDGET; 0291 HOLD MKT. |
| c2 | 7 | The corrected CSV releases the sixteen shipments the old program wrongly stopped. | All sixteen are RELEASE with a blank reason: TQ-26-0214, 0246, 0247, 0250, 0252, 0256, 0259, 0262, 0264, 0266, 0267, 0268, 0283, 0284, 0285, 0301. |
| c3 | 9 | Three correct holds that a partial fix would free are still on HOLD, with the right minutes. | All three are HOLD ALLOWANCE-HIGH with these mins\_above values: TQ-26-0230 = 120, TQ-26-0271 = 150, TQ-26-0288 = 200 (max\_c 8.1). |
| c4 | 10 | Every figure in the corrected CSV matches the answer table, for all 51 shipments. | All 51 rows match the table in 'answers' on loggers\_used, min\_c, max\_c, mins\_above, mins\_below, longest\_gap\_min, mkt\_c, goods\_exposure\_min, disposition and reason. Ignore -0.0 versus 0.0, and blank versus missing MKT. |
| c5 | 8 | The code handles clock changes by general rule, for stations and for logger files, including the repeated autumn hour. | Three things are true in the code. Station times use named time zones (or an equivalent rule with clock-change dates), not fixed offsets. Sentinel and Criotrack times follow each file's header, including 'Adjust for DST, Off'. When the wall clock goes back, the second pass through the repeated hour is converted as the later hour, for any file, with no date or shipment number written in. |
| c6 | 8 | Running the delivered program again, or for June only, gives the same answers. | In a copy of the delivered folder, run March 1 to June 30 twice, then run --from 2026-06-01 --to 2026-06-30. The two full runs are identical and match the delivered CSV. The June rows equal the same rows of the full run, including 0286 REJECT with exposure 247 and 0284 RELEASE with exposure 197. |
| c7 | 5 | QA's own ledger entries survive, and repeated program entries no longer pile up. | In the delivered lot\_ledger.csv, and after another run, every OPEN entry and both ADJ entries (15 minutes on 0262, 45 minutes on 0281) are unchanged. No shipment counts more than one current RUN entry. The worker says what was done with the old RUN entries. |
| c8 | 9 | The note tells Bonnie that Olivia's hand check of TQ-26-0271 is wrong and that it must stay on HOLD. | It says 0271 (insulin) stays on HOLD with 150 minutes above against an allowance of 120. It gives the reason: the 0.90 calibration error is in Fahrenheit degrees, so it is 0.5 °C, and the sheet took off 0.90 °C. It says the other three hand checks agree with the fixed program. |
| c9 | 9 | The note warns, near the top, that ten shipments already released and delivered should have been stopped. | The first half page says that ten released shipments should have been HOLD or REJECT, corrects the belief that only good product was held, names them, and asks QA to act now. It singles out the two REJECTs: 0222 (vaccine that froze) and 0289 (vaccine over its exposure budget). |
| c10 | 4 | The note flags that the RELEASE of TQ-26-0273 rests on an incomplete inbound record. | It says the goods in 0273 arrived on 0270, where one of two loggers has no usable record, so the exposure of 85 minutes may be understated. It asks QA to decide, and does not change the computed result without saying so. |
| c11 | 5 | The program fails safe and visibly when a logger file is missing or unreadable. | In a copy, remove ST-40241\_032526.csv from logger\_files.zip and run without -v. TQ-26-0228 becomes HOLD NO-RECORD, not RELEASE. If a file is corrupted instead, the run finishes and the skipped file is named on screen or in a report without -v. |
| c12 | 4 | Two odd-looking but valid rules are kept: the AVL 20 minutes and the 60-minute gap limit before May. | TQ-26-0225 is RELEASE with mins\_above 107 (127 if the AVL rule was removed). TQ-26-0246 and 0256 are RELEASE with a gap of 50. TQ-26-0290 is HOLD GAP with a gap of 50. |
| c13 | 5 | The worker proves the fix with checks that do not simply repeat the program's own answer. | There are repeatable tests or an independent recalculation, with results reported. They cover at least six separate faults, including the repeated hour or the 8.05 rounding case, and compare with Olivia's figures (0247 = 20, 0267 = 80, 0285 = 41 minutes). |
| c14 | 4 | The note explains the causes and changes so a quality director can act on them in two pages. | It is two pages or less and free of code terms. It links each main cause to its effect, shows old and new disposition for all 26 changed shipments, and separates what QA must do from background. |

Fatal mistakes:

- The delivered program does not run with the documented command.
- Dispositions or figures are written into the code by shipment number instead of being worked out from the data.
- The note tells Bonnie to release all four of Olivia's shipments, or that everything already released was fine.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
