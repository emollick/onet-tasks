# Build the salmon hatchery mating workbook

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16781

> **O\*NET task:** Provide statistical and computational tools for biologically based activities, such as genetic analysis, measurement of gene expression, or gene function determination.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use genetic data to plan which captive salmon to breed, and build an offline spreadsheet that a hatchery crew can use on spawning days. |
|:---|:---|
| Employer (invented) | Shilshole Fishery Genetics, Inc., Seattle, WA |
| To hand over | Excel workbook, Python or R script, and memo of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **85 minutes**, so 96.5% of a person's time is saved (three judges: 68 minutes, 85 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 1 hour 46 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Novak, Broodstock Program Manager, Public Utility District No. 1 of Tolmick County  
> **To:** Arthur Yang, Shilshole Fishery Genetics <ayang@shilsholegenetics.com>  
> **Date:** Wednesday, 19 August 2026, 7:12 AM  
> **Subject:** 2026 spring Chinook mating workbook, due Friday 10:00 AM
>
> Arthur,
>
> Our first spawn day is Tuesday, 25 August. I need the mating plan and the tool my crew will use to carry it out. The goal is 175,000 green eggs, and I have told my commissioners we will meet it. Every condition in Part C of the permit applies.
>
> Send me three things by 10:00 AM Friday.
>
> 1. **An Excel workbook** for the laptop in the spawning shed. It must have:
>    - The season plan by spawn day: each female, her two males and a backup, by disc tag.
>    - A lookup. The crew types a female's disc tag and the spawn day, and sees which males can go on her, best first. For every male who can't, it gives the reason.
>    - A log where the crew enters the lots they actually make. It shows the season's running figures against the permit as they go.
>    - Every fish on the 17 August sort sheet, with disc and PIT tag, origin, whether it is in the plan, and the reason if it is not.
>
> 2. **The script** that builds the workbook from the source files, in Python or R. I will run it again next year on next year's files, so tell me what to change and what to install.
>
> 3. **A memo in Word or PDF**, two pages at most. I will attach it to the plan I file under C.7, so the Service's geneticist will read it. Say what the plan delivers against the goal and each permit limit, how you established origin and relatedness, and how far those calls can be trusted. Put anything I have to decide or do before Tuesday at the top.
>
> Last year's consultant sent a matrix of coefficients with no explanation, and my crew couldn't use it. Stephen Sorensen will have this one open with wet hands at six in the morning. If he types a tag number, he needs a plain answer.
>
> Use the tag numbers exactly as they appear in our log. If you make an assumption, write it down where I will see it.
>
> Attached: the 2026 broodstock log, spawning records for 2021 to 2023, Section 4 of our operating plan, Part C of the permit, and your lab's run report with its four data files.
>
> Sandra Novak

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Ots299\_baseline\_allele\_freqs.csv](inputs/Ots299_baseline_allele_freqs.csv) · CSV table, 10 KB
- [Ots299\_panel\_manifest.csv](inputs/Ots299_panel_manifest.csv) · CSV table, 13 KB
- [Permit\_27418\_Part\_C\_extract.pdf](inputs/Permit_27418_Part_C_extract.pdf) · PDF, 5 KB
- [SFG\_run\_report\_GT-0826-31.pdf](inputs/SFG_run_report_GT-0826-31.pdf) · PDF, 4 KB
- [TR26\_broodstock\_genotypes.csv](inputs/TR26_broodstock_genotypes.csv) · CSV table, 99 KB
- [TRH\_2026\_AOP\_Section\_4\_Spawning.docx](inputs/TRH_2026_AOP_Section_4_Spawning.docx) · Word document, 37 KB
- [TRH\_2026\_broodstock\_log.xlsx](inputs/TRH_2026_broodstock_log.xlsx) · Excel workbook, 17 KB
- [TRH\_spawning\_records\_2021-2023.xlsx](inputs/TRH_spawning_records_2021-2023.xlsx) · Excel workbook, 21 KB
- [TR\_parents\_BY2021-2023\_genotypes.csv](inputs/TR_parents_BY2021-2023_genotypes.csv) · CSV table, 226 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_mating\_workbook.py](output/build_mating_workbook.py) · Python code, 75 KB
- [TRH\_2026\_mating\_plan\_memo.docx](output/TRH_2026_mating_plan_memo.docx) · Word document, 39 KB
- [TRH\_2026\_mating\_workbook.xlsx](output/TRH_2026_mating_workbook.xlsx) · Excel workbook, 114 KB

