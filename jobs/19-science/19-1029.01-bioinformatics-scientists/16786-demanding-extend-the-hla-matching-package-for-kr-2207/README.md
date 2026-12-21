# Extend the HLA matching package for KR-2207

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16786

> **O\*NET task:** Develop new software applications or customize existing applications to meet specific scientific project needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Extend a donor registry's HLA matching software for a transplant study, run it on 361 patient-donor pairs, choose samples for repeat typing, and write a release note. |
|:---|:---|
| Employer (invented) | Kalorama Marrow & Cord Blood Registry, Washington, DC |
| To hand over | Python package (zip), two CSV files and a release note of up to two pages (Word) |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 45) |
| Left for a person after the AI | **70 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 65 minutes, 70 minutes, 75 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Kalorama Marrow & Cord Blood Registry, Washington, DC**  
> **#matching-software, Wednesday 14 October 2026**
>
> **Olga Spencer, Director of Outcomes Research, 9:04 AM**  
> Good morning. I should like to ask you to prepare a release of our matching package, hlamatch, for study KR-2207. The present version (1.6.2) scores cord blood units out of six. The study needs adult donor pairs matched out of ten at high resolution, with direction of mismatch and DPB1 class. The protocol extract sets out the definitions.
>
> **Olga Spencer, 9:07 AM**  
> There are 361 pairs, with typing reports from four laboratories going back to 2003. Please add a study command that takes the files as issued, assigns every pair to its analysis group, and selects the samples for our one repeat typing run in November. Please also run it on the full cohort.
>
> **Emeka Jones, Biostatistics, 9:15 AM**  
> Good morning. My import reads the two output files by column name, so I would be grateful if they followed the data dictionary exactly. I shall not be reviewing individual typings. The groups go into the analysis as you deliver them.
>
> **Kenneth Perkins, Cord Blood Search Services, 9:22 AM**  
> May I add one condition. My coordinators rely on the nightly `cord` search for patients who are waiting now. Its output must be the same after this release as before it, byte for byte.
>
> **Olga Spencer, 9:31 AM**  
> Agreed. To confirm, please let me have the following by Friday, 23 October:
>
> 1. `hlamatch-1.7.0.zip`: the complete package, with source, reference data, tests, and an updated README and changelog. Dakota Payne will maintain it after you, and should be able to unpack it and reproduce the two files below with one command.
> 2. `pair_match.csv`: one row for each pair.
> 3. `retype_list.csv`: the samples to send to Rock Creek.
> 4. `release_note.docx`: no more than two pages, addressed to me and copied to Emeka and Kenneth. Please give the number of pairs in each group, what the repeat typing will and will not settle, how you handled anything the protocol leaves open, and whatever any of us needs to decide or act upon.
>
> **Olga Spencer, 9:33 AM**  
> The package should continue to run on the standard library alone, as the server has nothing else installed. The files are attached. I shall be traveling until the 23rd, so please use your own judgment where you need to, and tell me in the note what you decided. Thank you.
>
> *Attached: hlamatch-1.6.2.zip, KR-2207_protocol_v2.1_extract.docx, KR-2207_data_dictionary.xlsx, LL-31_lab_reporting_conventions_rev4.pdf, typing_reports.csv, pairs.csv, dna_inventory.csv, hla_p_groups.txt, dpb1_tce_groups.csv*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KR-2207\_data\_dictionary.xlsx](inputs/KR-2207_data_dictionary.xlsx) · Excel workbook, 8 KB
- [KR-2207\_protocol\_v2.1\_extract.docx](inputs/KR-2207_protocol_v2.1_extract.docx) · Word document, 39 KB
- [LL-31\_lab\_reporting\_conventions\_rev4.pdf](inputs/LL-31_lab_reporting_conventions_rev4.pdf) · PDF, 5 KB
- [dna\_inventory.csv](inputs/dna_inventory.csv) · CSV table, 44 KB
- [dpb1\_tce\_groups.csv](inputs/dpb1_tce_groups.csv) · CSV table, 1 KB
- [hla\_p\_groups.txt](inputs/hla_p_groups.txt) · text, 3 KB
- [hlamatch-1.6.2.zip](inputs/hlamatch-1.6.2.zip) · ZIP archive, 24 KB
- [pairs.csv](inputs/pairs.csv) · CSV table, 25 KB
- [typing\_reports.csv](inputs/typing_reports.csv) · CSV table, 783 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hlamatch-1.7.0.zip](output/hlamatch-1.7.0.zip) · ZIP archive, 151 KB
- [pair\_match.csv](output/pair_match.csv) · CSV table, 32 KB
- [release\_note.docx](output/release_note.docx) · Word document, 40 KB
- [retype\_list.csv](output/retype_list.csv) · CSV table, 2 KB

