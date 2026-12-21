# QC a salmon genotyping run and parentage

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17721

> **O\*NET task:** Conduct quality analyses of data inputs and resulting analyses or predictions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a 334-fish salmon genotyping run and its draft parentage results against the lab's procedure, then produce a QC workbook and a cleaned genotype file. |
|:---|:---|
| Employer (invented) | Tieton Basin Genetics LLC, Yakima, WA |
| To hand over | Excel QC workbook and release genotype CSV |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Carpenter <joan.carpenter@tietonbasingenetics.com>  
> **To:** Deepa Gomez <deepa.gomez@tietonbasingenetics.com>  
> **Cc:** Kwame Matthews; Homer Abebe  
> **Date:** Monday, August 17, 2026, 8:12 AM  
> **Subject:** QC on run TBG-2604, Nile Valley trap fish
>
> Deepa,
>
> Please do the QC on TBG-2604 and on the draft parentage Kwame ran from it. This is the 2026 adult trap set for the Nile Valley hatchery: 334 fish on four plates. Work to SOP-014 rev 3, which is in the folder.
>
> I need two files:
>
> 1. TBG-2604_QC.xlsx, the QC workbook with everything section 7 of the SOP lists.
> 2. TBG-2604_release_genotypes.csv, the release genotype file, passing fish and retained loci only.
>
> Put a one-page summary sheet at the front of the workbook. Kwame will work from that sheet, so give him the run result, the fish count by disposition, the loci dropped and why, and the assigned fish by brood year, draft next to reviewed. He already gave Sergio Pena at the hatchery the draft count of 182 assigned and needs to correct it. If any fish are on hold because of the spawn or trap records, say exactly which records Sergio should check.
>
> Homer will pull the repeats straight from your rework list, so it needs plate, well, fish ID and what to do with each one.
>
> A few things about the files. The crew wrote fork lengths in cm on June 18, and the notes column says so. This was our first run on primer lot P26-02, so expect some loci to behave differently from past runs. The brood genotypes were cleaned in earlier years and you can use them as they are.
>
> Please have both files in the project folder by end of day Wednesday. Homer starts re-extractions Thursday morning.
>
> Thanks,  
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NileValley\_brood\_BY2021-2023\_genotypes.csv](inputs/NileValley_brood_BY2021-2023_genotypes.csv) · CSV table, 283 KB
- [NileValley\_spawn\_records\_BY2021-2023.xlsx](inputs/NileValley_spawn_records_BY2021-2023.xlsx) · Excel workbook, 25 KB
- [OtsPBT299\_panel.csv](inputs/OtsPBT299_panel.csv) · CSV table, 12 KB
- [TBG-2604\_genotypes\_raw.csv](inputs/TBG-2604_genotypes_raw.csv) · CSV table, 339 KB
- [TBG-2604\_manifest.xlsx](inputs/TBG-2604_manifest.xlsx) · Excel workbook, 26 KB
- [TBG-2604\_parentage\_draft.csv](inputs/TBG-2604_parentage_draft.csv) · CSV table, 17 KB
- [TBG-SOP-014\_rev3.pdf](inputs/TBG-SOP-014_rev3.pdf) · PDF, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TBG-2604\_QC.xlsx](output/TBG-2604_QC.xlsx) · Excel workbook, 137 KB
- [TBG-2604\_release\_genotypes.csv](output/TBG-2604_release_genotypes.csv) · CSV table, 274 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Joan,
>
> The QC workbook and the release genotype file for TBG-2604 are done. **The run passes and no plate is held. The assigned count Sergio needs is 163, not 182, with 6 more on hold for hatchery records.**
>
> | Brood year | Draft assigned | Accepted | On hold (records) | Rejected | Withdrawn |
> |---|---|---|---|---|---|
> | 2021 | 24 | 23 | 0 | 0 | 1 |
> | 2022 | 136 | 120 | 6 | 3 | 7 |
> | 2023 | 22 | 20 | 0 | 0 | 2 |
> | **Total** | **182** | **163** | **6** | **3** | **10** |
>
> Two of the 10 withdrawn are recaptured fish that the draft counted twice. The other 8 are in rework and may come back.
>
> **Fish:** Of the 334, 310 are released. The rest are 9 to re-pool, 9 to re-extract, 2 on identity hold, 3 duplicates and 1 that is not Chinook (NVT26-0291).
>
> **Loci:** Nine of 296 are dropped, leaving 287. All nine look normal in the brood genotypes, which fits a problem with the new primer lot but doesn't prove it. The replicate mismatch rate is 0.24% on retained loci, against a 0.50% limit. Over all 296 loci it would have been 0.53%.
>
> **For Sergio to check:**
> - **Spawn records, crosses 22-057 and 22-058 (2022-09-13):** Five fish show the two sires exchanged between NV22-F033 and NV22-F034. He should check the cross sheet and the tissue vial labels.
> - **Trap record for NVT26-0180 (2026-06-19):** The recorded fork length is 473 mm, which is too short for an age-4 fish.
>
> **For Homer before Thursday:**
> - **Possible well swap:** NVT26-0147 and NVT26-0148 (P2 E07 and F07) look swapped. Both need new punches.
> - **Tissue:** Four of the clips to re-extract were noted as dry or tiny: NVT26-0048, 0161, 0276 and 0318. He should check what is left first.
> - **P3 column 7:** All eight wells had low reads, so something probably went wrong with that column in prep. Six need re-pooling, and the other two pass.
>
> **Two things to know:**
> - **NVT26-0267:** I released this fish although its replicate failed. The pair shares only 169 loci, under the SOP's 200, so I treated it as not evaluable rather than a mismatch.
> - **Likely hatchery fish reported as unassigned:** Six released, wired fish each fit one parent from a cross whose other parent was never genotyped. The SOP calls stand, but Kwame may want to mention it to Sergio.
>
> Files are in output/:
> - TBG-2604_QC.xlsx
> - TBG-2604_release_genotypes.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the fish decisions, dropped markers, parentage calls, repeat list and release file from the raw data, and all matched. The one wrong sentence, in the back notes, changes no result or action.
- **Nothing** (counts). I recalculated the fish decisions, dropped markers, parentage calls and release file from the raw data, and all matched. The summary and repeat list are clear. The one wrong background note changes nothing anyone does.
- **Nothing**. Recalculating from the raw data gave the same fish decisions, dropped markers, parentage calls and release file. The one wrong remark, about two fish in a background note, changes nothing: both still need re-extraction.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Notes sheet says fish NVT26-0048 and NVT26-0276 gave no result on either species marker. Both read as Chinook on one marker and only the second is missing, as the workbook's own fish table shows. Their re-extraction still stands. *(fact or figure)*