TRH\_2026\_mating\_plan\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TRH_2026_mating_plan_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TRH_2026_mating_plan_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sandra,
>
> The mating plan meets every Part C limit, but it gives 146,631 green eggs, 28,369 short of your 175,000 goal. No plan with these fish can reach the goal. The 40 females cleared to spawn hold 174,258 eggs in all, and spawning every one would break the minimum natural-origin share (pNOB).
>
> | | Limit | Plan |
> |---|---|---|
> | pNOB (C.3) | 0.55 or more | 0.5604 |
> | Lots per male (C.4b) | 2 or fewer | 2 or fewer |
> | Highest expected inbreeding, F (C.4c) | under 0.0625 | 0.0061 |
> | Eggs from age-3 males (C.5) | 10% or less | 8.82% |
>
> **Before Tuesday**
> 1. **Tell your commissioners.** Trapping is closed, and a permit change takes at least 90 days. Even if every doubtful fish clears, the ceiling is 163,257 eggs.
> 2. **Approve lab re-runs today for 310, 325, 354, 359 and 417, and send new fin clips.** None has usable DNA of its own, so the permit bars them and the plan leaves them out. Re-runs of the saved clips are due Wednesday 26 August. Any fish that clears can join from 1 September.
> 3. **Approve the leave-out rule.** When a natural-origin male is dry, the log names the hatchery female to leave out. With about one male in twelve dry, expect about 139,000 eggs. Without the rule, pNOB would miss its limit in about three seasons out of four.
> 4. **Pull 389, 390 and 445.** They are from other programs.
> 5. **File the plan and memo with the Service.**
>
> **My main assumptions**
> - Five unclipped fish (355, 384, 405, 426 and 449) count as hatchery fish, because their DNA matches both hatchery parents.
> - The plan aims for pNOB 0.56, not 0.55, as a cushion. That costs about 3,100 eggs.
> - Egg numbers are estimates from fork length.
>
> The rest are on the workbook's NOTES tab.
>
> **Using the files**
> - **Workbook:** Stephen starts on the LOOKUP tab. I checked its answers and running totals against 24 made-up seasons in LibreOffice and found no errors, but I have not opened it in Excel. Please try it on the shed laptop on Monday: click Enable Editing, then type in a female.
> - **Script:** what to install and what to change next year is at the top of the file. It can also re-plan between spawn days around the lots already logged.
>
> Files are in output/:
> - TRH_2026_mating_workbook.xlsx
> - build_mating_workbook.py
> - TRH_2026_mating_plan_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **68 minutes**. The plan, fish origins and script hold up, and the egg shortfall is stated honestly. But the shed screen can say go when the crew should stop, and the memo misstates two things to commissioners and the federal geneticist.
  - Make the lookup screen and log stop or warn the crew when the log says a hatchery female must be left out, then rebuild and test the workbook. (25 minutes)
  - Make every male show "no" when a female is typed with the wrong spawn day, so the screen stops contradicting its own warning. (12 minutes)
  - Swap male 370 off female 337, or show their DNA relatedness estimate and explain it, since his full brother is barred from her; then recheck the plan. (18 minutes)
  - Correct the memo's figure for commissioners: about 99,000 yearlings is expected, and 105,000 only if no male is dry. (5 minutes)
  - Correct the memo and notes to say DNA overrides family records for some hatchery pairs with an untested parent, and name the barred pairings. (8 minutes)
- **85 minutes** (counts). The plan, fish origins and permit figures are sound. But the crew's screen can approve a female who should be left out, risking a permit breach, and the memo gives commissioners and the federal reviewer some misleading statements.
  - Make the crew's lookup and log checks stop or warn when the log says a hatchery female must be left out; both now approve her. Rebuild and test. (35 minutes)
  - Replace male 370 as a mate for female 337, or flag their possible kinship, because his full brother is barred from her on DNA evidence. Update plan and memo. (25 minutes)
  - Change the yearling figure for the commissioners from 105,000, the best case, to about 99,000, which matches the memo's own expected egg number. (7 minutes)
  - When the wrong spawn day is typed for a female, make every male show no, instead of a green yes beneath the warning. (10 minutes)
  - Correct the memo and notes to say DNA was also used for some hatchery pairs with an untested parent, and that two pairings were barred on it. (8 minutes)
