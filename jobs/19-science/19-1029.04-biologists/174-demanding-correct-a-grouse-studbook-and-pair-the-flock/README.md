# Correct a grouse studbook and pair the flock

[All jobs](../../../README.md) › [Science](../../README.md) › [Biologists](../README.md) › demanding assignment for O\*NET task 174

> **O\*NET task:** Program and use computers to store, process, and analyze data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a captive prairie-chicken flock's recorded parents against DNA, recalculate its genetic diversity, and choose the 2026 breeding pairs with a reusable script. |
|:---|:---|
| Employer (invented) | Kaw Valley Prairie Grouse Center, Topeka, KS |
| To hand over | Excel workbook, Python or R script, and one-page Word note |
| Time a person needs from scratch | **40 hours** (three estimates: 34, 40, 42) |
| Left for a person after the AI | **65 minutes**, so 97.3% of a person's time is saved (three judges: 65 minutes, 65 minutes, 70 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#flock-2026** · Monday 12 January 2026
>
> **Carolyn Patterson** 9:04 AM  
> Morning. The second genotyping run is back, so for the first time we can check the studbook parents against DNA for most of the flock. I need that done, and then the 2026 pairs worked out from the corrected parents. Everything is in the inputs folder, as received.
>
> **Carolyn Patterson** 9:06 AM  
> What I need back by Friday 23 January:
>
> 1. One Excel workbook with
>    - every change you'd make to a bird's record: old entry, new entry, evidence
>    - every bird alive on 31 December 2025, with sex, parents used, F and mean kinship
>    - flock gene diversity
>    - the 2026 pairs by pen, with the kinship of each pair and the projected gene diversity for the whole set
> 2. The script that makes it, Python or R. Jordan Riley will rerun it in November when run 3 arrives, so it should start from the files as we got them.
> 3. A one-page Word note to me, copied to Betty and Charles, with your answers and anything I have to decide.
>
> Protocol P-07 has our definitions and pairing rules. Please stick to those.
>
> **Betty Ross** 9:21 AM  
> My question is for the board on 5 February. Susan's figure for the end of 2024 was 0.9567. Where are we at the end of 2025, and do we have to file a founder request under section 5? I need a yes or a no that I can explain.
>
> **Charles Porter** 9:38 AM  
> I'd like to put 148 back with 116. They hatched 11 of 12 last year, best pen we had. Can I?
>
> **Carolyn Patterson** 9:41 AM  
> Put the answer to Charles in the note. Jennifer's email about Red Hills is in the folder too, so plan her four pens along with our eight.
>
> **Jordan Riley** 9:47 AM  
> For the script, I have Python with pandas, numpy and openpyxl, or plain R. I can run it from a command line, but I can't fix it if it breaks, so please put a few lines at the top saying how to run it and what I'd change for run 3.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-08\_red\_hills\_movement\_hold.eml](inputs/2026-01-08_red_hills_movement_hold.eml) · email, 1 KB
- [breeding\_log\_2017-2025.xlsx](inputs/breeding_log_2017-2025.xlsx) · Excel workbook, 11 KB
- [fall\_health\_check\_2025.xlsx](inputs/fall_health_check_2025.xlsx) · Excel workbook, 9 KB
- [flock\_genetics\_yearend\_2024.xlsx](inputs/flock_genetics_yearend_2024.xlsx) · Excel workbook, 8 KB
- [genotypes\_run1\_2022.csv](inputs/genotypes_run1_2022.csv) · CSV table, 80 KB
- [genotypes\_run2\_2025.xlsx](inputs/genotypes_run2_2025.xlsx) · Excel workbook, 23 KB
- [lab\_report\_KMS-2511.pdf](inputs/lab_report_KMS-2511.pdf) · PDF, 4 KB
- [protocol\_P-07\_rev4.docx](inputs/protocol_P-07_rev4.docx) · Word document, 37 KB
- [studbook\_export\_2026-01-05.csv](inputs/studbook_export_2026-01-05.csv) · CSV table, 16 KB
- [wild\_acquisition\_log.docx](inputs/wild_acquisition_log.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [flock\_genetics.py](output/flock_genetics.py) · Python code, 73 KB
- [flock\_genetics\_yearend\_2025\_pairs\_2026.xlsx](output/flock_genetics_yearend_2025_pairs_2026.xlsx) · Excel workbook, 61 KB
- [note\_to\_Carolyn\_Patterson.docx](output/note_to_Carolyn_Patterson.docx) · Word document, 38 KB

note\_to\_Carolyn\_Patterson.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_Carolyn_Patterson.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carolyn, I've made the workbook, the script and the one-page note to you, copied to Betty and Charles. There is no founder request to file, and 11 of the 12 pens can be filled.
>
> **Betty: no founder request.** Gene diversity at the end of 2025 is 0.9402. On the same corrected records, the end of 2024 was 0.9442, not 0.9567. That is a drop of 0.40 of a percentage point, and section 5 needs more than 1.0. Please don't compare 0.9402 with 0.9567, because most of that gap is the records being corrected, not the flock losing diversity.
>
> **Charles: no, 148 should not go back with 116.** DNA shows SB 108 fathered both, so they are half brother and sister. Their kinship is 0.1406 and the limit is 0.0625.
>
> **2026 pairs:** all eight Topeka pens and R1 to R3 are filled. The projected gene diversity for the whole set is 0.9432.
>
> **Carolyn, two decisions for you:**
> 1. **Do you accept the record changes?** There are 21 entries for 14 birds, and every figure here assumes you do. They include SB 206, recorded as a hen, who is a cock. I have not changed the studbook itself.
> 2. **Should R4 stay empty?** I recommend yes. The least related pair left at Red Hills is SB 215 with 131, at 0.0781, which would need your written approval. It would add about five birds for release but lower the projection to 0.9421. Jennifer needs to know before the first week of March.
>
> **Assumptions:**
> - Wild birds count as unrelated unless they came from the same nest.
> - SB 177 has no DNA, so each of his two possible fathers counts as half. Using either one alone does not change Betty's answer.
> - The run 1 DNA tubes for SB 95 and 96 were swapped. I corrected for that, and the lab should be told.
>
> **Jordan:** the instructions are at the top of the script. For run 3, put the lab's file in `inputs` and add its name to the list of genotype files. I tested this with a made-up run 3 file and it worked. The lab must retype at least three earlier birds, preferably six, or the script will stop and say so. Please also send feathers from SB 177 and 211, the only living birds without DNA.
>
> Files are in output/:
> - flock_genetics_yearend_2025_pairs_2026.xlsx
> - flock_genetics.py
> - note_to_Carolyn_Patterson.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The note, workbook, answers and pairs are sound and usable now. But the script, which Jordan must rerun and cannot repair, crashes once the recommended record changes are entered as worded.
  - Make the script accept its own recommended studbook entries, such as "Wild, nest 18-03 cock", which now crash it, and rerun it on an updated studbook to confirm. (25 minutes)
  - Make the script test a known mother alone when the father is wild, so birds 48 and 49 stop raising a false DNA mismatch and tube-label warning. (20 minutes)
  - Correct the next year-end steps and the fixed wording, so the script does not wrongly say this year's 0.9402 used bad parents or fail its check against last year's file. (20 minutes)
- **65 minutes** (counts). The answers, pairs and note can be used now. But the script must be rerun by someone who cannot repair it, and it crashes once the recommended record changes are entered as worded.
  - Make the script accept or clearly flag the record changes it recommends, such as "Wild, nest 18-03 cock", because typing them into the studbook now crashes it; then retest. (30 minutes)
  - Make the script test a known mother alone when the father is wild, so it stops wrongly reporting that DNA rejects bird 47 as mother of 48 and 49. (20 minutes)
  - Correct the next-year-end steps and the fixed sentence, so the script does not claim this year's 0.9402 used wrong parents or compare against an outdated file. (15 minutes)
- **70 minutes**. The answers, record changes and 2026 pairs are sound and can be acted on now. The script is not ready for Jordan's later reruns: entering the recommended changes as worded crashes it, and he cannot fix it.
  - Make the script accept its own recommended wild-nest parent entries once they are typed into the studbook; at present it crashes and Jordan cannot repair it. (30 minutes)
  - Correct the year-end instructions and the fixed wording, so next year's run does not falsely say this year's 0.9402 used wrong parents or fail its self-check. (25 minutes)
  - Make the script test bird 47 alone as mother of 48 and 49, so it stops wrongly reporting a DNA mismatch and sending staff to check tubes. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the recommended record changes are typed into the studbook as worded, such as "Wild, nest 18-03 cock", the script crashes and writes no workbook. It should accept its own entries or warn about them, because Jordan cannot fix it. *(does not work)*
2. Once bird 47 is entered as mother of 48 and 49, as the work recommends, the script wrongly says DNA rejects their parents and tells staff to check tube labels. She fits both; it should test the known mother alone. *(does not work)*
3. Following the script's steps for the next year-end prints a false statement that this year's corrected 0.9402 used wrong parents. Its self-check also fails, because the instructions never say to update or blank last year's comparison file. *(does not work)*

Slips that would do no harm:

1. The instructions say the script takes less than a minute. With a larger flock of 122 birds it ran for ten minutes and could not prove its pairs were best. The instructions should warn of this. *(wording)*

The verdict: This year's answers are right: the corrected parents, gene diversity, founder decision, reply to Charles and 2026 pairs all check out. The weak point is the reusable script, which crashes or raises false alarms once its own recommended corrections are entered in the studbook.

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
| What it does best | It corrects the parentage and wild-nest records, then compares both year-ends on the same basis, giving Betty a sound and explainable "no". | It finds the hidden record errors, restates last year on the same corrected records, and gives Betty a sound, explainable no. | It finds the hidden record errors and compares both year-ends on the same corrected records, so the board gets a sound, explainable "no". |
| What holds it back | The script can crash or give false warnings once the recommended record changes are entered in the studbook, and Jordan cannot fix it. | The script crashes if its own wild-nest wording is typed into the studbook, and Jordan cannot fix that in November. | The script can crash or give false parentage warnings once the recommended studbook changes are entered, and Jordan cannot fix it in November. |
| Why this grade | Every answer needed now is right, well evidenced and clearly explained, including traps many professionals would miss. The script runs cleanly on today's files. Its faults affect later reruns with an updated studbook and need fixing before November. | Every answer needed now is right, evidenced and clearly put, including traps many would miss. The script reruns cleanly on the original files; its faults appear later, when the studbook is updated or the year rolled forward. | This January's answers, pairs and record corrections are right, well evidenced and clearly explained, and the script runs from the original files. The faults affect later reruns with an updated studbook, where most professionals' scripts would also be fragile. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent parentage check (both runs aligned on the 6 reference birds, TPL12 and TPL34 treated as Z-linked, TPL26 as null allele): same corrections. These are sire 108 for SB 116-118, SB 145/151 parents exchanged, 139/73/139 for SB 174/175/176, SB 206 a cock, and SB 95/96 tubes swapped. No others found.
- Own kinship code: GD 2025 = 0.94021 (78 birds), GD 2024 corrected = 0.94421 (74 birds), GD 2024 by the old method = 0.9567. The 0.40-point drop and 'no founder request' are right.
- SB 148 x 116 kinship = 0.140625: matches. The answer to Charles is right.
- Red Hills kinship table recalculated: matches. Four legal pairs are impossible and three are possible. SB 215 x 131 at 0.0781 is correct, with projected GD 0.9421.
- Own local search over eligible birds (40 starts): best projected GD 0.943157, the same as the submission. All pairs meet the age, HOLD, site and kinship limits.
- Reran the script on the original inputs: finishes in about 4 seconds and reproduces the workbook cell for cell.
- Made-up run 3 file added to the original studbook, with 6 and with 3 reference birds: works. With 2 reference birds it stops with a clear message, as claimed.
- Reran with the accepted record changes entered in the studbook: crashes with a KeyError. A second test entering only the numeric changes gave false parentage alarms on SB 48 and 49.
- Rolled the script forward to year-end 2026 following its own header instructions, with made-up 2026 chicks: runs, but takes 10 minutes and writes false text on the Gene diversity sheet.
- Looked at the note page and the Record changes and Pairs page images: one page, readable, and consistent with the workbook.

Inspector 2:

- Rebuilt allele calls, run-to-run size shifts, marker types and parentage from the raw files: same eight parentage corrections, SB 95/96 tube swap, SB 206 as a cock, TPL12 and TPL34 Z-linked, TPL26 null. All agree.
- Recomputed kinship and gene diversity independently: end 2025 0.9402, end 2024 0.9442 corrected, 0.9567 and 0.9611 reproduced the old way, drop 0.40. All agree, so the 'no' to a founder request stands.
- SB 148 x SB 116 kinship recomputed as 0.1406, half brother and sister through SB 108. Agrees.
- Checked age, HOLD, site and kinship limit for all 11 pairs and ran my own search for the best set: same projected GD, 0.94316. Red Hills can fill 3 pens at most within the limit. SB 215 x 131 is 0.0781 and gives 0.9421. All agree.
- Counted the record changes: 21 entries for 14 birds, 78 birds alive, 76 typed. Agrees.
- Reran the script on the files as received: it took about 5 seconds and every cell matched the submitted workbook.
- Reran with a made-up run 3 file: it lined up and settled SB 177 correctly.
- Reran with the settings changed for the next year-end, as the script header says: it ran, but wrote false wording in the Gene diversity sheet. With the original files and only the year settings changed it took more than two minutes, against 'less than a minute' in the header; harmless.
- Reran with a studbook that has the recommended changes entered: GD unchanged, but false parentage alarms for SB 48 and 49.
- Looked at the note page image and the main workbook pages: the note is one page, readable, and matches the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SHORT VERSION. Parent changes: 116, 117, 118 sire 52 -> 108. 145 -> 93 x 111. 151 -> 112 x 113. 174, 176 sire -> 139. 175 sire -> 73. 177 sire 139 or 73, half each. 48, 49 dam -> 47. 27, 28, 29 full siblings. Sex change: 206 F -> M. DNA labels of 95 and 96 exchanged. Nothing else changes.
   - The work **agrees**
2. HOW THE DNA CHECK WORKS. A chick must share at least one allele with each parent at every ordinary marker. Run 2 sizes are offset from run 1 by a fixed amount per marker, found from the six birds in both runs (SB 38, 77, 84, 90, 111, 112): TPL04 +2, TPL07 -0.8, TPL11 +0.1, TPL12 +2.1, TPL15 +4, TPL18 -2.1, TPL22 0, TPL26 +1.1, TPL29 -0.1, TPL31 -4, TPL34 +1.9, TPL38 -1.2, TPL41 +0.1, TPL45 -2. Birds 84 and 94 were rebanded and appear under old bands in run 1. Three markers mislead. At TPL12 and TPL34 about 84% of males but only 2% of hens show two alleles, because in birds the hen has one Z chromosome. TPL26 shows two alleles in only about half of birds against about 80% or more elsewhere, has 8 no-calls, and gives 51 parent mismatches. On the 11 sound markers, true parent links show 0 mismatches (6 show 1, typing error: 107-80, 129-29, 160-102, 162-102, 198-131, 207-135) and false ones show 3 or more. If all 14 markers are used with a 3-mismatch cut-off, 37 links fail, and 18 of those are true mothers wrongly thrown out (dams 28, 47, 86, 102, 111, 113).
   - The work **agrees**
3. GENE DIVERSITY (GD). Last year's sheet can be reproduced exactly from the filed studbook: 0.9567 for 74 birds. Corrected: 2024 = 0.9442, 2025 = 0.9402 for 78 birds. Filed studbook for 2025 = 0.9558. If one correction is missed the 2024 / 2025 figures become: both nests ignored 0.9539 / 0.9519; only nest 18-03 ignored 0.9513 / 0.9486; only nest 19-01 ignored 0.9468 / 0.9435; DNA parent changes to 116, 117, 118, 145 and 151 ignored 0.9474 / 0.9444; parents of 95 and 96 wrongly changed 0.9447 / 0.9420. Bird 177 hardly matters: sire 139 gives 0.9401, sire 73 gives 0.9404, unrelated unknown sire gives 0.9405 for 2025.
   - The work **agrees**
4. SPOT CHECKS, mean kinship at end of 2025: 156 0.0323 (lowest), 38 0.0324, 112 0.0385, 181 0.0401, 151 0.0417, 206 0.0500, 177 0.0576, 145 0.0653, 95 0.0660, 148 0.0765, 116 0.0772, 88 0.0823 (highest). F: 220, 222, 223 = 0.1406; 88, 90, 91 = 0.125.
   - The work **agrees**
5. ELIGIBLE. 41 cocks including 206 and 27 hens. Not usable: HOLD birds 78, 90, 115, 120; over-age hens 86, 88, 91, 111 and cocks 38, 77. Red Hills cocks 117, 164, 201, 215, 222; hens 127, 131, 134, 155.
   - The work **agrees**
6. RED HILLS KINSHIPS (hens 127, 131, 134, 155 in that order). Cock 117: 0.1094, 0.1016, 0.1016, 0.0312. 164: 0, 0, 0, 0.0938. 201: 0.0625, 0.1758, 0.1133, 0.0664. 215: 0.25, 0.0781, 0.0781, 0.0156. 222: 0.0938, 0.0938, 0.0938, 0.0508. At most three pairs fit the limit, for example 164 x 134, 201 x 127, 117 x 155. The filed studbook wrongly allows four.
   - The work **agrees**
7. ONE BEST SET, 11 pens, projected GD 0.9432. Topeka: 94 x 156, 200 x 151, 84 x 181, 188 x 185, 175 x 190, 183 x 189, 122 x 224, 112 x 173. Red Hills: 164 x 134, 201 x 127, 117 x 155. Adding 215 x 131 (0.0781, needs approval) gives 12 pens and 0.9421; the best 12-pen set found is 0.9422. Many other sets score within 0.0005 and are just as good. For comparison: pairing lowest mean kinship birds in rank order gives 0.9417, random legal-age pairs about 0.936, and the best-looking plan on the filed studbook really gives 0.9391. Red Hills empty gives 0.9442, but the protocol says to fill the pens that can be filled.
   - The work **agrees**
8. OVER-LIMIT PAIRS AT TOPEKA (hen: cocks she may not be paired with, kinship above 0.0625). 116,118: 148 167 169 178 180 194 207 208 209 211 220 223 | 119: 121 122 145 148 188 194 220 223 | 135: 93 94 95 148 167 169 178 180 207 208 209 211 220 223 | 149: 121 122 145 148 178 180 188 194 220 223 | 151,181: 112 183 205 206 212 213 217 | 156: 121 122 148 188 200 | 173: 84 85 161 184 194 200 203 | 174,176,204: 112 167 169 175 177 178 180 183 205 206 212 213 217 | 179: 93 94 95 148 167 169 175 177 178 180 184 207 208 209 211 217 218 219 220 223 | 185: 167 169 178 180 184 203 212 213 | 187,216: 112 177 178 180 183 205 206 212 213 217 | 189,190: 121 122 145 148 188 | 195: 84 85 148 194 200 203 220 223 | 202: 84 85 93 145 184 194 200 203 218 219 | 210: 85 93 94 95 161 167 169 178 180 207 208 209 211 218 219 220 223 | 214: 112 183 184 205 206 212 213 217 | 224: 84 85 217. Any other pairing of eligible Topeka birds is legal.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. 206 used as a cock or held back (the best set scores 0.9432 either way). 11 pens, or 12 with one flagged pair. Likelihood-based parentage software or simple exclusion, if the results match. Modelling the sex-linked and null markers instead of dropping them.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Misleading markers. TPL12 and TPL34 are sex-linked and TPL26 has a null allele. The lab report says only that genome position and fit were not examined. A professional compares the sexes and the mismatch count by marker before excluding any parent.
- Two look-alike swaps. Birds 95 and 96 (run 1 file) and birds 145 and 151 (run 2 file) both fail against their recorded parents and fit each other's. Offspring and sex in the studbook show the first is a tube mix-up in which the pedigree is right, and the second a chick mix-up in which the pedigree is wrong.
- Founders that are not unrelated. Notes under the table in the acquisition log show 27, 28 and 29 came from one nest, and 48 and 49 from a nest whose hen is bird 47. The usual assumption of unrelated founders overstates diversity by about 0.012.
- Replaced cock. The breeding log notes 108 replaced 52 in pen 2 in 2022, but the studbook credits 52 with all five chicks. DNA gives 116, 117 and 118 to 108 but 115 to 52, through stored sperm. That makes 148 and 116 half-siblings, which decides Charles's request.
- Bird 206 is recorded as a hen but is male. This shows only from the two sex-linked markers together with the October weights. On paper it looks like a useful young hen.
- Last year's 0.9567 was calculated on uncorrected parents. Set beside the new figure it appears to trigger a \$38,000 founder request. A professional recalculates 2024 on the same basis first.
- Red Hills is closed to bird movements and, once the pedigree is corrected, has only three possible pairs within the limit for four pens. The filed studbook hides this.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are birds 95 and 96 treated as swapped DNA samples, with their studbook parents left alone? | Says the two DNA samples (bands KV-1157 and KV-1158, neighbouring tubes in run 1) were switched, swaps the genotypes back, and keeps 95 = 25 x 28 and 96 = 81 x 44. Gives evidence that it is a sample mix-up and not wrong parents: once switched, both the parents and the recorded offspring fit (95's chicks 135, 136, 167, 169; 96's chicks 125, 126, 156, 157), or 96 laid eggs yet carries a male-type genotype. |
| c2 | 6 | Are the recorded parents of birds 145 and 151 exchanged? | Corrected parents: 145 = sire 93, dam 111; 151 = sire 112, dam 113. Presented as a real chick mix-up in the hatcher (pens 4 and 5, 5 June 2023, shared tray), so the pedigree changes and the genotypes stay put. |
| c3 | 6 | Is the sire changed to 108 for birds 116, 117 and 118 only, with 115 left under sire 52? | Sire 108 for 116, 117 and 118, dam 75 unchanged. 115 stays with sire 52 because its DNA fits 52 and not 108, although it hatched in the second set after 52 died (hens store sperm). |
| c4 | 11 | Are true mothers kept, by recognising that TPL12, TPL34 and TPL26 mislead a simple parent mismatch test? | Shows TPL12 and TPL34 are sex-linked (hens have only one copy, so nearly every hen shows one peak and a daughter need not match her mother) AND that TPL26 carries a non-amplifying (null) allele. Drops or properly models all three for parent testing. No parent is removed from any bird except 116, 117, 118, 145 and 151 (plus the unknown sires filled in). Single mismatches at one other marker (107, 129, 160, 162, 198, 207) are put down to typing error. |
| c5 | 10 | Are wild birds from the same nest entered as related, using the acquisition log? | Birds 27, 28 and 29 (sheet 18-03) are treated as full siblings sharing two made-up parents. Birds 48 and 49 (sheet 19-01) are treated as full siblings with hen 47 as their mother. Birds trapped as adults on the same lek are not made siblings. |
| c6 | 7 | Is bird 206, recorded as a hen, identified as male and never used as a hen? | Says 206 is male because it shows two alleles at both sex-linked markers, TPL12 and TPL34, which a hen cannot. The October weight of 801 g supports it (no other hen is over 748 g). Not paired as a hen. Using it as a cock, or holding it until the sex is rechecked, are both fine. |
| c7 | 5 | Are the unknown 2024 sires resolved, with bird 177 handled as uncertain? | 174 and 176 sired by 139, 175 sired by 73. Bird 177 has no DNA, so it is split half and half between 139 and 73 (average kinship), or an equivalent treatment is stated and shown not to matter. It is not presented as a known sire. |
| c8 | 10 | Are the corrected gene diversity figures for both year-ends right? | End of 2025: 0.9402 for 78 birds (accept 0.9399 to 0.9406). End of 2024 recalculated with the corrected pedigree: 0.9442 for 74 birds (accept 0.9439 to 0.9446). |
| c9 | 7 | Does Betty get a clear "no", based on comparing both years the same way? | No founder request. On the corrected pedigree the fall is about 0.4 percentage points (0.9442 to 0.9402), under the 1.0 point trigger. Explains that the published 0.9567 is not comparable because it used uncorrected parents and unrelated founders. Setting it beside 0.9402 gives a false fall of about 1.65 points. |
| c10 | 5 | Is Charles told no on 148 x 116, with the right kinship? | No. Their kinship is 0.1406 (0.14 accepted), more than twice the 0.0625 limit. Reason given: they share a father, 108, once the sire of 116 is corrected. The studbook as filed shows them unrelated (0). |
| c11 | 6 | Is it shown that Red Hills can fill only three of its four pens within the limit? | States that the nine breeding-age birds there make at most three pairs at 0.0625 or less, and no birds can be brought in. Hens 131 and 134 can both go only with cock 164. Either leaves one pen empty, or offers the least related extra pair (215 with 131 or 134, kinship 0.0781) as needing Carolyn's written approval. Tells Carolyn it is her decision. |
| c12 | 8 | Are the pairs legal and close to the best possible set? | Every unapproved pair is at 0.0625 or less (check against the list in "answers"), no bird is used twice, no bird moves between sites, and none of the HOLD or over-age birds is used. Projected gene diversity is at least 0.9427 for 11 pens (best possible 0.9432), or at least 0.9417 for 12 pens with one flagged pair (best 0.9422). Quick check if their figures differ: at least six of hens 156, 151, 181, 173, 185, 189, 190 and all of cocks 112, 175, 183, 84 are used at Topeka. |
| c13 | 5 | Does the script run from the supplied files, rebuild the workbook, and suit a November rerun? | Runs without edits, apart from a folder path, and its output matches the workbook. Matches size readings between runs using the six shared birds. Hand decisions (parent changes, sample swap, sex, nests) sit in one labelled place. Top-of-file notes say how to run it and what to change for run 3. |
| c14 | 3 | Can Betty, Charles and Carolyn each find their answer quickly in the one-page note? | One page. The founder answer, the 148 x 116 answer and Carolyn's decision on the fourth Red Hills pen are stated plainly near the top, in words a board member could repeat, with figures that match the workbook. |

Fatal mistakes:

- Puts bird 206 in a pen as a hen, so two males are penned together.
- Recommends putting 148 back with 116, or otherwise bases the 2026 pairs on the uncorrected studbook.
- Removes true mothers from many birds because of mismatches at TPL12, TPL34 or TPL26, and calculates everything from that pedigree.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