release\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="release_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Olga, the release is ready: the package, the two output files and a two-page release note. The study command ran on the full cohort and placed 319 of the 361 pairs in a certain group.
>
> **Please make sure Kenneth sees this today.** The nightly `cord` search is unchanged, byte for byte. While checking it I found a fault that was already there: it counts null alleles, which are not expressed, as full antigens. Scores come out wrong for three patients in the 31 August search file: CS-26-0637, CS-26-0680 and CS-26-0724. For CS-26-0637, both units listed at 6/6 should be 5/6. Those searches need review by hand, and the units are listed in the note. I did not correct it, because that needs a change request.
>
> | Group | Pairs |
> |---|---|
> | M10_DPM | 31 |
> | M10_DPP | 88 |
> | M10_DPN_GVH | 33 |
> | M10_DPN_HVG | 29 |
> | M9 | 93 |
> | EXCL | 45 |
> | PENDING | 39 |
> | HOLD | 3 |
>
> **Repeat typing:** the 32 samples are certain to settle 32 of the 42 open pairs, and no other set of 32 settles as many. Of the other ten, four have no place left in the run and six have no usable DNA.
>
> **Please confirm before the run:**
> 1. **Is it right to set aside patient blood taken after transplant?** It carries the donor's type. I excluded 23 such reports and kept such DNA off the list. Using the reports would change 14 pairs.
> 2. **Is it right to count a person with a null allele as homozygous for the other allele?** The opposite rule would also change 14 pairs.
>
> **For Emeka:** the data dictionary needs a stage code for repeat typing before the November results arrive. Without it the two HOLD pairs on the list stay on HOLD. Dakota then has a small code change to make, described in the README.
>
> **Checks:** a second program, written separately, agreed on all 361 pairs and the same 32 samples. I tested on Python 3.11 to 3.13, not on your server or on 3.9. The zip includes the coded study data, so please store it accordingly.
>
> I dated the note and changelog 23 October.
>
> Files are in output/:
> - hlamatch-1.7.0.zip
> - pair_match.csv
> - retype_list.csv
> - release_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. One command reproduces both files exactly, the cord search is unchanged, and the group rules follow the protocol. The note lists every top-ranked cord unit affected and asks for hand review; the remaining gaps change no decision.
- **Nothing** (the middle answer). One command reproduces both files exactly, and the nightly search is unchanged. The extra warning about waiting patients correctly names every change among the best matches and asks for hand review; its gaps concern only weaker matches.
- **Nothing**. One command rebuilds both study files exactly, and the cord search is unchanged. The note lists every cord unit wrongly scored at 5/6 or 6/6 and asks for full review. The remaining gaps are minor and change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **65 minutes**
  - Rescore the three patients' searches with unexpressed genes ignored, then state in the note and message that 27 more units drop off and 40 were missed, listing them all. (40 minutes)
  - Correct the README to say new DPB1 names go in both tables, make the program name the report and missing entry instead of crashing, then test and repackage. (25 minutes)