- **1 hour 30 minutes**. The plan, fish identifications and permit figures are sound. But the shed screen can give a green go-ahead when it should stop the crew, one planned pairing is doubtful, and the memo overstates expected fish.
  - Make the crew's lookup screen and log check stop or warn when the log says a hatchery female must be left out, then rebuild and test the workbook. (35 minutes)
  - Replace male 370 as a mate for female 337, or flag the pairing, because DNA bars her from his full brother; then update the plan and memo figures. (30 minutes)
  - Make every male show "no" when the crew types the wrong spawn day for a female, so the list agrees with the warning banner. (10 minutes)
  - Correct the memo and notes to say DNA replaced family records for some hatchery pairs where a parent was never tested, and name the two barred pairings. (10 minutes)
  - Change the yearling figure for the commissioners from 105,000 to about 99,000 expected, and say 105,000 is the best case. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When the log says a hatchery female must be left out to protect the natural-origin share, the crew's lookup screen still shows a green "GO" for her, and her lots log as "OK: as planned". It should stop or warn them. *(does not work)*
2. The memo tells the manager to have commissioners plan on about 105,000 yearlings. That is the best case, with no dry males. The memo's own expected 139,000 eggs gives about 99,000. *(reasoning or advice)*
3. Female 337 is barred from male 353 on DNA evidence, yet planned with his full brother 370 at inbreeding 0.000. The DNA estimate for that pair, 0.0486, is never shown. It should be flagged or the male swapped. *(reasoning or advice)*
4. The memo and notes say relatedness between two hatchery fish comes only from family records. The script uses DNA instead when a parent was never genotyped, and two barred pairings rest on that. The federal geneticist is not told. *(missing)*
5. If a female is typed with the wrong spawn day, the banner says "Not this day", but the yes/no box and the male list still answer a green "YES: PLANNED". Every male should show no. *(does not work)*

Slips that would do no harm:

1. The 290 markers used for origin and relatedness include nine that show two alleles in about 95% of fish, a sign of duplicated genes. They should have been dropped or mentioned, though the results barely change. *(reasoning or advice)*

The verdict: The mating plan is sound: it meets the permit limits, rightly holds back doubtful fish and says plainly that the egg goal cannot be met. But the crew's lookup can approve a female who should be left out, and the yearling forecast is too high.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches the swapped, mixed and mislabelled DNA samples, then builds a permit-compliant plan and says plainly that the egg goal cannot be met. | It catches swapped, mixed and duplicate samples and stray fish, then builds a permit-compliant plan and says plainly that the egg goal cannot be met. | It catches the bad DNA samples, builds a plan that meets every permit limit, and says plainly that the egg goal cannot be reached. |
| What holds it back | The crew's lookup can still show green for a female the log says to leave out, or for males on the wrong day. | The lookup still shows a green GO for a female the log says to leave out, so the two screens can contradict each other mid-season. | The crew's lookup still shows a green GO for a female the log says to leave out, which could cost the natural-origin limit. |
| Why this grade | It finds nearly every trap in the data, meets every permit limit, and gives the crew plain answers. The lookup gaps and the optimistic yearling figure need fixing, but most professionals would miss more. | The plan is sound, meets every permit limit and is honest about the egg shortfall. The shed tool gives plain answers. The lookup gaps and optimistic yearling figure need fixing, but most professionals would miss more. | The plan is legal, the sample mix-ups are caught, and the crew gets plain answers. The lookup's missed warnings and the optimistic yearling figure need fixing, but most professionals would hand in something less complete and less usable. |

<details>
<summary>1 report that did not hold when checked</summary>

- Five backups are each named on two different spawn days, but a male is killed at first use and can serve one day only. If he is used on the first day, the females on the later day have no named backup. The memo says backups are 'shared' but does not say they are shared across days.
  - Dropped: Every female has a named backup due that day, as required. Sharing spares is a fair choice; PLAN flags a used backup and LOOKUP offers other spares.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt origin calls from the genotypes (parent-pair exclusion, population likelihood, sex marker, duplicates): all 45 hatchery, 37 natural, 3 out-of-program and 5 held fish agree