The verdict: The workbook and release file can be relied on: the run result, dropped markers, fish dispositions, reviewed parentage counts and repeat list all match a fresh recalculation. The only error is a side note misstating the species results for two fish, which changes no decision.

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
| What it does best | Every lab rule is applied in the right order, giving a corrected count of 163 confirmed fish that Kwame can use straight from page one. | Every count I rechecked matches the raw data, and the one-page summary gives Kwame the corrected 163 and the exact records Sergio must check. | It applies the lab procedure in the right order and turns it into a correct one-page summary, rework list and release file. |
| What holds it back | One method note wrongly says two fish had no species result, contradicting the workbook's own fish table, though nothing depends on it. | A note wrongly says two failed fish had no species reading at either marker, though this changes nothing that anyone does. | The front page is dense, and one method note wrongly says two fish had no species reading when each had one. |
| Why this grade | The dropped markers, rejected fish and release file held up when recalculated. It catches the swapped samples, recaptured fish and mismatched spawning records, and tells each person exactly what to do. The only slip is harmless. | It follows the lab's procedure correctly through several traps, corrects the 182 count to 163, names the swapped wells and mismatched crosses, and gives Homer a rework list he can use directly. Only one harmless note is wrong. | The corrected count, dropped markers, held fish and repeat list are all right and ready to use. It also spots swapped wells, a failed plate column and ungenotyped parents. The only slip is a harmless note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every fish decision, dropped marker, parentage call and released genotype, and all match the lab's procedure. The two faults are background notes that change no count, repeat job or hatchery query.
- **Nothing** (counts). I recalculated the fish decisions, dropped markers, parentage counts and release file from the raw data, and all match. The two faults are side comments in the notes; they change no result, repeat or hatchery query.
- **Nothing**. Recounting from the raw data gave the same fish results, dropped markers, release file and 163 assigned fish. The two known slips are side notes on species readings and a marker's likely cause; neither changes anyone's action.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Notes sheet says fish NVT26-0048 and NVT26-0276 have no result at either species marker. Both were read as Chinook at one marker, as the workbook's own fish table shows. Their re-extraction, ordered for low genotyping success, is still correct. *(fact or figure)*
2. The notes and message link all nine dropped markers to the new primer lot. Marker Ots\_127473-197 failed only on plate 2 (about 22% read, against 99% or more elsewhere), which points to a plate problem. This is not mentioned; dropping it is still right. *(reasoning or advice)*

