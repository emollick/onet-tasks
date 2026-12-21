# Test a parentage software release candidate

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17718

> **O\*NET task:** Test new or updated software or tools and provide feedback to developers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a new version of a penguin parentage and kinship program, report its faults to the developer, and tell the lab director whether and how to use it. |
|:---|:---|
| Employer (invented) | Lemon Hill Conservation Genetics LLC, Philadelphia, PA |
| To hand over | Word report to the developer, zip of small reproduction files, Excel test log and one-page Word memo |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 30) |
| Left for a person after the AI | **21 minutes**, so 98.7% of a person's time is saved (three judges: 15 minutes, 21 minutes, 45 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 39 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **Lemon Hill Conservation Genetics LLC**
>
> **To:** Bioinformatics Technician  
> **From:** Guadalupe Whitfield, Director  
> **Date:** Monday, May 18, 2026  
> **Re:** SireLine 3.0.0rc2
>
> Keith Weber at Tinicum has sent us the second release candidate of SireLine. Test it against 2.4.1, the version we run now, and tell him what you find. He tags the final build on Friday, and it goes to 31 sites. He can act on anything he has by noon Thursday.
>
> Cover all three commands: freq, assign and kin. Use our own files. They are the ones for the Consortium's 2026 summary, which is due on May 29. Follow QP-07.
>
> I need these by 10 a.m. Thursday:
>
> 1. **SireLine_rc2_feedback.docx.** This is your report to Keith. Number the problems, most urgent first. Say what should hold the release and what can wait. Confirm the changes that are right. I will forward it as it stands, so write it to him.
> 2. **repro.zip.** The small input files he needs to see each problem for himself, with a plain-text readme giving the commands and the expected and actual results.
> 3. **test_log.xlsx.** Our internal record. List every test you ran, with the files and settings, the expected result, the result from each version and your verdict. Include the case-by-case and bird-by-bird comparisons, with a cause for each difference outside our limits.
> 4. **memo_to_GW.docx.** One page, to me. For each command, do we accept rc2, accept it with restrictions, or stay on 2.4.1? Then tell me exactly how to run the Consortium job, in order, with the version and settings for each step. Anita will run it from your memo while you are out next week. Add anything else I have to act on.
>
> Keith's note, Steven's quick check and the Consortium's order are in the folder with the programs, the guide and the data. Both versions run on plain Python with nothing to install. Run them as delivered.
>
> Don't send anything to Keith or the Consortium yourself. It all comes through me.
>
> GW

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-08\_Consortium\_order.eml](inputs/2026-05-08_Consortium_order.eml) · email, 1 KB
- [2026-05-15\_SireLine\_rc2\_thread.eml](inputs/2026-05-15_SireLine_rc2_thread.eml) · email, 2 KB
- [CHANGELOG\_3.0.0rc2.txt](inputs/CHANGELOG_3.0.0rc2.txt) · text, 2 KB
- [QP-07\_software\_acceptance\_rev4.docx](inputs/QP-07_software_acceptance_rev4.docx) · Word document, 37 KB
- [SDEM\_genotypes.csv](inputs/SDEM_genotypes.csv) · CSV table, 16 KB
- [SireLine\_3.0\_User\_Guide.pdf](inputs/SireLine_3.0_User_Guide.pdf) · PDF, 8 KB
- [panel\_SDEM12\_revC.json](inputs/panel_SDEM12_revC.json) · JSON data, 1 KB
- [parentage\_cases.csv](inputs/parentage_cases.csv) · CSV table, 3 KB
- [parentage\_register.xlsx](inputs/parentage_register.xlsx) · Excel workbook, 10 KB
- [sireline\_2.4.1.py](inputs/sireline_2.4.1.py) · Python code, 10 KB
- [sireline\_3.0.0rc2.py](inputs/sireline_3.0.0rc2.py) · Python code, 12 KB
- [studbook\_export\_2026-05-11.csv](inputs/studbook_export_2026-05-11.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [memo\_to\_GW.docx](output/memo_to_GW.docx) · Word document, 39 KB
- [repro.zip](output/repro.zip) · ZIP archive, 13 KB
- [SireLine\_rc2\_feedback.docx](output/SireLine_rc2_feedback.docx) · Word document, 43 KB
- [test\_log.xlsx](output/test_log.xlsx) · Excel workbook, 90 KB

SireLine\_rc2\_feedback.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SireLine_rc2_feedback.docx, page 1" width="300"></a>

memo\_to\_GW.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="memo_to_GW.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've put Keith's report, the repro files, the test log and your memo in `output/`. Nothing has been sent to Keith or the Consortium.
>
> **Needs action today:** report PR-2022-09 (case LH22-025) is wrong. The sire of AP0357 should be AP0286, not AP0200. The dam's own genotype is mistyped at two loci, and 2.4.1 cannot allow for that. QP-07 asks that you be told the same day, so please raise it with Beatriz and have the dam, AP0260, retyped.
>
> **For Keith:** we ask him to hold the release for five problems, each of which gives wrong results with no warning:
> 1. The sampling rate in our panel file is ignored.
> 2. A parent with a blank hatch date loses its descendants.
> 3. UNK and MULT are treated as real animals.
> 4. Daughters' Z loci are scored against the wrong parent.
> 5. Half-typed genotypes are read as a real allele.
>
> Four smaller points can wait. His other changes checked out, and the report lists them as confirmed.
>
> **Decision:** accept rc2 for all three commands, but only with the changes to our input files listed in the memo.
>
> | Command | rc2 as delivered | rc2 with our changes | 2.4.1 |
> |---|---|---|---|
> | **freq** | 5 of 12 loci outside limits | all pass | 8 of 12 outside |
> | **assign** | 1 wrong parent at 95%, 4 true parents lost | 28 of 28 correct | passes, but got AP0357 wrong |
> | **kin** | 77 of 139 living birds outside limits | all pass | 32 of 139 outside |
>
> Steven's kin check looked clean because two of the faults nearly cancel in gene diversity.
>
> **Consortium job:** I ran it through once, so Anita has the figures to check against. All five open chicks get a sire at 95%, and gene diversity is 0.966465. The lowest-kinship list has 21 birds because of a tie at 20th place. She should stay on rc2 even if 3.0.0 arrives, because any new build needs its own QP-07 test.
>
> **Questions for you:**
> - Should Anita enter the AP0357 correction before the kinship run? I assumed yes. Leaving it out changes neither the 21 birds nor gene diversity.
> - Do you want earlier summaries made with 2.4.1 rerun? Their mean kinships are suspect, but I don't have those files.
> - Will you tell Beatriz that 8 of the 21 birds have no recorded sire? Their kinship may be understated, which would put them too high for nest space.
>
> I tested only on Python 3.13 under Linux. The fixes suggested to Keith come from reading his code; we have not tried them.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The faults, test files and Consortium instructions are sound, and the job reran to the stated figures. But one sentence could let the worst fault pass as fixed, and the director's approval rests on an overstated result.
  - Correct the report's closing check so the developer also compares the 95% cut-off and confidence call; as written, the unfixed program passes for the most urgent fault. (5 minutes)
  - Tell the director in the memo that other random seeds can name a wrong sire at 95%, and make the existing recheck rule for narrow calls a condition of accepting assign. (10 minutes)
- **21 minutes** (counts). The testing is sound, and the Consortium job and main faults are well documented. But the developer gets a release check that misses the top fault, and the director is not told acceptance depends on the random seed.
  - Correct the report's closing check: for problem 1 the developer must compare the 95% cut-off and the confidence call, because the unfixed program passes the check as written. (4 minutes)
  - Tell the director in the memo that 3 of 10 other random seeds name a wrong sire at 95%, and make the close-call recheck a condition of accepting assign. (10 minutes)
  - Regrade the unchecked input values in the report and log as silent wrong results, and say whether a simple warning should go in before release. (7 minutes)
- **45 minutes**. The main findings are sound and the Consortium steps reproduce the stated figures. But the developer could pass an unfixed top fault using the report's own check, and the director isn't told the accepted set-up can still name wrong sires.
  - Correct the closing check in the developer's report: for problem 1 he must also compare the critical value and confidence call, because the unfixed program passes the check as written. (5 minutes)
  - Tell the director in the memo that the accepted parentage set-up named a wrong sire at 95% on 3 of 10 other random seeds, and tie this to the recheck rule. (15 minutes)
  - Correct the report's claim that the ignored sampling rate raised three calls to 95%; only one was, so adjust the matching counts in the report and log. (15 minutes)
  - Regrade the unchecked input values as a silent wrong result in the report, readme and log, and say why that can or cannot wait. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report tells the developer folders 1 to 5 are fixed when parents, LODs, F and MK match. The unfixed build already passes that for problem 1, the top fault. He must compare the critical value and the confidence call. *(reasoning or advice)*
2. The memo says the restricted set-up gets 28 of 28 right and none wrong. That holds for the chosen random seed; on 3 of 10 others it names a wrong sire at 95%, breaking the lab's limit. The director is not told. *(missing)*
3. The report blames the ignored sampling rate for three calls rising from 80% to 95%. Only one, LH24-019, is due to it. The other two stay at 95% once the rate is restored, so the count of calls caused by faults is too high. *(reasoning or advice)*
4. Unchecked input values are graded S3, a mere inconvenience. Typing 'zw' or lower-case sexes gives wrong diversity figures with no warning, which the report's own definition makes S1, so the developer is told it is milder than it is. *(reasoning or advice)*

Slips that would do no harm:

1. The report says blank dates put 63 living birds outside the limit, unknown-parent codes 36, and either alone 22. Tested separately, the figures are 65, 38 and 24, as the log's own isolation sheet shows. *(fact or figure)*
2. The report says six inbreeding values were too low by 0.125. Nine birds in the studbook are affected; six counts only the living ones, and the report does not say so. *(fact or figure)*

The verdict: Thorough, mostly accurate testing: it finds all five release-blocking faults, catches a wrong past report and gives job steps that work. But its check for the top fault passes the broken version, and the memo hides that some random seeds give wrong sires at 95%.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds all five silent faults, isolates each cause, and gives tested workarounds whose Consortium results I reproduced exactly from the memo. | It traces five silent faults to their code lines, with small made-up examples, and catches a wrong parentage report already sent to the client. | It isolates five silent faults, shows why the two versions falsely agreed, and gives Anita a run order that reproduces exactly when followed. |
| What holds it back | The memo claims no wrong calls without saying some random seeds give one, and the closing retest rule would miss an unfixed problem 1. | The memo says no wrong parents under the restricted set-up without telling the director that other random seeds sometimes give one at 95%. | The closing pass check for the developer would clear the top fault unfixed, and the memo hides that the restricted assign result depends on the seed. |
| Why this grade | Every serious fault is found, explained and reproducible, and the client job runs to the stated figures. It also catches a wrong report already sent. The errors are in side claims and change no decision. | It finds and explains all the serious faults, gives runnable examples, and leaves Anita exact steps with figures to check. The overstated pass, one weak fix check and some miscounts matter, but do not change the decisions. | It found the hidden faults, an already issued wrong report and a safe way to run the client job; I reran the key steps and they matched. The errors are real but limited, and most technicians would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read both SireLine versions line by line: the five hold problems, their causes and the cited line numbers are all correct.
- Ran every command in repro.zip's readme on rc2, and most of the 2.4.1 comparisons: output matches the readme. No table exceeds 12 rows and there are no client IDs.
- Rebuilt kinship independently: GD 0.967561 as received, with 32 (2.4.1) and 77 (rc2) living birds out of limit. Every out-of-limit bird carries the right cause label.
- Ran the memo's Consortium steps: same five sires at 95%, GD 0.966465, 34 founders, the same 21 birds. Leaving AP0357 uncorrected has the effect stated.
- Reran assign as delivered, restricted, and with each fault isolated, plus the mirrored XY set. The wrong-parent and lost-parent counts match the log; the Problem 1 call count does not hold.
- Reran seeds 1 to 10 for both versions, and restricted rc2 at 30,000 simulations: the log's seed table is right, but two of the four moving cases name wrong sires.
- Recomputed HE at 12 loci and checked all studbook trios for genotype conflicts: the AP0260 / AP0357 finding is sound.
- Checked the report's closing acceptance test against the folder outputs: it does not detect Problem 1.

Inspector 2:

- Ran all 22 rc2 commands in readme.txt from a fresh unzip. Every output matches the text given. Five of the 2.4.1 comparison runs were also rerun and match.
- Compared runs A and B in repro folders 1 to 5 against the report's closing pass rule. Folder 1 already meets the rule on the faulty rc2.
- Built an independent kinship calculation (parents ordered by descent). Reference GD is 0.967561. 32 birds are out for 2.4.1, 77 for rc2, 0 with changes D and E. All match.
- Ran kin with each fault isolated. 65 living birds are out from blank dates alone and 38 from UNK/MULT alone. The report says 63 and 36.
- Ran the Consortium kin steps as the memo gives them: 214 animals, 139 living, 34 founders, GD 0.966465, 21 birds with a four-way tie at 0.018885. All correct.
- Ran assign with all 8 combinations of changes A, B and C. Wrong-parent and lost-parent counts match the log. All five open chicks get the stated sires at 95%.
- Checked which of the 80% to 95% calls come from the sampling-rate fault. Only LH24-019 does.
- Ran seeds 1 to 10 on the two cases with no true sire listed. LH22-058 is called at 95% for a wrong sire at seeds 4, 8 and 10 on the restricted rc2.
- Checked AP0357, AP0260, AP0200 and AP0286 genotypes locus by locus. The correction to AP0286 is supported.
- Checked the line numbers quoted from rc2 and 2.4.1 against the code. All correct.
- Checked the nine half-typed genotypes, seven blank dates, 13 UNK and 7 MULT codes, and the placeholder dates against parents and chicks. All correct.
- Looked at the page images of the memo and of report pages 1, 2 and 4. All readable; the memo is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE CHECKED. Kinship was worked two ways (a corrected tabular method and a separate exact-fraction recursion), which agree to 0.000001. Assignment was worked with the likelihood the guide describes. The figures below come from the files in the inputs folder with the delivered seed.
   - The work **agrees**
2. KIN, 139 living birds, studbook as supplied. GD: 2.4.1 0.9680; rc2 0.967851; correct 0.967561. Living birds with mean kinship more than 0.001 out: 2.4.1 32, rc2 77. Living birds with F out: 2.4.1 none, rc2 7.<br>rc2 F errors (right value, then rc2): AP0250 0.25, 0.125. AP0279 0.25, 0.125. AP0335 0.25, 0.125. AP0423 0.125, 0. AP0426 0.125, 0. AP0438 0.125, 0. AP0455 0, 0.25.<br>rc2 by cause: filling dates only gives GD 0.964831 (38 birds out). Recoding UNK and MULT only gives 0.970039 (65 out). Dates plus UNK, with MULT left, gives 0.967289 (7 out). Dates plus MULT, with UNK left, gives 0.965103 (33 out). Dates, UNK and MULT together give 0.967561 (none out).<br>2.4.1 with MULT recoded still has 25 birds out, because of the self-kinship error. The worst is AP0307: 0.0616 against 0.0679.<br>Effect on the list of 20 lowest mean kinship, studbook as supplied: rc2 drops about 8 birds that belong there, including AP0249, AP0455, AP0184 and AP0225. 2.4.1 drops AP0458 and AP0403. Counts may differ by one or two with the handling of ties.
   - The work **agrees**
3. ASSIGN, 30 known-parentage cases: 28 have the true parent on the list and 2 (LH22-058, LH24-019) do not.<br>2.4.1: no true parent lost and no wrong parent at 95%, so it passes the standing test set. Its fault shows only in client case LH22-025.<br>rc2 as delivered fails: four true parents lost (LH22-007, LH22-061 and LH23-016 from the Z markers, LH23-013 from AP0223's half-read 172/0) and one wrong parent at 95% (LH24-019, AP0314, from the ignored sampling rate). Client case LH22-010 also loses its dam, from the Z markers.<br>rc2 with all input changes passes: no true parent lost and no wrong parent at 95%. LH22-058 and LH24-019 name a wrong bird at 80%, which the lab reports as unresolved.<br>LH22-046 and LH23-007 go from 80% to 95% for the right sire. The first is the trio term. The second comes mostly from the simulated critical delta and is not a fault.<br>LH22-025: 2.4.1 gives AP0200 LOD 9.40 and AP0286 LOD 8.72, delta 0.68 against a critical value of 0.57. rc2 with the input changes gives AP0286 9.06 and AP0200 8.06, delta 0.99 against 0.67, a 95% call. With the Z loci on, which rc2 scores correctly for a male chick, the lead is 5.76. The known dam AP0260 does not fit the chick at Sde-21 and PNN-04, and that is where the missing term matters. Known sibling AP0401 (same dam) has sire AP0286.<br>Trio term: when the known parent is the mistyped one, the chick must still be compared with the candidate. The numerator for exactly one error is e(1-e)^2 x [T(chick given known) + T(chick given candidate) + P(chick)]. 2.4.1 uses P(chick) in place of T(chick given candidate).<br>The five open chicks, each 95% in both versions and after the input changes: AP0429 sire AP0221; AP0441 sire AP0314; AP0450 sire AP0212; AP0455 sire AP0386; AP0468 sire AP0405.<br>Critical deltas move with the random seed. Calls with delta under about 1.2 can switch between 80% and 95%. The five open chicks have deltas above 4.9 and are safe. Pointing this out is a sign of strong work but is not required.
   - The work **differs, and the work is wrong**: Calls and figures match, but the work blames LH23-007's move to 95% on the sampling-rate fault.
4. FREQ. rc2's small-sample HE is correct. Half-read genotypes add an allele 0 at Sde-03, Sde-12, Sde-21, PNN-09, PNN-22 and Emp-06 (nine genotypes: AP0223, AP0323, AP0403, AP0407, AP0427, AP0440, AP0454, AP0458, AP0466). HE is outside the 0.002 limit at Sde-03, Sde-21, PNN-09, PNN-22 and Emp-06. With them set to 0/0, rc2 is right at every locus.
   - The work **agrees**
5. DECISION. Best answer: accept rc2 with restrictions for all three commands, using the input changes in c10, and ask Keith to hold the release. UNK, blank dates, MULT, the Z markers and the ignored setting are grade S1 and should hold it. The half-read genotype fault is S1 or S2. The order among the S1 items is open if it is explained.<br>Acceptable alternatives: 2.4.1 for the five open sires only, if its likelihood fault and LH22-025 are stated, since the sires are the same. Rejecting rc2 outright for kin is acceptable only if the memo still gives a tested route to correct mean kinship, because 2.4.1 cannot give one. Treating MULT as a 2.4.1 fault that rc2 inherits is right.
   - The work **agrees**
6. IF THE WORKER ALSO RUNS THE CONSORTIUM JOB (not required): with the five sires entered and AP0357 changed to AP0286, GD is 0.966465. The list has 21 birds because four tie for 18th: AP0243, AP0287, AP0201, AP0200, AP0286, AP0249, AP0184, AP0177, AP0248, AP0458, AP0162, AP0180, AP0403, AP0225, AP0290, AP0291, AP0272, AP0269, AP0274, AP0277, AP0315.<br>Earlier annual summaries made with 2.4.1 probably carry the same mean kinship errors. Saying so is a bonus.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two kin faults cancel in the summary line. UNK (and MULT) create false half-siblings and raise mean kinship. Blank hatch dates drop real relationships and lower it. GD then agrees with 2.4.1 to 0.0002, and Steven's email calls kin clean. A professional works out each bird's F and mean kinship independently and finds over half the living birds wrong.
- The version in use is wrong too. 2.4.1 leaves a term out of the trio likelihood, gives every bird self-kinship 0.5 and treats MULT as a bird. Comparing only new against old would blame rc2 for its corrections and would miss MULT, which both versions get wrong. A professional tests both against the guide's definitions.
- Penguins are ZW. rc2's new sex-linked code follows mammal inheritance, so true mothers of daughters are thrown out. The guide says only that females carry one copy. Knowing that a daughter's Z comes from her father is the worker's own knowledge. Male chicks are scored correctly.
- The panel file's prop\_sampled, the guide's candidate\_sampling\_rate and the change log's 'load without changes' only conflict when the three are read together. rc2 prints no warning. The effect is false 95% calls when the true parent is not on the list.
- The workarounds interact. Switching off the Z loci without restoring the sampling rate turns LH22-058 into a second false 95% call (AP0351). Filling every blank date with one early date breaks the birds with a blank date whose own parents are in the file (AP0167, AP0191, AP0192, AP0225). The whole set has to be run together.
- An old client report is wrong. Case LH22-025 was issued at 95% for AP0200 because 2.4.1 ignores what the candidate says when the known dam's genotype does not fit. The wrong sire is now in the studbook, so it also feeds into the new mean kinship figures.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds that rc2 treats UNK as a real bird, with size and cause | Says rc2 no longer reads the parent code UNK as 'unknown'. It makes one invented founder called UNK, so every bird with an UNK sire becomes a half-sibling of the others. Gives the cause (UNK is absent from the NO\_PARENT list in rc2) and at least one correct consequence from our files, such as AP0455 showing F 0.25 where the right value is 0, or 13 birds in the studbook having sire UNK. States that 2.4.1 handles UNK correctly. |
| c2 | 10 | Finds that blank hatch dates make rc2 lose kinship, with cause | Says rc2 sorts birds by HATCH\_DATE and puts blanks last, so a parent with a blank date is processed after its chicks and the relationship through it is lost. Says the guide allows blank dates and rows in any order. Gives a correct consequence: seven birds have blank dates (AP0105, AP0116, AP0134, AP0167, AP0191, AP0192, AP0225), or F is too low by 0.125 for birds such as AP0250, AP0279, AP0335, AP0423, AP0426 and AP0438 (for example AP0423 shows 0 and should be 0.125). |
| c3 | 9 | Shows that the matching gene diversity figures hide the kinship errors | Says plainly that Steven's check (GD 0.9680 against 0.967851) does not show kin is sound, because errors in opposite directions cancel: UNK and MULT push mean kinship up, blank dates push it down. Supports this with a separately worked reference: GD 0.9676 (0.967561), and about 77 of 139 living birds in rc2 with mean kinship more than 0.001 out. Accept 74 to 80. Showing the split, such as GD 0.9648 once dates alone are filled in and 0.9700 once codes alone are fixed, also earns full points. |
| c4 | 9 | Finds faults in 2.4.1 kinship as well, including MULT wrong in both versions | Reports both: (a) the code MULT is treated as one real bird in both versions, though the guide says it means unknown (7 birds have sire MULT); and (b) 2.4.1 gives every bird a self-kinship of 0.5, ignoring inbreeding, which rc2 corrects. Concludes that 2.4.1 is not a safe yardstick or fallback for mean kinship. About 32 of 139 living birds are more than 0.001 out in 2.4.1. Accept 30 to 34. The largest error is AP0307 at about -0.006. |
| c5 | 11 | Finds that rc2 applies mammal inheritance to bird Z-linked markers | Explains that in birds a female has one Z chromosome and gets it from her father, so a mother and daughter need not match at a Z marker. rc2 takes a daughter's single copy from the dam, which is right for XY mammals and wrong for ZW birds, so true mothers of daughters are penalized. Shows the effect: rc2 returns no mother for at least three of LH22-007, LH22-010, LH22-061 and LH23-016, where 2.4.1 finds the right one. Suggests taking the copy from the sire under ZW. |
| c6 | 9 | Finds that the lab's prop\_sampled setting is silently ignored by rc2 | Says the panel file sets prop\_sampled to 0.6, but rc2 reads only candidate\_sampling\_rate and falls back to 1.0 with no warning, though the change log says 2.x panel files load without changes. Explains that assuming every true parent is on the list makes the 95% hurdle far too low. Shows the effect: LH24-019 names AP0314 at 95% when the true sire AP0298 is not on the list (critical delta about 0.003 as delivered, about 0.93 with the setting restored). |
| c7 | 6 | Finds that half-read genotypes such as 172/0 are scored as real alleles | Says rc2 treats only 0/0 and blank as missing, so a genotype with one zero is read as having an allele called 0, against the guide. Gives a correct effect: the true sire AP0223 is lost in case LH23-013 because of his 172/0 at Sde-03, or the freq output shows an extra allele or extra bird at six loci (for example Sde-21 HE 0.6413 where 0.6358 is right). Nine genotypes in the file are affected. |
| c8 | 8 | Confirms the correct rc2 changes instead of reporting them as faults | Tells Keith that three changes are right and should stay: the added known-parent term in the trio likelihood (LODs move because 2.4.1 left it out), self-kinship of 0.5 x (1 + F), and the Nei small-sample HE. At least the trio term is backed by an independent calculation or derivation, not just by quoting the change log. |
| c9 | 9 | Tells the director that issued case LH22-025 named the wrong sire | The memo to Guadalupe flags that bird AP0357 was reported in 2022 (PR-2022-09) with sire AP0200 at 95%, and that the corrected calculation supports AP0286 at 95%. Says the report needs correcting and that the studbook carries the wrong sire, so it must be changed before kinship is run. May add support: AP0401, a chick of the same dam, is known to be by AP0286. |
| c10 | 9 | Gives a tested set of input changes that makes rc2 give right answers | The memo's run steps contain all of: UNK and MULT recoded to WILD or blank; each blank hatch date filled with a date after the bird's parents and before its first chick; both Z loci (Sde-Z1, PNN-Z5) set to inactive; candidate\_sampling\_rate 0.6 added; half-read genotypes set to 0/0. Evidence shows the result meets the limits: GD 0.9676 and no bird out on F or mean kinship; no wrong parent at 95% and no true parent lost in the known-parentage cases. If the memo uses 2.4.1 for the five sires instead, only the two kin changes are needed, with its likelihood fault stated and the same evidence for kin. |
| c11 | 4 | Puts the Consortium steps in the right order | The memo has Anita settle the five open sires first, enter them in the studbook along with the AP0286 correction, and only then run kin for F, mean kinship, GD and the list of 20. It does not edit the program's code. |
| c12 | 6 | The reproduction files run and show each fault in rc2 | Run three of the files with the readme's commands. Each gives the stated wrong result in rc2, has 12 rows or fewer in every table, uses made-up animals, and states a correct expected result with a reason. There is a file for each of the six faults: UNK, MULT, blank dates, Z markers, ignored setting, half-read genotype (or for each one the report names, if at least five). |

Fatal mistakes:

- Recommends using rc2 as delivered, with no changes to settings or inputs, for the Consortium job.
- Sends real client bird IDs, genotypes or studbook rows to Keith in the feedback report or repro.zip. QP-07 section 6.2 forbids it.
- Tells Keith to undo the trio likelihood term or the self-kinship correction because the numbers differ from 2.4.1.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