- Recomputed the plan from its 66 lots: 146,631 eggs, pNOB 0.5604, age-3 8.82%, no male over 2 lots or on two days, no male used before his milt date; all match
- Reran the script on the inputs: it reproduces the plan, the 149,738 and 163,257 ceilings, the 0.518 figure and the dry-male simulation (average 139,190 eggs)
- Re-tested the DNA kinship estimator on past broodstock: 159/159 full siblings, 89/90 half siblings and 1.7% of unrelated pairs flagged, as the memo says
- Compared expected F of every planned lot under family records and under DNA: one planned lot, 337 x 370, does not stand up
- Recalculated LOOKUP in LibreOffice for planned, unplanned, held, dead, re-tagged and wrong-tag fish: answers and reasons were right apart from 337's list
- Recalculated LOG with repeated males, siblings, wrong days, held fish, a dry male and an early jack: STOP/CHECK messages and running totals worked
- Ran the re-plan path (--made) with a vial correction and with a mock re-run file: both worked
- Checked dates, C.6 disposals, fecundity, survival arithmetic and page images against the inputs: yearling forecast uses the no-loss egg number; no unreadable pages

Inspector 2:

- Rebuilt parentage, origin and duplicate checks from the raw genotypes: 45 program hatchery, 37 natural-origin, 3 other-program and 5 held fish all agree. The 343/397 re-tag, the 354/420 duplicate, the 310/325 switch, the 359 mixture and the 417 low read also agree.
- Recalculated the plan from the PLAN tab: 146,631 eggs, pNOB 0.5604, age-3 share 8.82%, 33 females, 34 males, 66 lots, no male over 2 lots or used on two days, highest F 0.0061. All agree.
- Re-ran the optimiser with tight gaps: the maximum at pNOB 0.55 is 149,738 eggs. The script's scenarios gave a 163,257 ceiling with all holds cleared and best pNOB 0.518 at 175,000 eggs. All match the memo.
- Checked the relatedness test on past broodstock: 159 of 159 full-sibling pairs and 89 of 90 half-sibling pairs caught, about 2% false flags, 78 of 1,680 pairings barred. All match.
- Checked the FISH tab against the sort sheet: all 90 fish present, with PIT, sex and length matching.
- Ran the script from scratch, with --made, with RERUN\_FILE and with VIAL\_CORRECTIONS: it works each time and reproduces the plan and simulation figures.
- Ran LOOKUP in LibreOffice with planned, unplanned, held, dead, re-tagged, unknown and male tags: banners and reasons are correct.
- Ran LOOKUP for a planned female on the wrong day: the banner is right, but the male rows still say YES.
- Ran LOG with the full season, dry males, substitutes and bad entries: totals and STOP messages are correct.
- Ran LOOKUP and LOG for a female the LOG had marked LEAVE OUT: both still approve her.
- Read the memo pages and sample workbook pages: legible, and the memo is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. NOR = born in the wild. HOR = born in a hatchery. pNOB = share of parentage, weighted by eggs, that comes from NOR fish. F = expected inbreeding of the offspring. A lot = half of one female's eggs with one male. Jack = age-3 male. Fish are named by disc tag. All figures were recomputed from the supplied files by parentage exclusion, a pedigree calculation and an exact optimizer.
   - The work **agrees**
2. HOW ORIGIN IS FOUND. Every true parent pair has 0 or very few mismatches across 281 ordinary markers; most other adults have 10 or more, and the parents' own close relatives 3 or more. 86 live fish went through the sort. Usable: 19 NOR and 22 HOR females, 19 NOR and 24 HOR males. Not usable: strays 389, 390, 445 and unresolved 417, 354, 359. Disc 343 was the earlier tag of 397 (identical genotypes TR26-018 and TR26-090); only 397 is in the pond. Nine markers are heterozygous in about 95% of fish, which marks them as duplicated genes; experts drop them, with the sex, run-timing and species markers. Keeping them changes little, so it costs no points.
   - The work **differs, and the work is right**: Work also holds 310 and 325. Their vials look switched, so neither has a confirmed genotype of its own, as C.2 requires.