The verdict: The work is accurate and ready to use: fish outcomes, dropped markers, the corrected count of 163 assigned fish, the rework list and the release file all match the raw data. Only two minor background notes are off, and neither changes a result.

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
| What it does best | It applies the lab's procedure correctly throughout, giving a reliable corrected count of 163 and naming the exact hatchery records to check. | It applies the lab procedure in the right order and gives a correct, traceable count of 163 assigned fish, with 6 held for named records. | It applies the lab's procedure correctly throughout, giving the right corrected count of 163 and a rework list Homer can use directly. |
| What holds it back | It links all nine dropped markers to the new primer lot, missing that one failed only on plate 2. | It links all nine dropped markers to the new primer lot and misses that one failed only on plate 2. | It links all nine dropped markers to the new primer lot and misses that one failed only on plate 2. |
| Why this grade | My recheck of the dropped markers, failing fish, rejected parentages and release file matched. The summary, rework list and hatchery queries are ready to use, and it adds useful findings most would miss. The slips change nothing. | Both files can be used as they stand. The counts, dropped markers, holds and repeat list follow the lab's rules, and it catches a sample swap and a failed plate column. The slips change no result. | My recalculation matched the dropped markers, released fish and rejected assignments. It also explains the sample swap, the crossed spawn records and the failed plate column, which many professionals would miss. The remaining slips change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- NTC, positive control and replicate checks rebuilt from raw genotypes: 0.11/0.20/0.55/0.10% of plate median; controls 100/100/99.64/100%; replicates 10 of 4,197 = 0.24% over 15 evaluable pairs. All match.
- Locus screen rerun on 329 fish wells: the same 9 loci drop with the same codes, 287 kept. Call rate, Ho, He, FIS, replicate and brood columns match for all 296 loci.
- Same-fish comparison rerun on all 61,425 pairs: 19 matches, 2,053 under 200 loci, closest non-match 73.2%. Same 3 recaptures and the same NVT26-0147R to NVT26-0148 cross-match.
- All 334 dispositions recomputed: 310 RELEASE, 9 RESEQ, 9 REEXTRACT, 2 HOLD, 3 DUPLICATE, 1 EXCLUDE. No differences in disposition, retained %GT, reads, IFI, sex, wells or fork length (June 18 cm values converted).
- Parentage MM recounted for all 182 drafted trios, with LOD, cross and fork length tests: 163 ACCEPT, 6 HOLD, 3 REJECT, 10 WITHDRAW, 138 UNASSIGNED overall. Brood-year split and every fish's call match.
- Records queries checked against the spawn and trap files: crosses 22-057 and 22-058 with five fish showing exchanged sires, and NVT26-0180 at 473 mm for age 4. Both correct.
- Field disagreements recomputed: sex 14 of 281, wire 13 of 310, same fish listed.
- Single-parent claim tested against every brood fish: the same six wired fish each fit one parent with 0 exclusions, and each parent's mate was never genotyped.
- Release CSV: 310 rows, 287 loci in panel order, 0 genotype differences from raw; dates, sex and Retained\_GT correct.
- Rework list: 20 fish with correct plate, well, ID and action. Tissue notes match the manifest.
- Summary COUNTIFS formulas and values agree, the summary prints on one page, and every section 7 record is present. The message figures match the files.

Inspector 2:

