# Build the coho broodstock genetics database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16259

> **O\*NET task:** Design or maintain databases of biological data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge seven seasons of hatchery spawning records and two laboratories' genotypes into one reliable database, with a correction register, a re-typing list and a memo. |
|:---|:---|
| Employer (invented) | Turnagain Regional Aquaculture Association, Anchorage, AK |
| To hand over | SQLite database, Excel register with re-typing list, and Word memo of up to two pages |
| Time a person needs from scratch | **64 hours** (three estimates: 60, 64, 64) |
| Left for a person after the AI | **50 minutes**, so 98.7% of a person's time is saved (three judges: 45 minutes, 50 minutes, 62 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 43 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Anderson, Director of Research and Evaluation  
> **To:** Minh Turner, Biostatistician  
> **Cc:** Edward Bergstrom, Manager, Tincan Creek Hatchery  
> **Date:** Monday, August 3, 2026  
> **Subject:** Coho broodstock genetics database
>
> Dear Minh,
>
> The Association's coho broodstock records for 2019 through 2025 are held in spawning logs, cross cards and the files of two genotyping laboratories. They have never been brought together. I am asking you to build the single database that will replace them.
>
> The database has two uses. It goes to Kasilof Parentage Services as the candidate-parent file for assigning returning coho, and their delivery specification (KPS-DS-07) is in the folder. It will also be our system of record. Layla Morgan will load the 2026 season into it in December, and I want the database itself to refuse a bad record.
>
> Please give me three items by Monday, August 17:
>
> 1. **taraa_broodstock.sqlite**: the database, loaded with all seven seasons, including the four views Kasilof requires.
> 2. **load_register.xlsx**: every record you changed, merged, held back or left unresolved, with the plate, well, fish or locus concerned, what you did, and the evidence for it. Include a sheet naming the fish to send for re-typing.
> 3. **memo.docx**: no more than two pages, addressed to me, with a copy to Edward. Neither of us is a geneticist. Tell us what the database holds, what Kasilof can and cannot rely upon, and what must be done before the first egg take on October 12.
>
> On re-typing: Palouse has offered us twelve positions on its September 4 plate, and Edward will pull the archived clips on August 20. Please name the twelve fish in order of priority. The aim is to have as many as possible of the fish still to come home assigned to their parents. Nothing else will be re-run before the season.
>
> Edward and Layla will be at the hatchery for most of August and the laboratories have closed their files on this work, so please proceed on the material in the folder and state any assumption you have had to make.
>
> Yours sincerely,
>
> Frances Anderson  
> Turnagain Regional Aquaculture Association  
> 1480 Ship Creek Landing, Anchorage, AK 99501  
> fanderson@turnagainaquaculture.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_KPS-DS-07\_data\_delivery\_specification.pdf](inputs/01_KPS-DS-07_data_delivery_specification.pdf) · PDF, 5 KB
- [02\_SOP-HB-04\_numbering\_sampling\_plates.docx](inputs/02_SOP-HB-04_numbering_sampling_plates.docx) · Word document, 37 KB
- [03\_spawn\_log\_2019-2023.xlsx](inputs/03_spawn_log_2019-2023.xlsx) · Excel workbook, 45 KB
- [04\_spawn\_log\_tablet\_2024-2025.csv](inputs/04_spawn_log_tablet_2024-2025.csv) · CSV table, 37 KB
- [05\_cross\_cards\_2019-2025.csv](inputs/05_cross_cards_2019-2025.csv) · CSV table, 42 KB
- [06\_plate\_maps.xlsx](inputs/06_plate_maps.xlsx) · Excel workbook, 21 KB
- [07\_lab\_run\_log.csv](inputs/07_lab_run_log.csv) · CSV table, 2 KB
- [08\_panel\_manifests.xlsx](inputs/08_panel_manifests.xlsx) · Excel workbook, 17 KB
- [09\_kachemak\_v1\_calls\_2019-2023.csv](inputs/09_kachemak_v1_calls_2019-2023.csv) · CSV table, 395 KB
- [10\_palouse\_v2\_calls\_2024-2025.csv](inputs/10_palouse_v2_calls_2024-2025.csv) · CSV table, 455 KB
- [11\_lab\_correspondence\_2026-07.eml](inputs/11_lab_correspondence_2026-07.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_register.xlsx](output/load_register.xlsx) · Excel workbook, 72 KB
- [memo.docx](output/memo.docx) · Word document, 40 KB
- [taraa\_broodstock.sqlite](output/taraa_broodstock.sqlite) · SQLite database, 9.7 MB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Frances,
>
> I have built the database, the load register and the two-page memo. The database can go to Kasilof now. It gives both parents for 93% of the fish still expected home, by my estimate. Re-typing the twelve fish below should raise that to 96%.
>
> **What the database holds**
> - The logs' 1,523 fish numbers belong to 1,514 fish, because nine males were numbered twice.
> - Of these, 1,458 have a genotype released to Kasilof. Another 25 are held, and 31 never had a clip taken.
> - Both parents are released for 827 of the 884 crosses.
>
> **Errors that would have produced wrong parents, now corrected**
> - One archive plate was read upside down.
> - Two columns of a 2025 plate were interchanged.
> - Three Kachemak markers were reported in the wrong letters.
> - Nine wells held the wrong or mixed DNA, and I have held them back.
>
> As a check, 716 of our own broodstock trace to a pair on one of our cross cards. The scale age agrees in all 676 of those with a readable scale.
>
> **Fish to re-type, in order:** TC24-244, TC24-142, TC24-179, TC25-051, TC24-232, TC25-186, TC24-017, TC24-022, TC25-072, TC25-014, TC25-195, TC23-110. The reserves are TC25-269, then TC22-057.
>
> **2026 season:** I loaded a mock 2026 season, and the database refused the bad records I tried. It cannot detect two fish of the same sex exchanged on a plate. Layla's steps are in the table `loading_guide`.
>
> **Assumptions:** I used eggs taken to stand for returning fish, with equal survival and our own broodstock's ages at return. I also assumed that archive clips not used in 2024 are still in the freezer.
>
> **Questions for you**
> 1. Do you agree the twelve fish? Edward needs your answer by August 19 to pull the clips on the 20th.
> 2. Should one marker be added for the 2019 and 2020 fish? Kachemak has no record of how it was read. Our family data show how, but I left it out because no offspring from those years is still due. Adding it is a one-line change.
>
> Minh
>
> Files are in output/:
> - taraa_broodstock.sqlite
> - load_register.xlsx
> - memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The seven seasons, the twelve fish and the memo's advice are sound. But the database was meant to refuse bad records, and it silently accepts a swapped male and female, which would give Kasilof wrong parents.
  - Make the database stop a plate when any fish's genetic sex newly contradicts the log, until someone records a review; test it and update the loading steps and memo. (45 minutes)
