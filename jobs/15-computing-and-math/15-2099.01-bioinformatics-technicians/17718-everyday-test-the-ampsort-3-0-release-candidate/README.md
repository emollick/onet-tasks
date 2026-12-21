# Test the ampsort 3.0 release candidate

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17718

> **O\*NET task:** Test new or updated software or tools and provide feedback to developers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a new version of an in-house DNA read-sorting program through a test plan, record the results, and write up the faults for its developer. |
|:---|:---|
| Employer (invented) | Angels Gate Environmental Genomics, San Pedro, Los Angeles, CA |
| To hand over | Completed Excel test workbook and Word feedback document for the developer |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 13) |
| Left for a person after the AI | **4 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 4 minutes, 4 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Roberts <winona@angelsgategenomics.com>  
> **To:** Selam Dubois <selam@angelsgategenomics.com>  
> **Cc:** Christopher Delgado <christopher@angelsgategenomics.com>  
> **Date:** Tuesday, February 10, 2026, 8:52 AM  
> **Subject:** ampsort 3.0, can you put it through its paces?
>
> Hi Selam,
>
> Happy Tuesday! Dmitri sent over the release candidate for ampsort 3.0 on Friday and I'd love for you to be the one to test it before it goes anywhere near client data. It's the one that finally handles reads in both directions, and Keisha needs the degenerate primer part for the harbor sediment 16S job, which starts March 2. So, some excitement, but no pressure to wave it through.
>
> Christopher wrote a test plan and made two sets of simulated reads where we know where every read should go. It's all attached, along with Dmitri's release notes, both sample sheets, and 2.3 so you can compare old and new.
>
> Two things back from you, please:
>
> 1. Christopher's workbook, filled in. What you actually saw for every case, pass or fail, plus the top of the Run info tab. There are blank rows at the bottom for your own tests. His plan doesn't touch everything the release notes promise, so please poke at the rest too.
> 2. A Word doc of feedback for Dmitri that I can forward as is. Start with whether we should go live or hold, then the problems, written up the way he asks for at the end of the release notes. He's a contractor and only with us Fridays, so he'll be working from your doc and not much else.
>
> Please don't fix the script yourself, even if you can see what's wrong. He wants to make the changes in his own copy.
>
> End of day Thursday would be perfect, so it's waiting for him Friday morning. Oh, and the nightly job stays on 2.3 for now, nothing for you to do there.
>
> Thank you!! Coffee's on me,  
> Winona

Files that came with it ([all of them as text](inputs-as-text.md)):

- [16s\_testset.fastq](inputs/16s_testset.fastq) · FASTQ file, 352 KB
- [RELEASE\_NOTES\_3.0rc1.md](inputs/RELEASE_NOTES_3.0rc1.md) · text, 4 KB
- [ampsort\_2.3.py](inputs/ampsort_2.3.py) · Python code, 3 KB
- [ampsort\_3.0\_test\_plan.xlsx](inputs/ampsort_3.0_test_plan.xlsx) · Excel workbook, 89 KB
- [ampsort\_3.0rc1.py](inputs/ampsort_3.0rc1.py) · Python code, 13 KB
- [mifish\_testset.fastq.gz](inputs/mifish_testset.fastq.gz) · GZ file, 155 KB
- [samplesheet\_16s.csv](inputs/samplesheet_16s.csv) · CSV table, 1 KB
- [samplesheet\_mifish.csv](inputs/samplesheet_mifish.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ampsort\_3.0\_test\_plan\_filled.xlsx](output/ampsort_3.0_test_plan_filled.xlsx) · Excel workbook, 93 KB
- [ampsort\_3.0rc1\_feedback\_for\_Dmitri.docx](output/ampsort_3.0rc1_feedback_for_Dmitri.docx) · Word document, 46 KB