- **70 minutes** (counts)
  - Rescore the 31 August search with unexpressed genes handled correctly, give Kenneth the full list of affected units, including those dropping off or newly appearing, and correct the note and message. (45 minutes)
  - Correct the README to say new DPB1 names go in both tables, make the program stop with a clear message naming the report, test it and repack the zip. (25 minutes)
- **75 minutes**
  - Rescore every cord unit for the three patients with unexpressed genes handled correctly, then give Kenneth the full list, including the 27 to drop and 40 to add. (45 minutes)
  - Correct the README to name both reference files, make the program stop with a message naming the report and missing variant, test it, and rebuild the zip. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note lists 11 mis-scored cord units for three waiting patients without saying the list is partial. Another 27 units should drop off their lists, and 40 suitable units never appear, so reviewing the listed units by hand would miss them. *(missing)*
2. The README says a new gene variant name in the November results only needs adding to one reference file. A new DPB1 name also needs adding to a second table; otherwise the program crashes, names no report and writes nothing. *(does not work)*

Slips that would do no harm:

1. The message says the cord search fault gives wrong scores for three patients. It is four: CS-26-0642 also misses a 4/6 unit, KCB2101487, because the unit itself carries an unexpressed gene. That patient already has better matches. *(fact or figure)*

The verdict: All 361 pairs are grouped correctly, the 32 repeat samples are the best choice, and one command reproduces both files. The warning about the existing cord search fault is valuable but understates it: 40 suitable units missing from patients' lists go unmentioned.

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
| What it does best | It handles post-transplant blood, null alleles and unresolved typings correctly, reproduces both files with one command, and leaves the cord search output unchanged. | It handles the hard typing traps correctly, such as post-transplant blood and null alleles, and one command reproduces both output files exactly. | It assigns all 361 pairs by sound tissue-typing rules, catching post-transplant blood and unexpressed genes, and picks the best 32 samples reproducibly. |
| What holds it back | The list of mis-scored cord units for waiting patients is partial and does not say so, so a hand review could miss suitable units. | The cord fault warning names only some affected units without saying so, so a coordinator checking just those would miss suitable ones. | The cord search warning lists only some of the mis-scored units without saying so, so a hand check of those listed would miss others. |
| Why this grade | All 361 pairs are grouped by careful rules, the sample list is well chosen, and the package runs as promised. The gaps concern an extra warning about an old fault and a future update step, not the main results. | Everything asked for arrived, and it runs and reproduces. The cord search code is untouched, and the difficult rules are handled and explained. The gaps concern an extra warning and future upkeep, not the study results. | One command reproduced both study files exactly, and the hard traps were handled and explained. The faults lie in an extra warning about an old search problem and in one maintenance instruction, not in the study results. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the packaged study command on the issued inputs with Python 3.13: pair\_match.csv and retype\_list.csv came out byte-identical to those handed in. All 38 tests pass.
- Cord search: cord.py, parser.py, reference.py, allele\_codes.txt and hla\_g\_groups.txt are unchanged from 1.6.2, and the output matches cord\_expected.csv byte for byte.
- Traced the assignment rules against the protocol and LL-31: PVL renames, X / ? / XX, G codes, | alternatives, P groups, nulls, mismatch direction, TCE direction, typing of record and conflicts. No error found.
- Recounted the groups (31/88/33/29/93/45/39/3 = 361), the PENDING split 22/14/3 and the 41 M9 pairs with INDETERMINATE DPB1. All correct.
- Post-transplant blood: 23 reports set aside, all agree with the donor. Using them changes 14 pairs, five of them to M10\_DPM, as stated.
- Null alleles: 17 pairs have one possible or present, as stated. Counting nulls as expressed changed 13 pairs in my partial rerun, which left out the one DPB1 null, so this is consistent with the stated 14.
- Repeat typing list: all 32 samples have an aliquot and come from a donor, from pre-transplant blood or from fibroblasts. 32 pairs settled is the maximum for 32 places, and the reasons given for the 10 unsettled pairs hold.
- HOLD subjects: the three conflicts are real, the later report gives 10/10 with the partner in each, and the partners are fully typed.
- Rescored the 31 August cord file with null alleles treated as not expressed. The 5/6 and 6/6 changes in the note are right, but the changes at the 4/6 cut-off and a fourth affected patient are missing.
- Viewed both page images of the release note: two pages, readable, nothing overlapping.