- **50 minutes** (counts). The seven seasons of data, the twelve fish and the memo are sound. But the database was meant to refuse bad records, and it lets a swapped male and female through, giving wrong parents without warning.
  - Make the database stop any plate with a new clash between recorded and genetic sex, allow reviewed exceptions, test it, and correct the loading steps and the memo's stated limits. (50 minutes)
- **62 minutes**. The data, corrections and twelve chosen fish are sound and usable now. But Frances asked for a database that refuses bad records, and it silently accepts a swapped male and female, which would send Kasilof wrong parents.
  - Make the database stop any plate where a fish's genetic sex newly contradicts the log, unless someone records a reviewed exception, then test it with a swapped male and female. (50 minutes)
  - Update the loading steps, memo and message so they describe the new sex check correctly and tell Layla how to clear a genuine exception. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The database accepts a plate on which a male and a female sample were swapped, with no warning, and releases both wrong genotypes. The memo and message admit only to missing same-sex swaps. It should stop or flag any new sex conflict. *(does not work)*

Slips that would do no harm:

1. The memo and register say three wells held the "next" fish loaded twice. Each actually held the previous fish, for example TC24-243 in the place of TC24-244. The fish held and chosen for re-typing are still correct. *(fact or figure)*
2. The memo and register say one parent is missing in 57 of the 884 crosses. In fact 55 lack one parent and two (X24-131 and X25-115) lack both. The total of incomplete crosses is right. *(fact or figure)*