ampsort\_3.0rc1\_feedback\_for\_Dmitri.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ampsort_3.0rc1_feedback_for_Dmitri.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ampsort_3.0rc1_feedback_for_Dmitri.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Winona,
>
> My recommendation is to hold. ampsort 3.0rc1 has 2 blockers and 4 majors open, and Christopher's release rule allows none of either. I've filled in his workbook and written a six-page Word doc you can forward to Dmitri as is.
>
> Of Christopher's 23 cases, 15 passed and 8 failed. I added 18 tests of my own; 9 passed and 9 failed. Sorting itself is sound: every read it wrote went to the right sample with the right bases. These are the problems that need fixing first:
>
> 1. **Blocker: quality scores on reversed reads.** The sequence gets flipped but the scores don't, so about half the MiFish output has wrong quality.
> 2. **Blocker: reusing an output folder.** New reads are added to the old ones, with no warning. Christopher's plan didn't cover this one.
> 3. **Major: the 16S reverse primer.** One of its degenerate bases is matched wrongly, which costs good reads.
> 4. **Major: inserts of exactly the maximum length** are rejected.
> 5. **Major: samples with no reads** are missing from the summary. In the test that was the field blank and the PCR no-template.
> 6. **Major: duplicate tag pairs.** The run stops but reports success, so the nightly job would take it as finished.
>
> There are also five minors, which can stay open if the release notes list them.
>
> **Keisha's March 2 job:** 2.3 can't do it, so it depends on the next version. The doc asks Dmitri for that by Friday, February 20, which leaves a week to retest. I chose that date, so please change it if it doesn't suit.
>
> If he's late, there is a stopgap: typing N instead of V in the reverse primer gave exactly the expected 16S counts. It would also need a new folder for every run, and the maximum length set one higher. Using it would mean making an exception to the release rule, so that's your decision.
>
> **Before you forward it:**
> - Please send Dmitri the two read files and both sample sheets too, if he doesn't have them. His commands need them.
> - I dated the testing February 10, from your email, because the test computer's clock was wrong. Please correct it if needed.
> - I haven't seen the nightly script. Its command will have to change when 3.0 goes in, and if it only checks for codes 2 and 3, issue 7 becomes a major.
> - I didn't test Python 3.8 or real sequencing data.
>
> I didn't change the script.
>
> Selam
>
> Files are in output/:
> - ampsort_3.0_test_plan_filled.xlsx
> - ampsort_3.0rc1_feedback_for_Dmitri.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 4 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The test workbook is fully filled in, and the feedback gives a clear hold decision with problems the programmer can reproduce. The main commands I re-ran gave the reported results. One score is off by 0.001, which changes nothing.
- **Nothing** (counts). Every test is filled in, and the main faults reappeared when I reran the commands. The hold advice is sound and Dmitri can work from the document alone. One score is off by 0.001, which changes nothing.
- **Nothing**. I re-ran most of the reported problems and they reproduce as described. The hold advice is right, every test case is filled in, and the contractor can work straight from the document. The one wrong digit changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In problem 1 of the feedback document, the expected-error score for read MF00102 is given as 1.025. It should be 1.024. The read is still over the 1.0 limit, so the finding does not change. *(fact or figure)*

The verdict: The work rightly says hold, finds all six serious faults plus five minor ones, and gives the contractor commands and read names that reproduce them when run. The only error found is one score off by 0.001, which changes nothing.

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
| What it does best | It finds every serious fault, including ones the test plan missed, and gives the contractor commands, read IDs and line numbers he can act on immediately. | It finds every serious fault and writes each up with an exact command, expected and actual results, read IDs, severity and script line. | Finds every serious fault, including ones the test plan missed, and gives the contractor exact commands, read IDs, causes and target numbers for each. |
| What holds it back | Five minor issues and dense detail make the feedback a little long, and one expected-error figure is off in the last digit. | The feedback is long and dense, with five minor items and extra tables for a contractor who has one day a week. | Five minor issues and a long list of extra tests add reading, and one expected-error figure is off by 0.001. |
| Why this grade | All 23 planned tests are filled in and 18 useful ones added. The hold decision is right and tied to the release rule, and each problem is reproducible in the format the contractor asked for. Only a trivial rounding slip. | Both requested items are complete and ready to forward. All planned tests are filled in, eighteen useful ones are added, the hold decision is well supported, and the only error found is a harmless rounding slip. | The hold decision is clear and correct. All 23 planned tests are filled in, 18 useful ones added, and each problem can be reproduced from the document alone. The only confirmed slip is trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The hold recommendation is right, every test case is filled in, and the developer gets commands, read names and line numbers he can act on. The known slips are small and change neither the decision nor the fixes.
- **Nothing** (the middle answer). The hold decision is right. The main failures I re-ran came out as reported, and the developer gets clear commands, causes and target numbers. The remaining slips are small wording or rounding points that change nobody's action.
- **Nothing**. The hold decision is right, the main problems reproduce when the program is run, and the developer gets clear steps and causes. The remaining slips are small wording or rounding points that change nobody's decision or fix.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the message's stopgap paragraph, add that samples or blanks with no reads will still be missing from the summary, so it must be checked by hand against the sample sheet.
- **4 minutes** (counts). Add a sentence to the message's stopgap paragraph: samples or blanks with no reads will be missing from the summary, so check it by hand against the sample sheet.
- **4 minutes**. Add a sentence to the message's stopgap paragraph: samples or blanks with no reads will still be missing from the summary, so check it by hand against the sample sheet.