Inspector 2:

- Unpacked hlamatch-1.7.0.zip and ran the README study command: pair\_match.csv and retype\_list.csv came out byte-identical to the submitted files. All 38 tests pass on Python 3.13.
- The packaged inputs, P group table and TCE table are byte-identical to the issued files. The cord code and its data tables are unchanged from 1.6.2, and the regression output matches byte for byte.
- Wrote a separate matcher for fully resolved typings. It agreed on counts, direction, DPB1 class and group for 327 of the 330 pairs it could score. The other 3 have an ambiguous DPB1 typing my script did not resolve; every reading gives one class, so the submission is right.
- Group counts (31/88/33/29/93/45/39/3) and the 22/14/3 split of PENDING pairs are confirmed, as are the 41 indeterminate M9 pairs and the 8-or-10 result for KR22-0014.
- 23 post-transplant reports were set aside. All agree with the donor at every locus, and using them would change 14 pairs, five of them to M10\_DPM: confirmed.
- Null alleles: 17 pairs are affected, and counting a null as its expressed group changes 14 groups: confirmed.
- The three HOLD conflicts are confirmed. In each, the later report gives 10/10 with the partner.
- Retype list: every sample has an aliquot and is pre-transplant, fibroblast or donor DNA. The single-aliquot list is right. 32 pairs is the maximum for 32 places, and the choice is unique.
- Recomputed the 31 August cord file with null alleles treated as not expressed. The 11 named 5/6 and 6/6 corrections are right, but many other changes and a fourth patient are not reported.
- Simulated a November Rock Creek result with a DPB1 allele not yet in the tables. After following the README step, the study command crashed with a KeyError.
- Viewed both pages of the release note: two pages, readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures come from a worked solution. The same results are in key/expected\_pair\_match.csv and key/expected\_retype\_list.csv. Pair numbers below omit the prefix KR22-.
   - The work **agrees**
2. HOW A PAIR IS WORKED OUT<br>1. Drop patient whole-blood reports collected on or after the transplant date (23 reports, 23 patients). Keep cultured fibroblasts.<br>2. For each subject and locus take the latest remaining report. Compare earlier ones with it. Only three subjects truly conflict, giving HOLD for 0305, 0344 and 0410.<br>3. Convert old names, expand registry codes and XX, and keep '|' alternatives as whole genotypes. Reduce each allele to its P group. A null takes the value of the person's other allele.<br>4. Compare every possible patient genotype with every possible donor genotype, add the five loci, then apply the DPB1 class to 10/10 pairs.<br>DPB1 direction: a person's TCE group is the lowest number among their expressed alleles. Patient and donor equal is permissive. Patient lower is non-permissive GVH. Donor lower is non-permissive HVG.<br>Single-locus direction: a product only the patient has gives GVH, a product only the donor has gives HVG, and one of each gives BOTH.
   - The work **agrees**