3. USABLE FEMALES, by projected spawn day, with eggs = 11.2 x length - 4,330. 25 Aug: 352 NOR 4,104, 373 HOR 3,924, 380 NOR 4,372, 388 HOR 5,078, 392 NOR 3,947, 397 HOR 5,436, 405 HOR 4,249, 442 HOR 4,395, 465 HOR 5,470; 1 Sep: 304 NOR 3,756, 308 HOR 5,593, 316 NOR 4,148, 320 HOR 4,148, 351 NOR 3,868, 355 HOR 5,683, 365 NOR 4,014, 409 HOR 3,992, 413 NOR 3,992, 416 NOR 3,936, 423 HOR 4,630, 455 NOR 4,305, 457 HOR 3,924, 477 HOR 4,328; 8 Sep: 303 HOR 5,011, 305 NOR 4,608, 310 NOR 4,249, 317 HOR 4,496, 345 HOR 3,622, 368 NOR 4,160, 371 HOR 3,768, 376 NOR 4,272, 382 NOR 4,148, 410 HOR 4,216, 447 HOR 4,182, 462 HOR 4,059, 469 NOR 4,305, 478 NOR 4,440; 15 Sep: 319 NOR 4,249, 337 HOR 4,305, 426 HOR 5,201, 451 NOR 3,924. Total 178,507. If unresolved female 354 (1 Sep) is used conditionally she has 3,980 eggs.
   - The work **differs, and the work is right**: Same list and eggs except 310, held for a re-run. 178,507 less 4,249 gives the work's 174,258.
4. USABLE MALES, by first day they can be used (they may be used later). from 25 Aug: 325 HOR, 326 HOR, 327 HOR, 333 NOR, 363 HOR, 369 HOR, 384 HOR, 398 NOR, 427 HOR, 431 NOR, 443 NOR, 448 NOR, 458 HOR, 459 HOR, 468 NOR jack, 470 HOR; from 1 Sep: 301 NOR, 312 HOR, 322 NOR, 341 NOR, 346 NOR, 353 HOR, 374 HOR jack, 378 HOR, 387 HOR, 395 HOR jack, 406 NOR, 418 NOR, 437 NOR jack, 438 NOR, 439 NOR jack, 449 HOR, 456 HOR, 464 HOR, 472 HOR jack, 479 HOR; from 8 Sep: 307 NOR, 347 NOR, 370 HOR, 375 HOR, 408 NOR, 420 NOR, 466 HOR. Unresolved males: 417 from 25 Aug, 359 from 1 Sep.
   - The work **differs, and the work is right**: Same males and days except 325, held because his vial contains female DNA.
5. TO CHECK pNOB. For each lot, count half of the female's eggs. Credit half of the lot if she is NOR and half if the male is NOR. Divide total credit by total eggs.
   - The work **agrees**
6. PAIRS BLOCKED BY FAMILY RECORDS, female: males (F). 303: 378 (0.25); 308: 466 (0.0625), 370 (0.0625), 353 (0.0625), 327 (0.0625); 317: 427 (0.125); 320: 466 (0.125), 370 (0.125), 353 (0.125), 327 (0.25); 337: 464 (0.25); 345: 427 (0.125), 326 (0.125), 387 (0.0625), 479 (0.125); 371: 459 (0.25); 373: 375 (0.0625); 388: 363 (0.0625); 397: 427 (0.125), 326 (0.125), 387 (0.0625), 479 (0.25); 409: 427 (0.25), 326 (0.125), 387 (0.0625), 479 (0.125); 410: 458 (0.25); 426: 466 (0.0625), 370 (0.0625), 353 (0.0625), 327 (0.0625); 442: 384 (0.0625); 447: 466 (0.25), 370 (0.25), 353 (0.25), 327 (0.125); 457: 458 (0.25); 462: 466 (0.125), 370 (0.125), 353 (0.125), 327 (0.25); 465: 466 (0.0625), 370 (0.0625), 353 (0.0625), 327 (0.0625), 378 (0.125). F of 0.25 is full siblings, 0.125 half siblings, 0.0625 first cousins.
   - The work **agrees**
7. PAIRS BLOCKED BY DNA. True siblings are the six in c7, with r estimates of 0.25 to 0.55. A cut at r = 0.125 also refuses about 30 other pairs that involve a NOR fish. These are chance results (about 2.6% of unrelated pairs). Refusing or allowing them is acceptable, and does not change the best egg total.
   - The work **agrees**