### Confirmed mistakes

Mistakes that matter:

1. The message's fallback for running the March 16S job on this version lists three precautions but omits a fourth problem: samples or blanks with no reads would still vanish from the summary. It should say to check the summary against the sample sheet by hand. *(missing)*

Slips that would do no harm:

1. Problems 1, 4 and 5 in the developer's document all write to the same output folder, although problem 2 warns that reusing a folder piles up reads. Each needed its own folder, or a note that it is one run. *(does not work)*
2. Problem 6 says every other sample sheet fault tried gives exit code 2. The same document shows two that don't: an accented letter gives 1 and a missing sample ID gives 0. *(fact or figure)*
3. The document and workbook say 88% of bases in reversed reads carry another base's score. Practically all of them do; 88% is the share where the wrong score also happens to differ in value. *(fact or figure)*
4. The expected error figure for read MF00102 is given as 1.025. It should be 1.024, as the test plan's own table says. The read is over the limit either way. *(fact or figure)*

The verdict: The testing is thorough and reaches the right decision to hold, with all six serious faults found, correctly explained and reproducible. The main gap is the fallback plan for the March job, which doesn't warn that empty blanks would still vanish from the summary.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It finds every serious fault, including the reused-folder one the plan missed, and gives Dmitri exact commands, read IDs, script lines and target totals. | Finds every serious fault, including the folder-reuse bug the plan missed, and gives Dmitri exact commands, read IDs, line numbers and expected totals. | It finds every serious fault, including two the test plan missed, and gives Dmitri exact commands, read IDs, causes and expected totals. |
| What holds it back | The stopgap for the March 16S job does not warn that samples or blanks with no reads would still be missing from the summary. | The stopgap for the March 16S job forgets to warn that samples or blanks with no reads still vanish from the summary. | The stopgap for the March 16S job omits that blanks and samples with no reads would still vanish from the summary. |
| Why this grade | The hold decision is right and well proven, every test is recorded, and the developer can work from the document alone. The slips are small; the one gap sits in an optional fallback. Most testers would find and explain less. | The hold decision is right and well evidenced, all 23 planned cases are filled in, and 18 useful extra tests were added. The contractor can work from the document alone. The slips are small and change no decision. | The hold decision is right, every test is recorded with real numbers, and the developer can work from the document alone. Its slips are small, and the one gap concerns an optional fallback whose underlying fault is reported elsewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran rc1 on both test sets in every scenario, A to H plus --tag-mm 2, --max-len 201 and N-for-V: every category count in the workbook and doc matched.
- Compared rc1 with 2.3 (forward only, filters off): 7 files identical, 6 one read short, 3 with no file, as reported.
- Checked reversed reads base by base: 527 with wrong quality, 88% of bases affected, and the same 5 reads over the limit let through. The MF00004 quality strings match.
- Checked forward reads: all 474 are exact slices of the input.
- Checked the V and B complement fault: 12 reads lost at default, 129 at --primer-mm 0, 184 of 558 tagged reads with A at the V. The only bases matched wrongly are A and T, for codes B and V.
- Reused output folders: 2002 reads after two runs, 91 against 60 for CAB-01 with a split file, and 1501 after a cut .gz then the good file. All as reported.
- Ran the commands for issues 1 to 11: exit codes, messages and counts match the doc.
- Cut the FASTQ inside record 501 in four places, and added a trailing blank line: results as reported.
- Patched a scratch copy for issues 1, 3 and 4: it gives Christopher's expected totals for MiFish scenarios A to F.
- Checked the cited script line numbers, the pass/fail tallies (15/8 and 9/9) and the weekdays: all correct.
- Compared the workbook with the original plan: the Truth table and Expected counts tabs are unchanged.
- Looked at all six page images of the Word doc: nothing cut off or overlapping.