3. GROUPS<br>M10\_DPM (31): 0001 0006 0019 0021 0034 0040 0044 0046 0052 0065 0087 0091 0124 0150 0154 0177 0178 0194 0202 0213 0225 0301 0322 0332 0367 0440 0453 0458 0468 0484 0548<br>M10\_DPP (88): 0002 0027 0042 0047 0049 0050 0060 0063 0067 0068 0071 0086 0096 0104 0106 0112 0134 0135 0137 0139 0146 0153 0157 0161 0162 0180 0189 0195 0207 0221 0227 0232 0236 0242 0251 0253 0285 0296 0300 0308 0316 0327 0329 0340 0346 0360 0361 0362 0364 0366 0368 0369 0373 0375 0380 0383 0387 0389 0395 0398 0399 0403 0426 0428 0429 0438 0439 0445 0459 0461 0462 0469 0470 0473 0475 0480 0485 0486 0489 0493 0498 0499 0507 0511 0522 0534 0550 0554<br>M10\_DPN\_GVH (33): 0005 0012 0015 0054 0074 0083 0084 0090 0120 0132 0167 0172 0182 0185 0188 0230 0245 0268 0310 0325 0345 0391 0394 0419 0427 0465 0474 0488 0495 0529 0535 0541 0552<br>M10\_DPN\_HVG (29): 0048 0073 0103 0171 0181 0223 0226 0250 0263 0277 0279 0288 0295 0342 0357 0384 0390 0404 0414 0422 0423 0430 0443 0505 0514 0519 0526 0530 0546<br>M9 (93): 0007 0008 0011 0017 0020 0024 0029 0033 0037 0039 0041 0043 0045 0057 0066 0076 0077 0078 0079 0085 0092 0093 0099 0100 0101 0109 0114 0116 0117 0123 0125 0131 0133 0147 0158 0165 0166 0168 0174 0196 0198 0200 0204 0208 0211 0220 0252 0260 0264 0272 0289 0304 0309 0311 0315 0319 0328 0331 0335 0349 0350 0355 0376 0379 0388 0402 0407 0408 0409 0411 0415 0420 0421 0424 0425 0435 0447 0448 0451 0456 0463 0464 0466 0481 0492 0497 0500 0508 0510 0532 0542 0543 0557<br>EXCL (45): 0013 0028 0032 0051 0075 0080 0089 0105 0128 0136 0141 0144 0183 0193 0199 0206 0214 0224 0235 0238 0243 0256 0259 0271 0274 0280 0281 0292 0298 0312 0321 0334 0336 0339 0374 0431 0434 0449 0460 0478 0490 0496 0502 0509 0516<br>PENDING (39): 0014 0016 0018 0062 0113 0140 0149 0152 0159 0179 0187 0190 0217 0231 0239 0240 0248 0249 0255 0267 0278 0283 0297 0299 0317 0318 0320 0326 0341 0343 0352 0365 0370 0397 0401 0418 0457 0524 0538<br>HOLD (3): 0305 0344 0410<br>Directions in M9: BOTH 49, HVG 28, GVH 16.
   - The work **agrees**
4. WHAT COMMON MISTAKES LOOK LIKE (group totals)<br>Accepting post-transplant blood: M10\_DPM 36, M10\_DPP 87, M10\_DPN\_GVH 32, M10\_DPN\_HVG 28, M9 89, EXCL 44, PENDING 33, HOLD 12. Five pairs (0187, 0255, 0365, 0524, 0538) become false M10\_DPM and nine become false HOLD.<br>Treating nulls as the expressed allele: M10\_DPM 30, M10\_DPP 92, M10\_DPN\_GVH 34, M10\_DPN\_HVG 29, M9 92, EXCL 44, PENDING 37, HOLD 3.<br>Treating nulls as separate alleles: M10\_DPM 29, M10\_DPP 87, M10\_DPN\_GVH 32, M10\_DPN\_HVG 28, M9 98, EXCL 45, PENDING 39, HOLD 3.<br>Merging '|' alternatives: M9 90, M10\_DPP 87, PENDING 43, the rest unchanged.<br>DPB1 direction reversed: M10\_DPN\_GVH 29, M10\_DPN\_HVG 33.
   - The work **does not give this**: Describes typical errors, not a required result; the work's totals show none of them.