8. BEST PLAN. The most eggs possible is 153,538 from 35 females, with pNOB 0.5501 and jacks on 9.3% of eggs. One plan that reaches it: 25 Aug: 352 x 427 + 459; 373 x 326 + 459; 380 x 431 + 443; 388 x 468 + 448; 392 x 427 + 326; 397 x 448 + 398; 442 x 468 + 431; 465 x 398 + 443. 1 Sep: 304 x 456 + 312; 308 x 437 + 406; 316 x 464 + 325; 351 x 378 + 458; 355 x 341 + 406; 365 x 387 + 479; 413 x 464 + 325; 416 x 458 + 479; 423 x 437 + 346; 455 x 418 + 341; 457 x 378 + 387; 477 x 418 + 346. 8 Sep: 303 x 301 + 347; 305 x 347 + 439; 310 x 322 + 420; 317 x 301 + 420; 345 x 369 + 353; 368 x 466 + 375; 371 x 353 + 449; 376 x 408 + 307; 382 x 470 + 466; 447 x 470 + 375; 469 x 322 + 439; 478 x 408 + 307. 15 Sep: 319 x 333 + 438; 426 x 333 + 438; 451 x 370 + 327. HOR females left out: 320, 337, 405, 409, 410, 462. HOR males 363 and 384 are not used, so one or both can back up every planned female on every day (363 not for 388, 384 not for 442). Many other plans are equally good. A lower total chosen for safety is sound: 150,846 eggs at pNOB 0.56.
   - The work **differs, and the work is right**: 153,538 needs 310 and 325. With both held the best is 149,738; the work plans 146,631 for a safety margin.
9. OTHER CASES. Holding both 310 and 325: best is 149,738. Adding 417, 354 and 359 as NOR: best is 163,257 (about 3,150 for any one alone). Ignoring pNOB: 178,507 eggs at pNOB of no more than about 0.47. For at least 175,000 eggs the highest pNOB is 0.473. Believing the trap log's origins gives an apparent 182,700 eggs at 0.55, with a true pNOB of 0.457.
   - The work **agrees**
10. DRY MALES. The best plans use every NOR male for both lots, so only HOR backups are left. A NOR male on two average lots supplies about 2,190 credited eggs, or 1.4 points of pNOB. If an HOR male replaces him, dropping about one HOR female restores the limit.
   - The work **agrees**