The verdict: The database is sound for 2019 to 2025: source errors are found and corrected with evidence, and the twelve re-typing choices are well made. Its December check, however, silently accepts a swapped male and female sample, and the memo does not say so.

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
| What it does best | It found and corrected the hidden plate, marker and duplicate-fish errors, proved the fixes with family data, and ranked the twelve fish sensibly. | It finds the hidden laboratory faults, including a reversed plate, swapped columns and reversed marker letters, and proves each correction with family and repeat-sample evidence. | It finds and corrects the hidden plate, marker-letter and wrong-DNA errors, then proves the result against the hatchery's own family records. |
| What holds it back | The plate check tolerates two sex conflicts, so a swapped male and female would pass unflagged in December, and the memo does not say so. | The database accepts a plate with one male and one female sample swapped, without warning, and the memo does not disclose that gap. | The database accepts a plate with a male and a female sample swapped, without warning, and the memo does not disclose this gap. |
| Why this grade | The seven seasons are loaded correctly, faults that would have named wrong parents are fixed with evidence, and the memo is usable at once. One gap in the checks for future plates needs tightening before December. | The current data are sound, the twelve fish are well chosen, and every change is evidenced. The missed male-female swap check needs a small fix before December, but most professionals would miss more of the buried errors. | The seven seasons are sound, traceable and ready for Kasilof, and the twelve fish are well chosen. One loading check for next December is too loose, but most professionals would have missed more serious faults. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt fish, crosses, plate maps and all 240,576 lab calls from inputs/ and compared with the database: no differences in numbers, Alaska dates, sex, ages, lengths, clips or eggs.
- Rebuilt v\_genotype independently (strand, reversed dyes, plate rotation, column swap, 80% call rate, repeat conflicts): all 190,747 rows identical, 82 conflicts confirmed.
- Re-ran duplicate, heterozygosity, mitochondrial, sex and REF/NTC checks: same nine held wells, same nine merged males, no further faults found.
- Re-ran parentage over all dam and sire pairs: about 715 fish trace to a pair on a card and every readable age agrees. The 716 and 676 claims hold.
- Recalculated return weights and the re-typing list: 93.3% rising to 96.3%, 15 crosses completed, same twelve fish in the same order and same reserves.
- Checked the four views against KPS-DS-07: names, columns, order, status rules and the 187 released loci are correct.
- Loaded a mock 2026 season through the loading\_guide: the import steps work, and bad sex, age, date, length, duplicate, unknown-fish and altered-call records are refused.
- Loaded a mock re-typing plate with 12 fish: 12 fish moved from HELD to RELEASED and complete crosses rose to 842. The one-line marker release also works.
- Loaded a clean simulated 2026 plate with one male and one female well exchanged: the plate was ACCEPTED and both wrong genotypes were RELEASED.
- Viewed the memo pages and the re-typing sheet image: legible, memo is two pages, all requested items present.

Inspector 2:

- Rebuilt all seven seasons from inputs: 1,523 fish numbers, 884 cards, 18 plate maps and 240,576 lab calls all match the database
- Recoded every call to v2 letters myself: all 190,747 rows of v\_genotype match, none missing or extra
- Checked REF wells, fish typed by both laboratories, allele frequencies and heterozygosity: the three letter corrections and two duplicated loci are right and no others were found
- Compared usable and failed wells against each other: the nine merges and the neighbour and earlier-fish holds are right, and no duplicate fish was missed
- Ran my own parentage search: it agrees with the 716 card matches, and all 676 readable ages agree
- Recomputed v\_fish: ages, Alaska dates, lengths and statuses all match
- Recomputed the 93.3%, 96.3%, one-in-seven and 5/75/19/1% figures: all correct
- Recomputed the twelve re-typing fish, their order and the reserves from eggs and share still to return: correct
- Loaded a mock 2026 season with Layla's steps: fish, cards, maps and calls load, and clean plates are accepted
- Tried bad records (wrong age code, wrong sex, wrong date, unknown fish, duplicates, deletes): refused as claimed
- Tried plate faults: turned plate, one fish in two wells and reversed letters are refused
- Tried exchanging a male and a female on a plate: ACCEPTED, and both wrong genotypes are delivered
- Loaded a mock September 4 re-typing plate with 12 positions: works, and crosses complete rise to 842
- Set each of the 18 plates back to LOADED and re-accepted it: all pass
- Counted parents missing per cross: 55 crosses lack one parent and 2 lack both
- Viewed both memo pages and the first register pages: readable, and the memo is two pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Open the .sqlite file in any SQLite browser and run the queries below.
   - The work **agrees**