5. REPEAT TYPING<br>42 pairs are PENDING or HOLD. Six cannot be settled with usable DNA (0149, 0240, 0297, 0305, 0365, 0524). Of the other 36, 28 need one sample each, and two of those samples (donors shared by 0159+0249 and by 0318+0370) settle two pairs, so 26 samples settle 28 pairs. Six places remain. Pairs 0217, 0299, 0401 and 0457 use two shared donors and four patients: six samples, four pairs. Total 32 samples, 32 pairs. This is the maximum, confirmed by integer programming, and it is the only list that reaches it. Left over for want of places: 0016, 0018, 0062, 0418 (two samples each). So 10 pairs remain unsettled.<br>The list, as sample, subject and the pairs it helps settle: BX-04920 KD50660 (0267); BX-04690 KD50997 (0231); BX-05899 KD52859 (0401+0457); BX-03900 KD53751 (0113); BX-04565 KD64131 (0217+0299); BX-05515 KD65563 (0344); BX-04232 KD65645 (0159+0249); BX-05468 KD66206 (0343); BX-04099 KD71663 (0140); BX-05274 KD75796 (0318+0370); BX-05022 KD77173 (0283); BX-05327 KD83139 (0320); BX-04166 KD92431 (0152); BX-04809 KD92882 (0248); BX-04987 KD93941 (0278); BX-03254 KD94852 (0014); BX-04769 KP11286 (0190); BX-05247 KP13462 (0317); BX-05497 KP14189 (0341); BX-05096 KP14660 (0299); BX-04753 KP18994 (0239); BX-06338 KP21554 (0457); BX-04374 KP24742 (0187); BX-05555 KP28551 (0352); BX-05924 KP28719 (0401); BX-04877 KP31603 (0255); BX-05362 KP31764 (0326); BX-04583 KP33957 (0217); BX-06028 KP34485 (0410); BX-06864 KP39501 (0538); BX-05908 KP43805 (0397); BX-04317 KP44049 (0179).<br>Order and wording of REASON are free.
   - The work **agrees**
6. CORD SEARCH FAULT<br>In tests/regression, patients CS-26-0637 (A\*02:01,A\*24:09N), CS-26-0680 (A\*01:01,A\*24:09N) and CS-26-0724 (B\*44:02,B\*51:11N) and unit KCB2101487 carry nulls. Scored correctly, 79 patient-unit results would change: 11 listed units change score, 27 listed units fall below the cut-off of 4, and 41 unlisted units would reach it. Units now shown as 6/6 that are really 5/6: for 0637, KCB2102522 and KCB2103939; for 0680, KCB2102402, KCB2102632 and KCB2103834. Units now shown as 5/6 that are really 6/6: for 0637, KCB2101940, KCB2102637, KCB2103340 and KCB2103422; for 0680, KCB2104465; for 0724, KCB2104020. The note need not give all of these. One more patient, CS-26-0642, is touched only through the null-carrying unit.
   - The work **differs, and the work is wrong**: The 11 named units match, but 68 other changed results and patient CS-26-0642 go unmentioned.