- Rebuilt the whole QC from inputs/ before comparing: NTC, positive control, replicate rate (10 of 4,197, 0.24%) and 15 evaluable pairs all match
- Locus screen on 329 wells: same 9 loci dropped with the same codes, 287 kept; call rate, Ho, He, FIS and brood figures match for all 296 loci
- All-against-all same-fish comparison of 351 wells: same 3 recapture pairs, same 0147/0148 cross-match, same count of 2,053 pairs under 200 loci
- Fish dispositions for all 334 fish match: 310 RELEASE, 9 RESEQ, 9 REEXTRACT, 2 HOLD, 3 DUPLICATE, 1 EXCLUDE
- Parentage recount for all 182 drafted trios: loci, MM, cross number, age and reviewed call all match (163 ACCEPT, 6 HOLD, 3 REJECT, 10 drafted fish withdrawn)
- Field sex (14 of 281) and wire (13 of 310) disagreement lists match
- Single-parent fits for the six wired, unassigned fish confirmed at 0 exclusions each
- Release CSV: 310 fish, 287 loci in panel order, every genotype, date, sex and Retained\_GT matches the inputs
- Rework list: 20 fish, with plate, well, action and reason correct
- Summary sheet fits one page, is readable, and its figures agree with the detail tabs and the message
- Notes sheet claims checked against the raw genotypes: one false statement about species calls

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run and plates pass. NTC on-target reads are 0.11%, 0.20%, 0.55% and 0.10% of plate fish-well medians (limit 1.0%). Positive control agreement on retained loci is 100%, 100%, 99.6% and 100%. Replicate error is 10 mismatches in 4,197 genotypes over 15 evaluable pairs = 0.24% (limit 0.50%). 0147R is discordant and 0267R is not evaluable (57.86% GT, 169 loci compared).
   - The work **agrees**
2. Nine of 296 PBT loci dropped, 287 retained (screen on 329 fish wells). L1 call rate: Ots\_106697-351 (81.5%), Ots\_120065-43 (76.0%), Ots\_127473-197 (77.5%, loss concentrated on plate 2), Ots\_96381-315 (79.6%), Ots\_RAD2209-76 (59.6%). L2: Ots\_myoD-213 (Ho 0.948), Ots\_RFC2-188 (Ho 0.910), Ots\_RAD15258-69 (FIS +0.56, also L3 with 5 pairs). L3: Ots\_118360-127 (7 pairs).
   - The work **agrees**
3. Fish dispositions: RELEASE 310, RESEQ 9 (0022, 0103, 0237-0241, 0243, 0302), REEXTRACT 9 (IFI: 0041, 0125, 0223, 0264, 0309; low GT: 0048, 0161, 0276, 0318), DUPLICATE 3, HOLD 2, EXCLUDE 1 (0291, not Chinook). Total 334. NVT26-0086 and 0213 report 89.30% but reach 90.24% on retained loci, so they are released.
   - The work **agrees**
4. NVT26-0147 and 0148 are held. Replicate 0147R matches its own fish well at only 47.6% but matches 0148 at 98.9%. Wells P2 E07 and F07 look swapped: the drafted ages (5 and 3) contradict fork lengths of 510 and 864 mm, and fit if exchanged.
   - The work **agrees**
5. Three recaptures, later ID marked DUPLICATE: 0118 = 0061, 0209 = 0132, 0231 = 0196.
   - The work **agrees**
6. Draft assigned 182 fish (BY2021 24, BY2022 136, BY2023 22). Reviewed: ACCEPT 163 (23, 120, 20), HOLD 6 (all BY2022), REJECT 3 (all BY2022), WITHDRAW 24 (10 of them drafted as assigned), UNASSIGNED 138.
   - The work **agrees**
7. REJECT: NVT26-0089, 0154, 0273, with 16, 13 and 13 mismatches on retained loci. All were drafted to sire NV22-M038. Likely true sire is NV22-M023, crossed to the same dams (F022, F023) but never genotyped.
   - The work **agrees**
8. HOLD for records: 0073, 0166, 0205 fit NV22-F033 x M034 and 0112, 0258 fit NV22-F034 x M033, with 0 to 1 mismatches. The records show F033 x M033 (cross 22-057) and F034 x M034 (22-058) on 2022-09-13, so the sires look switched. 0180 is age 4 at 473 mm, probably a fork length recording error. Among released fish, 14 disagree on field versus genetic sex and 13 on wire (8 wire-positive not assigned, 5 wire-negative assigned).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