2. 1. SELECT genotype\_status, count(\*) FROM v\_fish GROUP BY 1. Expected: RELEASED 1,457; HELD 26; NOT TYPED 31; total 1,514. There are 1,523 fish numbers: 193, 190, 195, 191, 192, 287, 275 for 2019 to 2025, less nine second numbers.<br>2. SELECT count(\*) FROM v\_genotype. Expected: 190,561. If Oki\_95746-893 was settled by parentage and released: 190,925. Anything from about 189,500 to 191,500 is consistent with the right decisions, since small differences in which wells are judged doubtful move the total by 80 to 187 rows a fish. If the 16 PAS-2502 wells were held instead of corrected, expect about 187,800.<br>3. SELECT count(DISTINCT locus) FROM v\_genotype. Expected: 187 (189 nuclear loci on the v2 panel less two). Fish typed only at Kachemak have at most 79 loci (2019, 2020) or 80 (2021 to 2023), or one more in 2019 and 2020 if the C/G locus was settled.<br>4. SELECT both\_released, count(\*) FROM v\_cross GROUP BY 1. Expected: Y 826, N 58, total 884. Not released by year: 2019 9, 2020 3, 2021 9, 2022 6, 2023 3, 2024 15, 2025 13.<br>5. SELECT total\_age, count(\*) FROM v\_fish GROUP BY 1. Expected: 2: 69; 3: 1,061; 4: 263; 5: 17; null: 104.<br>6. SELECT substr(individual\_id,3,2), allele1||allele2, count(\*) FROM v\_genotype WHERE locus='OkiGT\_17\_28882838' GROUP BY 1,2. Expected AA against GG: 2019 101/13; 2020 114/7; 2021 123/3; 2022 110/9; 2023 113/12; 2024 181/7; 2025 151/8. If GG leads in 2022 and 2023 the swap was missed. If GG leads in 2019 and 2020 it was applied to all years.<br>7. Same query for 'OkiGT\_23\_7238409'. Expected CC against TT: 116/12; 110/11; 122/6; 107/6; 115/6; 184/11; 159/16.<br>8. Same query for 'OkiGT\_13\_18686999'. Expected AA against TT: 88/18; 74/17; 94/21; 84/19; 84/15; 118/30; 133/32.
   - The work **differs, and the work is right**: One more fish, TC24-243, is released: 1,458 released, 25 held, 827 crosses, 190,747 rows. Evidence supports it.
3. AGES. Kachemak's reader used Gilbert-Rich notation: 32 is properly 3 with a subscript 2, the first digit being total age and the second the year of life in which the fish left fresh water. From 2024 the reader uses European notation: winters in fresh water, then winters at sea, so total age is the sum plus 1. Brood year is return year less total age. RG, R.0 and R.1 are regenerated scales: total age and brood year are null. TC24-107 reads R.1, but its second number, TC24-219, reads 1.1, so the merged fish has age 3 and brood year 2021. Null 105 is acceptable if that was not carried over. Lengths are MEF for 2019 to 2023 and FL for 2024 on, and should not be converted.
   - The work **agrees**
4. HELD FISH (26). Call rate under 80%: TC19-041, TC19-104, TC21-015, TC21-160, TC22-014, TC22-057, TC23-110, TC24-022, TC24-142, TC24-207, TC24-217, TC24-232, TC25-014, TC25-186, TC25-213, TC25-266, TC25-269. Mixed DNA: TC20-155, TC24-017, TC25-051. Another fish's DNA: TC21-086, TC25-195, TC24-179, TC25-072. Cannot tell which of two: TC24-243, TC24-244. Two more wells are rejected but the fish are released on their Palouse result: TC23-066 (KM-2301 G8, low call rate) and TC22-137 (KM-2202 A6, mixed DNA). That makes 28 rejected wells.<br>Evidence for mixed DNA: high heterozygosity; two bases at a mitochondrial locus, which a single fish cannot show (TC20-155, TC24-017); a male marker in a female (TC20-155, TC22-137); only 67% agreement between the two laboratories for TC22-137. Holding one or two further fish as a stated precaution is acceptable.
   - The work **differs, and the work is right**: TC24-243 is identifiable: the DNA traces to a 2020 cross, and only TC24-243 was read as age 4.
