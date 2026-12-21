# Inspect a batch of scanned bridge drawings

[All jobs](../../../README.md) › [Production](../../README.md) › [Photographic Process Workers and Processing Machine Operators](../README.md) › everyday assignment for O\*NET task 19483

> **O\*NET task:** Review computer-processed digital images for quality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 50 processed scans of old railway bridge drawings at full size, log each one's faults and disposition, and write the rework list for the scanner operator. |
|:---|:---|
| Employer (invented) | Midland & Gulf Railway Company, Imaging Laboratory, Kansas City, MO |
| To hand over | Excel workbook (inspection log and rework list) |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MIDLAND & GULF RAILWAY COMPANY**  
> **Engineering Records: Weekly Imaging Meeting, Notes**  
> Thursday, December 10, 2026, 9:00 a.m., Kansas City general offices
>
> **Present:** Peggy Carlson (Engineering Records), Angela Hunt (Imaging Laboratory), Ravi Dean (Bridge Engineering), Samuel Rogers (scanner), Brandon Sandoval (card preparation), Malia Bishop (image inspection)
>
> **Bridge card conversion, Nevada Subdivision**
>
> Mr. Rogers scanned batch BR-1187 on December 9. It holds 48 bridge drawings with a test target at each end, and it is the first batch run on the new automatic processing profile. No one has yet looked at the processed images.
>
> Mr. Dean stated that Bridge Engineering will load the Nevada Subdivision files on Wednesday, December 16. His engineers will rate bridges from these drawings, so an image with a missing dimension must not reach them. He will take whatever part of the batch is ready.
>
> **Action item 1. M. Bishop, due Tuesday, December 15**
>
> Inspect all 50 images in batch BR-1187 under IP-14 and complete Form IL-22 in Excel, both sheets:
>
> - the inspection log, with a disposition for every image, the two target readings and the batch result;
> - the rework list, from which Mr. Rogers will reprocess or rescan and Mr. Sandoval will correct the index.
>
> Return the one completed workbook to Ms. Hunt, named `BR-1187_inspection_log.xlsx`. No separate report is required.
>
> The review set is a PDF of the processed images at full resolution, one image to a page at actual size, with the image file name below each. The card index, the scanner log, IP-14 and the blank form are in the same folder.
>
> Notes by P. Carlson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BR-1187\_card\_index.xlsx](inputs/BR-1187_card_index.xlsx) · Excel workbook, 10 KB
- [BR-1187\_review\_set.pdf](inputs/BR-1187_review_set.pdf) · PDF, 2.2 MB
- [BR-1187\_scanner\_log.csv](inputs/BR-1187_scanner_log.csv) · CSV table, 6 KB
- [IL-22\_inspection\_log\_form.xlsx](inputs/IL-22_inspection_log_form.xlsx) · Excel workbook, 9 KB
- [IP-14\_image\_inspection.pdf](inputs/IP-14_image_inspection.pdf) · PDF, 71 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BR-1187\_inspection\_log.xlsx](output/BR-1187_inspection_log.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> I've inspected all 50 images in batch BR-1187 under IP-14 and completed both sheets of Form IL-22, ready to go to Ms. Hunt. The batch result is **Release in part**.
>
> **Targets:** Both pass. Each resolves 2.0 lp/mm at the center and all four corners, and each scale line measures 10.00 in.
>
> **Drawings:** 34 of the 48 can be released, and 14 are held. The limit for a partial release is 16.
>
> | Disposition | Seq |
> |---|---|
> | Accept with note | 9 (film scratch), 17 (water stain) |
> | Reprocess | 5, 12, 14, 20, 21, 28, 43 |
> | Rescan | 23, 34, 37, 38, 39, 47 |
> | Correct index | 30 |
>
> - **Before the December 16 loading:** B-1388 (Bridge 66.7) is the only file with every sheet released. The other seven each have at least one sheet held, and Mr. Dean should know that before his engineers start rating.
> - **Seq 23 is the wrong drawing:** The file named as B-1719 sheet 5 actually shows sheet 4, a repeat of seq 22. Sheet 5, Portal and Lateral Bracing, is not in the batch. Mr. Rogers should read the film in card 35-18019 before he rescans it.
> - **Seq 5 looks usable but is not:** The dimension figures on the girder elevation and cover plate diagram did not print. The card index notes light pencil dimensions, so it may take more than one threshold setting to bring them out.
> - **Seq 30 is a good image:** It needs only the file number changed from B-2147 to B-2174, in the index and in the file name.
>
> **Please check:**
> - I entered M. Bishop as inspector, from the action item, and 12/11/2026 as the date inspected. Confirm or change both before it goes in.
> - The threshold (about 150) and crop figures on the rework list are my estimates, taken from how the good sheets in this batch ran. Mr. Rogers may need to adjust them.
> - "Done by / date" is blank for Mr. Rogers and Mr. Sandoval to fill in. The 14 held images need inspection again after rework.
>
> The workbook is `output/BR-1187_inspection_log.xlsx`.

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

- **Nothing**. All the faulty images were caught, sorted correctly and given workable repair instructions, and the part-release result follows the rules. The one misstatement about other sheets' settings is background only; the recommended setting is right.
- **Nothing** (counts). Every faulty image I could find is caught and sent to the right fix, and the batch result follows the rules. The one misstatement about other sheets' settings changes nothing, because the recommended setting is right.
- **Nothing**. All 50 images have sound decisions, the faulty ones are held back, and the repair instructions are right. The one misstatement about other sheets' settings changes nothing, because the recommended setting is still correct.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Rework items 1 and 7 say the other sheets were processed at black-and-white cutoff settings of 145 to 157. Only the sound sheets were; the out-of-focus sheet, number 34, ran at 181. The recommended setting of 150 is still right. *(fact or figure)*

The verdict: The inspection finds every faulty image, sends each to the right remedy, and correctly releases the batch in part, with instructions the operator can follow. The only flaw is a harmless overstatement about the settings used on the other sheets.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every faulty image, separates reprocessing from rescanning correctly, and gives the operator exact settings and checks for each repair. | Every faulty image is caught, correctly sorted into reprocess, rescan or index fix, with exact settings the operator can work from. | Every faulty image is caught, correctly sorted between reprocessing and rescanning, and given exact settings the scanner operator can work from. |
| What holds it back | Some rework instructions are wordy, and two misstate the threshold range of the other sheets by overlooking the out-of-focus one. | Two rework notes say all other sheets ran at cutoff 145 to 157, overlooking the blurred sheet that ran at 181. | Two rework notes say the other sheets ran at 145 to 157, overlooking the blurred sheet that ran at 181. |
| Why this grade | All 50 images are logged, all 14 bad ones are held with the right remedy, and the partial release is correct. The repair instructions are more specific than most inspectors would write, and the only slip is harmless. | All 14 bad drawings are held, the sound ones released, and each repair instruction gives specific settings and checks. Most experienced inspectors would miss a detail or write thinner instructions; the only slip is harmless. | All 50 images are logged, all 14 faulty ones are held back with the right remedy, and the batch result is correct. The rework instructions are more exact than most inspectors write, and the only slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 50 images are logged. The faults I could see in the drawings match the log, the release decision follows the lab's rules, and the rework instructions are clear enough to act on. Estimated settings are flagged openly.
- **Nothing** (counts). Every image has a sound decision, the faulty drawings are all held back, and the rework instructions are clear enough to act on. The inspector's name and date are filled in and openly flagged for confirmation.
- **Nothing**. Every faulty image I could see is caught, coded and sent to the right fix. The sheet details match the drawings, the batch result follows the rules, and the rework instructions can be followed as written.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The inspection log catches every faulty scan, gives each the right remedy, and correctly releases 34 of the 48 drawings. The rework instructions are specific enough to follow without opening the log, and checking against the images found nothing wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every faulty image, including the wrong drawing and the faint missing dimensions, and correctly separates reprocessing from rescanning with usable settings. | It catches every faulty image, including the duplicate sheet and the swapped file number, and correctly separates reprocessing from rescanning. | Every faulty image is caught and correctly sorted into reprocess, rescan or index correction, with instructions the operator can work from directly. |
| What holds it back | Some rework instructions are long for a form cell, and the threshold and crop settings are estimates the operator must prove. | Some log notes and rework instructions are long and set in small type, so the operator must read closely to find the action. | Some rework instructions are wordy for a form, and the inspector's name and inspection date were filled in and need confirming. |
| Why this grade | All 50 images are logged with sound decisions and the batch result is right. The scanner operator and index clerk can work straight from the rework list. Most inspectors would give thinner descriptions and instructions. | All 50 images are logged, the faults and batch result match the drawings and the procedure, and the operator gets specific settings to work from. Few inspectors would be this complete and error-free. | I found no wrong decision on any of the 50 images. It catches the easily missed duplicate drawing and missing dimensions, spares old cards needless handling, and gives exact repair settings most inspectors would leave vague. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read title blocks of all 50 images against index, file names and log: file no., sheet and rev entries are right; only seq 30 (B-2147 for B-2174) and seq 23 (sheet 4 for sheet 5) disagree, and both are caught
- Viewed all 50 sheets whole and the drawing area of every accepted sheet enlarged: no missed dropout, crop, polarity, mirror or skew fault found
- Searched for a streak at capture column 2719 on every image: present only on seq 37, 38 and 39, as logged; seq 36 and seq 40 are clear
- Zoomed both targets: five bars count at 2.0 lp/mm in the patterns checked at the center and corners, 2.5 does not resolve; start scale line measures 10.00 in.
- Checked seq 9 scratch and seq 17 stain at full size: figures and notes still read, the marks are where the log puts them, and the index says no other card is on file, so N is right
- Checked P versus S choices against IP-14 section 4 and the scanner log: seq 5, 12, 14, 20, 21, 28, 43 are processing faults; seq 23, 34, 37-39, 47 are capture or card faults
- Recounted dispositions: 34 A including 2 targets, 2 N, 7 P, 6 S, 1 X = 50; 14 of 48 held against a limit of 16, so Release in part is right
- Checked rework list settings against the scanner log: thresholds, crops, skew, mirror, polarity, card numbers and file names agree; proposed crop figures work out
- Checked message claims: 34 drawings releasable, and B-1388 is the only one of eight files with every sheet released; both true
- Checked the form: both sheets complete, count formulas intact, file name as asked, printed pages legible

Inspector 2:

- Read all 48 title blocks from the full-resolution images against the card index and log columns C to E: file no., sheet and rev agree. The only index error is seq 30 (B-2147 should be B-2174), and the log catches it.
- Viewed all 50 images as whole sheets and worked out dispositions independently: P 5, 12, 14, 20, 21, 28, 43; S 23, 34, 37, 38, 39, 47; X 30; N 9, 17; all others A. The submission matches exactly.
- Searched every image for streaks at capture column 2719: edge-to-edge line on seq 37, 38 and 39 only, as logged.
- Enlarged all five patterns on both targets: 2.0 lp/mm resolves at every position in both directions and 2.5 does not. The log is correct.
- Measured the scale lines in pixels: about 2,000 px at 200 dpi, or 10.00 in., on both targets. Correct.
- Batch result: 14 of 48 held against a limit of 16, both targets pass, so 'Release in part' is right.
- Rework settings checked against the scanner log (thresholds, crop, skew sign, mirror, polarity, 390 px shift on seq 47): as-run values match and the required values point the right way.
- Enlarged seq 9 and seq 17: scratch and stain are where described, and the figures and notes can still be read, so N is justified.
- Enlarged seq 5: no dimension figures print on the girder elevation or cover plate diagram, as stated.
- Compared the workbook with the blank form: headings, count formulas and drop-downs intact, counts total 50, text not cut off in the rework list page rendered.
- Checked the message: 34 released, 14 held, B-1388 the only complete file. All correct, and the assumed inspector and date are flagged for confirmation.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The inspection log and rework list are complete, internally consistent, and match the scanner log, card index and review images; the clearly labelled estimates and blank sign-off fields are intentional.
- **GPT-6.1 Terra (OpenAI): nothing**. The workbook records all images and provides actionable rework instructions, with the partial-release decision and provisional inspection details clearly identified in the message.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions over all 50 rows: A 34 (32 drawings plus both targets), N 2, P 7, S 6, X 1. Every other image than those named below is clean; small residual skew (0.12 degree or less) and isolated specks are acceptable.
   - The work **agrees**
2. Batch result: Release in part. Both targets pass (scale line 10.00 in., resolution about 2.0 lp/mm, at least 1.6; 2.5 does not resolve at every position) and 14 of 48 drawings (29 percent) need P, S or X, under the one-in-three limit. 34 drawings can be released.
   - The work **agrees**
3. P, reprocess from capture: 005 dropout (threshold 92, raise to about 150); 012 right edge, border and title block cropped (crop\_x1 4305, extend to about 4650; capture runs to 4899); 014 skew 1.9 degrees clockwise, over the 1.50 automatic limit, rotate 1.9 counterclockwise and recrop; 028 fill-in and dirty background (threshold 207, lower to about 150); 043 white on black, SP positive film run as NEG, set POS.
   - The work **agrees**
4. P, reprocess from capture: 020 and 021 reversed reading. Both are diazo duplicates run with mirror N; set mirror Y, as was done for the other diazo cards 031 and 040.
   - The work **agrees**
5. S, rescan: 037, 038 and 039 carry the same vertical scanner streak about 12.3 in. from the left edge (near capture column 2717). It is absent from 036 and from 040 on, after the gate glass was cleaned. All three are rescanned even where the line crosses little information.
   - The work **agrees**
6. S, rescan: 023 shows sheet 4 (Floor System, same as 022) under the name of B-1719 sheet 5, Portal and Lateral Bracing, so card 35-18019 must be fed; 034 out of focus (focus 31, buckled mount, small lettering unreadable); 047 bottom border and lower title block lost, crop\_y1 3799 is the capture edge, so reprocessing cannot recover it.
   - The work **agrees**
7. X, correct index: 030 image is good, but the title block reads B-2174 sheet 5 rev 0 while the index and file name say B-2147. Correct the index and rename to BR\_B2174\_S05\_R0.tif.
   - The work **agrees**
8. N, accept with note: 009 long film scratch running from top to bottom right of center; 017 water stain at lower left, from the original tracing. Both are recorded at card prep with no other card on file, and all information can be read.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