Inspector 2:

- Re-ran 3.0rc1 on the MiFish set with defaults, --orient fwd (with and without --max-ee off), --tag-mm 0 and 2, --primer-mm 0 and 1, and --max-len 201: all category totals match the workbook and doc
- Re-ran the 16S set with V and with N, at --primer-mm 2 and 0: 516/227 passed with V, 528/351 with N, as reported; 12 and 129 good reads lost, all with A at the V position
- Checked all 527 passed reversed reads against the input: bases and sample right, quality wrong in all 527, and the five named reads are the ones over the error limit
- Checked the MF00004 quality strings, the 6-base offset, the length-edge read counts and the near-1.0 expected errors: all correct
- Ran the doc's commands for issues 1 to 11: every one reproduces the behaviour and exit code described
- Compared sample files with 2.3 output: 7 identical, 6 each one read short, as reported
- Compared summary.csv with the per-sample tables: 14 of 16 MiFish rows present, 4 match; 16S rows low by 1 to 3 reads, only EB-22 matches
- Compared the filled workbook with the original: no plan text, expected counts or truth table values changed; tallies 15/8 and 9/9 are correct
- Checked the cited line numbers against the script: all point to the right code
- Simulated the suggested 16S stopgap (N for V, new folder, --max-len 261) with a clean extraction blank: the blank disappears from the summary
- Looked at page images of the workbook test cases and the Word doc (pages 1, 3 and 6): readable, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: hold. The plan's release rule allows no open Blocker or Major, and several are open. Of 23 planned cases, 15 pass and 8 fail: TC-02, 03, 04, 06, 13, 15, 16 and 22. These trace to five defects; a sixth shows up only when testing the release notes beyond the plan.
   - The work **agrees**
2. Defect 1 (Blocker): flipped reads keep the quality string in its original order. sort\_read sets seq = flipped but never reverses qual. All 527 reverse-sequenced reads that pass at MiFish defaults are affected; sequences are right, quality scores belong to the wrong bases. It also shifts the expected-error slice, so 5 reads that should be high\_ee pass: MF00102, MF00218, MF00682, MF00757, MF00966. Fails TC-06 and contributes to TC-03 and TC-04.
   - The work **agrees**
3. Defect 2 (Major): the COMPLEMENT table has no B or V, so the V in 806R (GGACTACNVGGGTWTCTAAT, position 9) stays V in the reverse complement when it should become B. Reads with A at primer position 9 (T in the read) are charged a false mismatch. 16S at --primer-mm 0: no\_primer 323 against 194 expected, 129 good reads lost (passed 227 against 351). At default mismatches: 29 against 17, 12 reads lost (passed 516 against 528). Fails TC-15 and TC-16.
   - The work **agrees**
4. Defect 3 (Major): --max-len is exclusive (size >= max\_len), though the notes say inclusive. All 11 MiFish reads with a 200-base insert are dropped as too\_long (28 against 17), e.g. MF00059, MF00204. In the 2.3 comparison 6 forward 200-base reads are missing and everything else is identical. Fails TC-13 and TC-02, contributes to TC-03 and TC-04.
   - The work **agrees**
5. Defect 4 (Major): samples with no assigned reads are left out of summary.csv, because per\_sample only holds samples already seen. At MiFish defaults the blanks FB-1105 and NTC-19 have no row (14 rows, 16 samples). Fails TC-04.
   - The work **agrees**
6. Defect 5 (Major): two samples with the same tag pair give the right message and no output folder, but exit code 0 where 2 is documented, because main() does a bare return. nightly\_sort.sh would treat it as success. Fails TC-22.
   - The work **agrees**
7. Defect 6 (Blocker or Major, not in the plan): running again into an existing --out folder appends to the sample FASTQs, because SampleWriter opens them in append mode; the notes say earlier results are replaced. A repeated MiFish default run gives 2,002 reads in the FASTQs while summary.csv and run\_totals.csv still say 1,001. 2.3 overwrites.
   - The work **agrees**
8. MiFish default run totals from 3.0rc1 against expected: no\_tag 43/43, tag\_jump 14/14, no\_primer 22/22, too\_short 21/21, too\_long 28/17, high\_ee 12/17, passed 1001/1007 (total 1141). The net loss of 6 is 11 lost to defect 3 less 5 wrongly passed by defect 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