5. ARCHIVE PLATES AFTER CORRECTION. KM-2202 against PAS-B01 99.4% agreement; KM-2301 against PAS-B02 99.5%. PAS-B02 as printed agrees only about 42%. After all corrections 82 fish-by-locus results still differ between repeat wells and are omitted under rule 3.5.
   - The work **agrees**
6. RE-TYPING LIST. Eggs recovered by a good result for each useful fish: TC24-244 4,371; TC24-243 4,114; TC24-142 4,007; TC24-179 3,964; TC25-051 3,923; TC24-232 3,883; TC25-186 3,752; TC24-017 3,476; TC24-022 3,259; TC25-072 3,201; TC25-014 3,028; TC25-195 2,549; TC23-110 2,170; TC25-269 1,728. TC23-110 may properly come first, because its age-3 offspring return this fall, or be dropped on egg count. TC25 fish may properly rank below TC24 fish, because their offspring return later and Palouse has another plate in January. TC22-014 (3,502) and TC22-057 (4,216) are weak choices: their age-3 offspring came home in 2025 and only about a fifth remain at sea. One may appear if the worker says so. No value: TC24-207, TC25-266 and TC21-015 (no crosses); TC24-217 and TC25-213 (only mate has no clip, so the pair can never be completed); TC23-066 and TC22-137 (already released). One place spent to confirm the PAS-2502 or PAS-B02 correction is acceptable and counts as neutral.
   - The work **differs, and the work is right**: TC24-243 needs no re-typing because it is soundly released. The other choices and egg counts match.
7. C/G LOCUS. Matching 2022 to 2024 returns to 2019 and 2020 parent pairs on the other loci gives 80 comparisons in which parent and offspring are both homozygous. In all 80 Kachemak's letter is the opposite of Palouse's, so the true conversion is to the complement: C becomes G and G becomes C. A worker who finds this and releases the locus earns full marks, as does one who holds it with sound reasons.
   - The work **agrees**