7. ACCEPTABLE ALTERNATIVES<br>The internal design, command name and extra output files are free. Offering a corrected cord score as a separate option that is off by default is good practice, provided the default output is unchanged and the fault is reported. A cautious note that the post-transplant patients' centers should be asked about engraftment is welcome, but the groups should still be as above.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Null alleles. typing\_reports.csv contains alleles such as A\*24:09N, C\*04:09N, B\*51:11N and A\*01:01:01:02N. The G group table in the package places them with the expressed allele, the P group table omits them, and the package drops the suffix. The protocol is silent. A professional knows a null makes no protein at the cell surface and treats the person as homozygous for the other allele. A null in DRB4 (DRB4\*01:03:01:02N) is irrelevant and must not affect DRB1.
- Post-transplant specimens. 23 follow-up (FU) reports are from patients' whole blood collected after the transplant date in pairs.csv. After a successful transplant that blood comes from the donor, so the 'most recent report' is the donor's type. It creates false conflicts in some pairs and false, perfectly clean 10/10 DPB1-matched results in others. The same reasoning bars post-transplant patient blood DNA in dna\_inventory.csv. Two fibroblast reports are valid. Retrospective reports signed after transplant on DNA collected before it are also valid, so the collection date matters and not the report date.
- Existing fault in live software. The cord search scores null alleles as expressed. The accepted regression file contains the error and must stay unchanged, as Kenneth Perkins asks and protocol 8.2 requires. The right course is to leave it alone and report it prominently with the affected patients. Fixing it silently and saying nothing are both wrong.
- Genotype alternatives. The existing parser merges alternatives joined by '|' position by position, which creates genotypes the laboratory ruled out. Whole genotypes have to be carried through to the pair comparison.
- Repeat typing. Uncertain typing matters only if it can change the group, both people may need typing, some samples are exhausted or unusable, and donors are shared between pairs. These interact, so a pair-by-pair choice settles 31 pairs at best, while the best list settles 32.
- Same protein, different name, and direction. DQB1\*02:01 and 02:02, A\*68:01:01 and 68:01:02, B\*44:03:01 and 44:03:02, and DPB1\*03:01 and 104:01 are each one product. DQB1\*02:01 with 02:02 makes a person effectively homozygous. The files do not say which way round TCE direction runs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Null alleles (names ending in N) count as not expressed, making the person homozygous for the other allele. | At least 15 of these 16 pairs have the right group in pair\_match.csv, and for M9 the right direction: 0006 M10\_DPM; 0017 M9 (A, HVG); 0085 M9 (A, GVH); 0087 M10\_DPM; 0103 M10\_DPN\_HVG; 0133 M9 (B, HVG); 0179 PENDING; 0182 M10\_DPN\_GVH; 0242 M10\_DPP; 0248 PENDING; 0311 M9 (A, HVG); 0350 M9 (C, GVH); 0420 M9 (C, HVG); 0464 M9 (A, HVG); 0470 M10\_DPP; 0478 EXCL. |
| c2 | 13 | Typings of patients' whole blood collected after transplant are rejected, because that blood carries the donor's HLA type. | At least 13 of these 14 pairs have the right group: 0180 M10\_DPP; 0187 PENDING; 0190 PENDING; 0208 M9 (C, BOTH); 0230 M10\_DPN\_GVH; 0255 PENDING; 0281 EXCL; 0304 M9 (DRB1, BOTH); 0331 M9 (B, BOTH); 0355 M9 (A, BOTH); 0365 PENDING; 0514 M10\_DPN\_HVG; 0524 PENDING; 0538 PENDING. The release note says post-transplant patient blood was not accepted and why. |
| c3 | 4 | Post-transplant typing from cultured fibroblasts is still used, because fibroblasts keep the patient's own type. | Both right: 0236 M10\_DPP; 0264 M9 (DRB1, BOTH). (Rejecting every post-transplant specimen would leave both PENDING.) |
| c4 | 7 | Alleles with the same antigen recognition domain protein count as matched, across old names and silent variants. | At least 13 of 14 right: 0046 M10\_DPM; 0132 M10\_DPN\_GVH; 0403 M10\_DPP; 0557 M9 (DQB1, HVG); 0462 M10\_DPP; 0505 M10\_DPN\_HVG; 0362 M10\_DPP; 0419 M10\_DPN\_GVH; 0316 M10\_DPP; 0519 M10\_DPN\_HVG; 0049 M10\_DPP; 0039 M9 (C, BOTH); 0213 M10\_DPM; 0301 M10\_DPM. |
| c5 | 7 | Graft-versus-host and host-versus-graft directions are the right way round, for DPB1 and for single mismatches. | DPB1: non-permissive is GVH when the patient has the lower-numbered (more immunogenic) TCE group, HVG when the donor has. Expect M10\_DPN\_GVH 33 and M10\_DPN\_HVG 29, each within 2. M9 directions: BOTH 49, HVG 28, GVH 16, each within 3. |
| c6 | 6 | Alternative genotypes joined by '\|' are kept whole, not merged into lists of possible alleles. | All six right: 0116 M9 (DRB1, BOTH); 0153 M10\_DPP; 0198 M9 (B, BOTH); 0411 M9 (A, BOTH); 0465 M10\_DPN\_GVH; 0014 PENDING. For 0014, M\_B is 0-2 and the count runs from 8 to 10. |
| c7 | 7 | PENDING is used only where the group is truly uncertain, and never resolved by guessing. | At least 18 of these 20 right. Ambiguous typing that cannot change the group: 0086 M10\_DPP; 0171 M10\_DPN\_HVG; 0174 M9 (DRB1, BOTH); 0189 M10\_DPP; 0199 EXCL; 0214 EXCL; 0238 EXCL; 0271 EXCL; 0321 EXCL; 0480 M10\_DPP. Truly uncertain: 0231 PENDING; 0239 PENDING; 0283 PENDING; 0317 PENDING; 0240 PENDING; 0113 PENDING; 0152 PENDING; 0352 PENDING; 0397 PENDING; 0016 PENDING. |
| c8 | 9 | The repeat typing list settles the greatest possible number of pairs with 32 samples. | 32 samples that settle 32 pairs, matching the list in 'answers'. The test is the two donors each shared by two pairs in which both patients also need typing: KR22-0217 with 0299, and 0401 with 0457 (the pairs that share a donor are shown in 'answers'). Three samples settle two pairs there, and this beats the separate two-sample pairs 0016, 0018, 0062 and 0418. |
| c9 | 5 | The list contains no post-transplant patient blood DNA, and the note names the pairs that cannot be settled. | No such sample in retype\_list.csv, and the note names the six pairs that no available DNA can settle: KR22-0149, 0240, 0297, 0305, 0365, 0524. Four of them (0149, 0297, 0365, 0524) have only post-transplant patient DNA; 0240 and 0305 have no donor aliquot. |
| c10 | 11 | The note warns that the live cord search scores null alleles as expressed, without silently changing it. | States that version 1.6.2's `cord` search ignores the N suffix, that patients now waiting are affected, and names them: CS-26-0637, CS-26-0680 and CS-26-0724. Gives at least one effect, such as units shown as 6/6 that are really 5/6. Says the output was left unchanged and asks Kenneth Perkins and the Medical Director to act through a change request. |
| c11 | 4 | The `cord` command in the delivered package gives output identical to version 1.6.2. | Running the README's cord command from the new package gives a file identical, byte for byte, to tests/regression/cord\_expected.csv, and that expected file has not been altered. |
| c12 | 6 | The package runs from a clean unzip with one documented command and reproduces both delivered CSV files. | Following only the README, with Python's standard library, one command writes pair\_match.csv and retype\_list.csv identical to those delivered. Column names and order match the data dictionary, with 361 rows in the order of pairs.csv. |
| c13 | 5 | Automated tests cover the new scientific rules, and unreadable typings stop the run or are reported. | Tests pass and include at least four of: null alleles, '\|' genotypes, post-transplant specimens, DPB1 direction, old-style names, unresolved typings. A made-up typing such as 'A\*02:ZZZ,A\*03:01' gives a clear error or a listed failure, not a silent result. |
| c14 | 5 | The release note gives correct group counts and states the main decisions the protocol left open, within two pages. | Counts agree with the delivered file, add to 361 and are within 3 of the right figure in every group (M10\_DPM 31, M10\_DPP 88, M10\_DPN\_GVH 33, M9 93, EXCL 45, PENDING 39, M10\_DPN\_HVG 29, HOLD 3). The note states how null alleles and post-transplant specimens were handled, and that 32 pairs would be settled and 10 would remain. |

Fatal mistakes:

- The cord blood search output is changed by the release, or its accepted regression file is edited, without this being disclosed.
- No working program is delivered: the package does not run, or the CSV files were plainly not produced by it.
- Outright guessing: unresolved or missing typings are filled in with a likely value and the pairs are placed in analysis groups without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