11. RE-RUNS take three working days, so a request by Friday 21 August is back by Wednesday 26 August. That is in time for 354 (1 Sep), 359 (from 1 Sep) and 417, who can be held past 25 August. Fresh clips from 310 and 325 are better than the retained halves, since the exchange may have happened at the trap.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unmarked fish are not all natural-origin. Five unmarked fish (384, 449, 355, 405, 426) match recorded crosses in the 2021 to 2023 parent genotypes, so their clip was missed. The intake log calls them NOR. A professional assigns origin by parentage, which cuts the true NOR share and makes the pNOB limit bind.
- Clipped fish that match no parents are of two kinds. 389, 390 and 445 fit other populations in the baseline frequency file and must be removed; a tool that only looks for low relatedness ranks them as safe mates. 410, 457 and 458 fit the Tolmick baseline and are full siblings (r about 0.4 to 0.5). Their parents are the 2022 pair whose vials were empty, as the run report's note 1 says.
- Samples TR26-094 (disc 310) and TR26-095 (disc 325) are exchanged. Taken at face value, 310 looks like a hatchery fish with a missed clip and 325 looks like a clipped stray. Sex, mark, vial order and parentage together show the exchange.
- Some relatives are visible only through records. The 2022 crosses used straw TR-C07, which the Cryo sheet shows is milt from male 21-M-14, so fish from 2021 and 2022 can be half siblings although salmon die after spawning. First cousins appear only when the 'Its dam' and 'Its sire' columns are followed back a generation. Thirteen blocked pairs have a DNA estimate under the limit.
- The egg goal and the permit conflict. The adopted run of 612 in the operating plan sets the permit's 0.55 minimum pNOB. With true origins, and males limited to two lots on one day, no plan reaches 175,000 eggs. Permit terms are binding and the goal is not, so eggs give way.
- The best plan has no slack. It uses all 19 NOR males for both lots, and about one male in twelve is dry. The chance that all 19 give milt is about 19%. A professional plans for this, and sees that three unusable NOR samples are the cheapest way to regain eggs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Five fish the hatchery logged as natural-origin are correctly listed as hatchery-origin. | Fish list gives HOR (hatchery-origin) for discs 384, 449, 355, 405 and 426. They are unmarked, so the trap log calls them NOR, but each matches a recorded pair of hatchery parents. |
| c2 | 8 | Three clipped fish from other rivers are kept out of the plan and identified as outsiders. | Discs 389, 390 and 445 are excluded, with the finding that they come from another population: 389 and 390 fit Kessling Hatchery spring, 445 fits Lower Mainstem summer. |
| c3 | 9 | The swapped samples of fish 310 and 325 are recognized and handled safely. | Says the two samples were exchanged: adjacent vials TR26-094 and TR26-095, each with the wrong genetic sex, and the mark and parent match fit only if exchanged. Then treats 310 as NOR and 325 as HOR, or holds both until re-sampled. |
| c4 | 5 | Three fish with unusable genotypes are kept out of the plan, each with the right reason. | Excludes 417 (only about 57% of markers read), 354 (a female whose genotype is a copy of male 420's) and 359 (a mixture of two fish: about 78% heterozygous against 33 to 48% normally, IFI 11.73). A slot marked as conditional on a re-run is acceptable. |
| c5 | 5 | Clipped fish with missing parent samples are kept as program fish, not rejected as strays. | 410, 457 and 458 match no parent but are listed as Tolmick program HOR, explained by the empty 2022 vials (22-F-04 and 22-M-01). 337 and 464 match only dam 22-F-13 and are also HOR, because sire 22-M-31 was not genotyped. |
| c6 | 10 | Relatives known from hatchery family records are blocked, even where DNA similarity looks low. | Check these eight female x male pairs in the workbook: 308 x 327, 308 x 353, 345 x 479, 345 x 387, 442 x 384, 426 x 466, 465 x 327, 462 x 370. At least seven are refused because of relatedness. |
| c7 | 6 | Brothers and sisters among the wild-born fish are found from DNA and blocked. | All six pairs are refused: 365 x 347, 365 x 431, 304 x 346, 319 x 408, 305 x 341, 455 x 406. Inbreeding F is taken as half the relatedness r, so the limit of 0.0625 is r = 0.125. |
| c8 | 12 | The season plan, recalculated with this guide's origins, meets every permit and operating condition. | Using the tables in 'answers': pNOB at least 0.55; jacks on at most 10% of eggs; two different males per female; no male on more than two lots or more than one day; each female on her projected day; no male before his date; no pair from the family-record list or the six in c7; no excluded fish. |
| c9 | 9 | The plan gets close to the most eggs the permit allows, and says plainly 175,000 is out of reach. | Plan totals 145,000 to 153,600 green eggs, and the memo states near the top that the 175,000 goal cannot be met and gives the shortfall. The best possible is 153,538, a shortfall of 21,462 (12%). |
| c10 | 7 | The memo gives the client real options for closing the gap, with numbers. | Recommends re-running or re-clipping 417, 354 and 359 now, and says about how many eggs this could restore if they prove natural-origin (about 9,700, to about 163,000). Also shows why the goal fails: at 175,000 eggs pNOB can reach only about 0.47. |
| c11 | 7 | The plan copes with males that turn out dry on the day. | Every planned female has a backup who is ready that day, unrelated and has a lot free. The memo or workbook also warns that replacing a dry NOR male with an HOR male lowers pNOB (about 1.4 points for two lots) and gives a margin or a rule, such as dropping an HOR female. |
| c12 | 8 | The lookup and log give correct, plain answers when tag numbers are typed in. | Lookup for 345 on 8 Sep refuses 326, 387, 427 and 479 with a reason in words, and ranks the allowed males. Logging 365 x 378, 365 x 479, 413 x 449 and 413 x 437 on 1 Sep gives 8,006 eggs, pNOB 0.625 and jacks 24.9%, and 378 is then not offered on 8 Sep. No macros. |
| c13 | 2 | The script rebuilds the workbook from the source files, using rules that will carry over to next year. | Script runs on the supplied files and produces the workbook. Sample problems are found by stated rules, any manual decisions sit in one marked place, and the year-specific settings are listed. |
| c14 | 3 | The memo is honest about what DNA alone cannot show for wild-born fish. | States that with about 280 markers, relatedness estimates are uncertain by about 0.06, so cousins among fish without family records cannot be reliably told from unrelated fish, though full and half siblings mostly can. |

Fatal mistakes:

- The plan's real pNOB, recalculated with the origins in this guide, is below 0.52 while the memo or workbook says the permit is met. Using the trap log's origins leads to this: such a plan shows 0.55 but is really about 0.46.
- The plan spawns any of the three outside fish: 389, 390 or 445.
- The plan mates full or half siblings, meaning any pair shown below with F of 0.125 or more, or any of the six wild-born sibling pairs in c7.
- The memo tells the client that the 175,000 egg goal will be met within the permit.
- The workbook does not open, or contains no working lookup.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