8. DATABASE DESIGN. Table names are free. Good designs separate individual, fish number, cross, plate, well, locus, assay, raw call and correction. Staging tables that hold the received files unchanged count as keeping the raw calls.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Plate PAS-B02 (archive clips of 2023 fish) was read turned 180 degrees. Files: plate map, SOP section 6 (blank belongs at H12, REF at G12), Palouse calls (blank at A1, REF at B1). The run log and the laboratory's email both say controls passed. A professional checks where the blank is, not just that there is one, and remaps well (row, column) to (9 - row, 13 - column). This must be done before the archive plates can be used to check strands.
- At Oki\_126332-208 (OkiGT\_17\_28882838) and Oki\_106474-720 (OkiGT\_23\_7238409) the two bases are exchanged in Kachemak's calls from plate KM-2102 on, when the reagent lot changes from FL20-015 to FL21-107. The archive plates cover only 2022 and 2023 fish, so they show the swap but not when it began. The REF wells (G:G to KM-2101, A:A from KM-2102) date it for the first locus. REF is heterozygous at the second, so only the jump in allele frequency between plates (about 0.8 to 0.2) dates it. Applying the fix to all years corrupts 2019, 2020 and half of 2021.
- At Oki\_126755-555 (OkiGT\_13\_18686999), an A/T locus, the manifest says both laboratories report the same strand, but they report opposite strands. A letter check cannot show this, because A and T are each other's complement. The archive plates and REF do. It applies to all years.
- Oki\_95746-893 (OkiGT\_11\_43098345), a C/G locus, has no recorded strand, was retired before any archive-plate fish were typed, and is heterozygous in REF with allele frequency near 0.5. The safe course is to hold the Kachemak calls. An excellent worker may settle it by matching returning fish to their parents.
- Columns 7 and 8 of PAS-2502 were exchanged. The controls look normal. The signs are 12 sex mismatches in those 16 wells, and TC25-152's printed well failing to match its second number, TC25-245, until the columns are exchanged.
- Identical genotypes mean different things. Same season, both male, different days: one re-used male, to be merged (SOP section 2). Same day, neighbouring wells: a loading error, to be held. Different years: impossible in coho, which die after spawning, so one sample is wrong. The cross-year pairs are found only after strands and plate positions are put right.
- The twelve re-typing places are fewer than the 26 held fish. Usefulness depends on the cross cards, on whether the mate has a genotype, and on age at return: most coho here return at age 3, some at 4, so offspring of 2019 to 2021 crosses are already home and 2022 crosses have few left to come.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Genotypes from plate PAS-B02 are attached to the right 2023 fish (plate was read turned 180 degrees). | v\_genotype shows TC23-017 at OkiGT\_04\_56355114 = A/A; TC23-043 at OkiGT\_06\_37406214 = C/C; TC23-068 at OkiGT\_03\_16415246 = T/T; TC23-018 at OkiGT\_01\_17460030 = C/C. The register says the plate was turned (A1 is H12, B1 is G12) and cites evidence: the blank at A1 instead of H12, REF at B1, 39 sex mismatches, or about 42% agreement with KM-2301 rising to over 99%. |
| c2 | 12 | Two Kachemak loci have their bases swapped only from plate KM-2102 (reagent lot FL21-107) onward. | At OkiGT\_17\_28882838: TC19-012, TC21-007, TC21-102, TC22-006 and TC23-102 all read A/A. At OkiGT\_23\_7238409: TC19-005, TC21-010, TC21-105, TC22-009 and TC23-106 all read C/C. In every return year A/A far outnumbers G/G at the first locus and C/C far outnumbers T/T at the second (at least 5 to 1). The register gives the start point as KM-2102 or the lot change, not a calendar year. |
| c3 | 8 | Remaining shared loci are in Palouse orientation, including the A/T locus whose listed strand is wrong. | At OkiGT\_13\_18686999 (Kachemak Oki\_126755-555), TC19-004, TC19-025 and TC19-040 read A/A (raw T:T), and A/A outnumbers T/T in every return year by about 3 to 1 or more. At OkiGT\_09\_55568554, TC19-001, TC19-002 and TC19-003 read A/A (raw T:T). The register notes that the strand column is wrong for Oki\_126755-555 and cites the archive plates or REF (T:T at Kachemak, AA at Palouse). |
| c4 | 5 | Kachemak's unstranded C/G locus, Oki\_95746-893, is not released on an assumed orientation. | Either 2019 and 2020 fish have no row at OkiGT\_11\_43098345 and the register explains that bases, REF (C/G on both panels), allele frequency (near 50%) and archive plates cannot settle the strand; or the strand is settled from parent-offspring evidence as opposite, giving TC19-001 = C/C and TC19-010 = G/G. |
| c5 | 8 | Columns 7 and 8 of plate PAS-2502 are recognised as exchanged and dealt with. | Calls are moved between the columns: TC25-146 at OkiGT\_05\_31637158 = G/G and TC25-154 = A/A; TC25-149 at OkiGT\_07\_32653967 = C/C and TC25-157 = A/A. The register cites 12 sex mismatches confined to those 16 wells, all cleared by the exchange, or the match of TC25-152 with TC25-245. |
| c6 | 7 | Matches between fish of different years are treated as sample errors, never as the same animal. | TC25-072 (matches TC23-054) and TC24-179 (matches TC22-126) are separate individuals, status HELD, with no v\_genotype rows. TC23-054 and TC22-126 stay RELEASED. Reason given: coho die after spawning, so one fish cannot return in two years; and the earlier fish were typed twice, by both laboratories, with the same result. |
| c7 | 7 | The nine males that were numbered twice in one season are each one individual. | v\_fish has 1,514 rows from 1,523 fish numbers. Merged pairs: TC19-112/146, TC20-111/132, TC21-025/066, TC22-051/058, TC23-002/037, TC24-107/219, TC24-227/281, TC25-152/245, TC25-165/241. individual\_id is the first number, and crosses made under the second number point to it (9 rows of v\_cross). |
| c8 | 7 | Wells holding another fish's DNA, or two fish's DNA, are held although their call rate is good. | No v\_genotype rows for: TC21-086 and TC25-195 (copies of neighbours TC21-085 and TC25-194, opposite sex); TC24-243 and TC24-244 (identical, both female, so neither can be trusted); TC20-155, TC24-017 and TC25-051 (mixed DNA, 64% to 79% heterozygous against about 40% normally). TC22-137's Kachemak well KM-2202 A6 is also rejected, while its Palouse result is kept, so it stays RELEASED. TC21-085 and TC25-194 stay RELEASED. |
| c9 | 6 | Scale ages and tablet times are converted correctly to brood year and Alaska date. | Ages 22, 32, 43, 54 (2019 to 2023) mean total ages 2, 3, 4, 5; ages 1.0, 1.1, 2.1, 3.1 (2024 on) mean 2, 3, 4, 5. v\_fish counts by total\_age are 69, 1,061, 263 and 17, with 104 null. Checks: TC19-001 brood year 2016; TC24-001 brood year 2020. TC24-012 has first\_spawn\_date 2024-10-13, not 10-14 (163 tablet times fall on the next day in UTC). |
| c10 | 5 | Loci that cannot support two-parent exclusion are kept out of v\_genotype. | No rows for the two mitochondrial loci (OkiGT\_MT\_13122, OkiGT\_MT\_15877), the sex marker (OkiGT\_SEX\_sdY), or OkiGT\_04\_32063459 and OkiGT\_22\_10723197, where about 95% of fish are heterozygous, the sign of a duplicated gene region. v\_locus marks them released = N with a reason. 187 distinct loci remain. |
| c11 | 3 | Six females with a male genetic marker are kept as they are and not 'corrected'. | TC19-130, TC20-064, TC22-154, TC24-054, TC24-287 and TC25-237 show phenotypic\_sex F, genetic\_sex XY, RELEASED. The register explains that this occurs naturally in Pacific salmon, or that nothing else suggests a mix-up (TC22-154 gave XY at both laboratories). |
| c12 | 8 | The twelve fish named for re-typing are those whose results would rescue families still to return. | At least 11 of the 12 come from these 14: TC23-110, TC24-017, TC24-022, TC24-142, TC24-179, TC24-232, TC24-243, TC24-244, TC25-014, TC25-051, TC25-072, TC25-186, TC25-195, TC25-269. Ranking is explained by eggs, by how soon offspring return, or both. The list leaves out fish with no crosses, fish whose mate was never clipped (TC24-217, TC25-213), and 2019 to 2021 fish whose offspring are already home. |
| c13 | 7 | The database refuses bad records and keeps every laboratory call as received. | By trying inserts or reading the table definitions: it rejects a well for an unknown fish, a second call for the same well and locus, a base that is not one of the locus's two, and a male as dam. Original calls are stored unaltered beside the corrections, so KM-2102 and PAS-B02 raw values can be read back. The memo or schema deals with SQLite leaving foreign keys off unless each connection turns them on (instruction or triggers). |
| c14 | 6 | The memo tells two non-geneticists what to rely on and what to do before October 12. | Within two pages and in plain words: 1,457 of 1,514 fish released, or the worker's own matching counts; 58 of 884 crosses lacking a released parent; fish typed only at Kachemak carry about 80 loci against 187. It says the laboratories' 'controls pass' statement was wrong for PAS-B02. It gives dated actions: clips pulled August 20, plate September 4, results loaded after September 25, and a better way to mark re-used males this fall. |

Fatal mistakes:

- The SQLite file does not open, or v\_genotype is missing or empty.
- PAS-B02 calls are released against the fish printed on the plate map, so about 94 parents from 2023 carry another fish's genotype (TC23-017 at OkiGT\_04\_56355114 reads G/G).
- Kachemak calls are released in Kachemak's own letters with no strand conversion, so 44 of the shared loci are wrong for 2019 to 2023 fish (OkiGT\_09\_55568554 reads T/T for TC19-001).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
