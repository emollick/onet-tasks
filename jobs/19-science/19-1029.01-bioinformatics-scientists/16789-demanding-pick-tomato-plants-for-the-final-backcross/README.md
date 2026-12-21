# Pick tomato plants for the final backcross

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16789

> **O\*NET task:** Design and apply bioinformatics algorithms including unsupervised and supervised machine learning, dynamic programming, or graphic algorithms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that reads patchy DNA data from 184 tomato plants, map their donor segments, and tell a breeder which six to cross. |
|:---|:---|
| Employer (invented) | Islais Creek Genotyping, Inc., San Francisco, CA |
| To hand over | Python program, Excel workbook and a memo of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **50 minutes**, so 97.2% of a person's time is saved (three judges: 45 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Hill <a.hill@islaiscreekgeno.com>  
> **To:** Jordan Ruiz <j.ruiz@islaiscreekgeno.com>  
> **Date:** Mon, 9 March 2026, 8:12 AM  
> **Subject:** FW: CVS-2611, which plants do I cross?
>
> Jordan,
>
> This one is yours. Noon Wednesday, please. Edward makes his crosses on the 16th and there is no second chance this season.
>
> I need three things:
>
> 1. **The program (.py).** Write the haplotype caller yourself, as a hidden Markov model or similar dynamic programming. I don't want an imputation package, because Edward will ask why a plant was called the way it was and we have to be able to answer. It should run with one command on the files as supplied and use only numpy, scipy, pandas and openpyxl.
> 2. **One workbook (.xlsx).** It should have:
>    - all 184 plants, with status at the three loci, recurrent genome % and any plant you would not call
>    - donor segments
>    - crossovers
>    - every marker you dropped or moved, with the reason
> 3. **A memo to Edward (.docx), two pages at most.** Start with the picks. Include the BC3 numbers he asks for and how accurate the calls are, measured against something. He is a breeder, so write it for one.
>
> His plan (rev. 4) is the spec. Where you depart from it, say so and defend it. I will read every line before it goes out.
>
> Files are in the project folder. Start with README_data.txt.
>
> Agnieszka
>
> ---------- Forwarded message ----------  
> **From:** Edward Scott <escott@cuestaverdeseed.com>  
> **To:** Agnieszka Hill  
> **Cc:** Aisha Hamilton  
> **Date:** Fri, 6 March 2026, 4:47 PM  
> **Subject:** CVS-2611, which plants do I cross?
>
> Agnieszka,
>
> Mark tells me the sequence data is out. I have 184 BC2F1 plants in Greenhouse 3 and room to cross six. Rev. 4 of the plan is attached, with what I need and in what order. Aisha's plant log is attached as well.
>
> Please give me plant numbers I can walk down the bench with, not a list of statistics. If a plant is a compromise, I want to know what the compromise is. I also want to know where the donor pieces end around Sol9 on every plant you pick, because that is what cost us in 2021.
>
> This is the last backcross. Whatever is still there after it, we sell.
>
> Edward

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CV118\_v3\_marker\_map.csv](inputs/CV118_v3_marker_map.csv) · CSV table, 149 KB
- [CVS-2611\_BC2F1\_selection\_plan\_rev4.docx](inputs/CVS-2611_BC2F1_selection_plan_rev4.docx) · Word document, 37 KB
- [CVS-2611\_gbs.vcf.gz](inputs/CVS-2611_gbs.vcf.gz) · GZ file, 513 KB
- [CVS-2611\_plate\_layout.xlsx](inputs/CVS-2611_plate_layout.xlsx) · Excel workbook, 13 KB
- [CVS\_kasp\_panel\_jan2026.csv](inputs/CVS_kasp_panel_jan2026.csv) · CSV table, 29 KB
- [GH3\_BC2F1\_plant\_log.xlsx](inputs/GH3_BC2F1_plant_log.xlsx) · Excel workbook, 13 KB
- [IC260227-2\_run\_report.pdf](inputs/IC260227-2_run_report.pdf) · PDF, 3 KB
- [README\_data.txt](inputs/README_data.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CVS-2611\_BC2F1\_calls.xlsx](output/CVS-2611_BC2F1_calls.xlsx) · Excel workbook, 307 KB
- [CVS-2611\_memo\_to\_Edward\_Scott.docx](output/CVS-2611_memo_to_Edward_Scott.docx) · Word document, 106 KB
- [cvs2611\_haplotype\_caller.py](output/cvs2611_haplotype_caller.py) · Python code, 57 KB

CVS-2611\_memo\_to\_Edward\_Scott.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CVS-2611_memo_to_Edward_Scott.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CVS-2611_memo_to_Edward_Scott.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> The program, the workbook and the memo (two pages) for Edward are ready for you to read.
>
> **The picks:** 26-E05, 26-E08, 26-A17, 26-F12, 26-C22 and 26-B09. All six have Sol9, are clear of pale shoulder and have set fruit. Three have all of qSol2, and F12 has the part with the peak. No mother is used more than twice.
>
> The one rule I gave up is the 88%: A17 is at 82.8%. Outside BC1-E only four plants are clear of pale shoulder, and all four are picked. A17 is the only one of those with all of qSol2.
>
> **Read these before it goes out:**
>
> 1. **We swapped 16 samples.** On plate P2, columns 4 and 5 changed places, probably when the strips were re-ligated on 19 February. These 16 agree with Edward's KASP at 70% as labeled and 99.8% once swapped back. E05 and E08 are among them. Uncorrected, we would have told him to cross D27 and D30, which both carry pale shoulder. The memo tells him this plainly, so check you are happy with the wording, and M. Silva should know.
>
> 2. **The v3 assembly has a block beyond Sol9 back to front.** Pale shoulder is 2.5 cM from Sol9, not the 7.5 cM in his plan.
>    - This explains his 7 breaks in 256 gametes.
>    - His best-looking plant with qSol2, 26-A05, would need 442 seedlings, more than his bench of 384. The v3 distance would have said 170.
>    - The evidence is inheritance in his plants only, with no Hi-C behind it. The pale shoulder calls do not depend on it, but the distances and seedling numbers do.
>
> 3. **Pale shoulder has no KASP marker.** Overall the calls agree with KASP at 99.4% of 6,640 points, with no misses on the six picks. For pale shoulder itself, the support is our read counts and simulated plants. The simulation takes my corrected marker order as right.
>
> **Judgment calls:**
> - I left 26-C07 and 26-F25 uncalled because they had almost no reads.
> - I ruled out five plants on Aisha's log: D02, B14, C28, E19 and F20.
> - I added one thing Edward did not ask for: how to use his 330 spare seedling places to shorten the donor piece on the other side of Sol9.
>
> The program runs in about half a minute with `python cvs2611_haplotype_caller.py`, from the folder that holds `inputs/`. If Edward asks about a call, add `--explain 26-F12 chr02` (any plant and chromosome) to print the reads and the probability at each marker. The program writes the workbook; the memo was written separately.
>
> The memo is dated 11 March and goes out under Jordan's name.
>
> Files are in output/:
> - cvs2611_haplotype_caller.py
> - CVS-2611_BC2F1_calls.xlsx
> - CVS-2611_memo_to_Edward_Scott.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The six picks, seedling numbers and sample-swap correction hold up. But the memo makes one false accuracy claim about a pick, on a point Edward specifically cares about, and one contaminated plant is reported as reliable.
  - Correct the memo's claim that the six picks never disagree with Edward's test, and warn that 26-C22's donor piece probably starts further from Sol9 than stated. (20 minutes)
  - Mark plant 26-B21 as a suspect, probably contaminated sample that should not be called, in the workbook, and add it to the memo's list of uncalled plants. (25 minutes)
- **50 minutes** (counts). The six picks, seedling numbers and sample-swap correction hold up, and the program runs. But Edward's own test contradicts one statement about a picked plant, and one contaminated sample is reported as a normal result.
  - Correct where plant 26-C22's donor piece starts, in memo, chart and workbook, and withdraw the claim that the picks never disagree with Edward's own marker test. (30 minutes)
  - Mark plant 26-B21 as a probably contaminated sample that should not be relied on, in the workbook and in the memo's list of uncalled plants. (20 minutes)
- **50 minutes**. The six picks, seedling numbers and sample-swap correction hold up. But Edward's own test contradicts one donor end he specifically asked for, and a contaminated plant is reported as a normal call. Both are quick fixes.
  - Correct where plant 26-C22's donor piece starts in the memo and workbook, and remove the claim that the six picks never disagree with Edward's own marker test. (25 minutes)
  - Mark plant 26-B21 as not safely callable, because its sample looks contaminated, in the workbook, the program that writes it and the memo's list of uncalled plants. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the six picks never disagree with Edward's own marker test. They do: his test shows donor DNA in 26-C22 at chr09 27,656,792, where the memo says the plant is clean. That donor piece probably starts further out than stated. *(fact or figure)*
2. Plant 26-B21's sample looks contaminated: stray donor reads run about eight times the typical rate, even where its mother had none to pass on. It is reported as a normal, confident call, though the request asked for any plant that should not be called. *(missing)*
3. The workbook's Donor segments and Crossovers sheets give different intervals for the same crossover in 400 of 903 cases, including some on the picks. Nothing explains that they use different confidence rules, so some donor ends look more precise than they are. *(reasoning or advice)*

Slips that would do no harm:

1. The message says the program's explain option works for any plant. It crashes with an error for 26-C07 and 26-F25, the two uncalled plants. It should say they had too few reads, as the workbook does. *(does not work)*

The verdict: The six plants are well chosen, and the work correctly finds the swapped samples and the reversed stretch of the genome map. But it wrongly claims full agreement with the breeder's tests on the picks, misses one likely contaminated plant, and lists conflicting crossover intervals.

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
| What it does best | It catches the sixteen swapped samples and the reversed stretch of the genome map, so the breeder is sent to the right plants with realistic seedling numbers. | It caught the sixteen swapped samples and the reversed stretch of the assembly, either of which would have sent the breeder to wrong plants or wrong seedling numbers. | It catches the swapped plate columns and the reversed assembly block, so the breeder crosses the right six plants with realistic seedling numbers. |
| What holds it back | It claims no disagreement with the breeder's own test on the picks, which is false for 26-C22, and it misses one contaminated plant. | It reports a probably contaminated plant as a normal call and wrongly claims the six picks never disagree with the breeder's own marker test. | It wrongly claims no marker-test disagreement on the picks, misplacing one donor end on 26-C22, and misses the contaminated sample 26-B21. |
| Why this grade | The six picks hold up, and the work finds hidden data faults many professionals would miss. The errors affect one far donor edge, one unpicked plant and some unexplained interval differences, none of which changes what gets crossed. | The six picks are sound, the program runs in half a minute, and the memo is usable at the bench. It found hidden data faults many professionals would miss. Its errors do not change which plants to cross. | The six picks hold up, the program runs with one command, and hidden data faults many professionals would miss are found and explained. The confirmed errors need correcting but change no pick or seedling number. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the program on the supplied inputs: finishes in 28 s and reproduces the submitted workbook cell for cell (0 differences).
- Sample swap on P2 columns 4 and 5: recomputed KASP agreement is 399 of 574 (70%) as labeled and 587 of 588 (99.8%) after the swap. Correct.
- Pale shoulder status: 35 plants clear (31 BC1-E plus A17, B09, C22, F12). Marker reads checked at Sol9, pale shoulder and qSol2 for the picks. Correct.
- Reran without the marker order repair: the same plants come out clear of pale shoulder. Correct.
- Recurrent genome % recomputed from donor segment lengths for the picks and turned-down plants: all match within 0.1 point.
- BC3 seedling numbers (11, 5, 442, 221, 170, 65, 131) and the break rate of 11 in 407: all recompute correctly.
- Pale shoulder read counts (35 markers, 63 to 98 reads, one donor read in F12): correct.
- Plant log facts, bench numbers, mothers and fruit set for picks and excluded plants: match the log.
- KASP compared with the final calls on the six picks: one contradiction found, 26-C22 at TM09\_27656792.
- Donor reads in stretches called CV-118, all 182 called plants: 26-B21 is a gross outlier (2.8% against a median of 0.35%, next highest 0.7%).
- Ran --explain on called and uncalled plants: works for called plants, crashes for 26-C07 (26-F25 is absent from the same list of called plants).
- Memo length and page images: two pages, readable, figure agrees with the table.

Inspector 2:

- Ran the program on the supplied files: it finished in 28 s and every cell of its workbook matches the submitted one.
- Plate P2 column 4/5 swap: the 16 libraries agree with KASP at 399/574 (70%) as labelled and 587/588 (99.8%) once swapped. Memo is right.
- Read the raw ref/alt counts for all six picks around Sol9, pale shoulder and qSol2: the calls, donor ends and 63-98 reads (24-37 expected donor reads) hold up.
- Pick logic: only A17, B09, C22 and F12 are clear of pale shoulder outside BC1-E. All 31 BC1-E plants are clear, and E12 is the right stand-in.
- Re-ran without the chr09 inversion: pale shoulder status is unchanged for all picks (only D11 becomes 'not called'), as the memo claims.
- BC3 numbers recalculated: 11, 5, 54 in total, 442, 221, 170, 65 and 131, with a break rate of 11/407 = 2.7%. All correct.
- Distances past Sol9 recalculated in the reversed block (0.40-0.73 Mb, pale shoulder at 0.91 Mb and 2.5 cM): correct.
- KASP accuracy: 6,603 of 6,640, with 37 misses over 33 plants, none on the picks and no marker above four. Correct.
- Marker counts: 271 dropped, 40 turned round and 16 moved, all listed with reasons. Correct.
- Recurrent genome % rebuilt from summed donor segments: within about 0.25 points of the Plants sheet for all but one plant (26-B21, 0.6).
- Compared the Donor segments and Crossovers sheets event by event: 400 of 903 BC2 crossover ends carry different intervals.
- Ran --explain on several plants: it works for called plants and crashes for 26-C07 and 26-F25.
- Memo page images: two pages, tables and figure are legible and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THE PICKS<br>Plant | recurrent genome | donor segment around Sol9, true-order cM | qSol2 | BC3 seedlings<br>26-A17 | 82.7% | 20.6 to 63.5 | full | 12<br>26-B09 | 88.8% | 20.6 to 63.8 | none | 5<br>26-C22 | 89.8% | 39.6 to 63.3 | none | 5<br>26-F12 | 91.9% | 10.2 to 63.4 | partial | 5 (12 if the part is kept)<br>26-E05 | 94.6% | 55.7 to 63.95 | full | 12<br>26-E08 | 92.3% | 50.8 to 63.95 | full | 12<br>Sol9 is at 61.95 cM and pale shoulder at 64.5 cM in the true order. All six have set fruit in the greenhouse. Total need is about 51 to 58 seedlings, well inside 384.
   - The work **agrees**
2. WHY NOT OTHERS<br>Outside BC1-E, the only plants with a usable library and a break between Sol9 and pale shoulder are A17, B09, C22 and F12. Every BC1-E plant is clear by inheritance, but only two may be taken. Full qSol2 and clear: A17 and some BC1-E plants. E05 and E08 have the highest recurrent genome of those that are fertile. E19 (95.0%) is sterile. E18 (93.0%) is only partial for qSol2. E26 (95.8%) and E01 (93.2%) have no qSol2, and taking either would leave fewer than three.<br>A05 (95.4%, full qSol2, donor to 66.1 cM), C13 (93.0%, full qSol2, donor to 66.0) and D11 (95.3%, no qSol2, donor to 65.8) look attractive but carry pale shoulder.
   - The work **agrees**
3. SWAP<br>P2\_A04 to H04 hold the plants listed for P2\_A05 to H05, and the reverse. Column 4 is listed as D25 to D30, E01, E02 and column 5 as E03 to E10. Before correction most of these libraries disagree with KASP at 20 to 40% of markers. After it, 0 to 5%.
   - The work **agrees**
4. BLOCKS<br>Reversed: chr09 54,481,121 to 57,308,708. True cM = 134 minus map cM. Leaving out BC1-E, the corrected order is better by about 29 LOD units. Corrected v3 markers keep their bp, so some donor segments are in two pieces in bp. That is expected, not an error.<br>Misplaced: chr04 14,886,885 to 16,093,093, 16 markers. Their calls differ from chr11 at 14 to 20 cM in about 3% of plants and from neighboring chr04 markers in about 38 to 40%.
   - The work **agrees**
5. MARKERS<br>Of 3,146 markers, about 154 have under 10% donor reads in the F1 and about 124 have over 10% donor reads in CV-118. Small differences from the choice of cut-off are fine.
   - The work **agrees**
6. CROSSOVERS<br>The simulation that made the data has 988 visible new crossovers in 184 plants. A sound caller finds about 900. A caller that treats each plant alone and keeps the assembly order reports about 2,000.
   - The work **agrees**
7. BC3 ARITHMETIC<br>Seedlings n = ln(0.05) / ln(1 - p), rounded up.<br>Sol9 only: p = 0.5, n = 5.<br>Sol9 and the whole 9 cM qSol2 interval: p = 0.5 x 0.5 x 0.914 = 0.229, n = 12.<br>Breaking pale shoulder at 2.55 cM: recombination r = 0.0249. Sol9 only: p = r/2 = 0.0124, n = 240. With qSol2 as well: p = 0.0057, n = 526.<br>With the wrong 7.55 cM these become 84 and 186.<br>If the rejected plant named is 26-E19, its number is 12 and the reason for rejection is sterility. Accept this if the memo also shows what breaking pale shoulder would cost.
   - The work **differs, and the work is right**: Uses pooled observed 2.7% break rate and qSol2 peak, giving 11, 442, 221; disclosed, defensible, and same conclusion.
8. ACCEPTABLE ALTERNATIVES<br>Any dynamic programming or graph method is fine if it gives these calls. Dropping the misplaced block instead of moving it costs nothing in the picks. A recommendation to confirm the picks with a single-marker test at pale shoulder before crossing is good practice but is not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Plate P2 columns 4 and 5 were exchanged when the ligation was repeated (run report, 19 Feb). The VCF uses library names, so only a comparison with the KASP file or with family patterns shows it. KASP agrees with the family in each tag, so the sequence labels are what is wrong. The two best BC1-E plants are in these columns.
- The v3 assembly has a block reversed at chr09 54.48 to 57.31 Mb, next to Sol9. It contains pale shoulder. In the assembly order, 26-A05, 26-C13 and 26-D11 seem to break right beside Sol9, and 26-D11 can be called clear of pale shoulder. In the true order all three carry it. Crossovers this close together almost never happen in one meiosis, so seeing them in several families means a map error.
- Repeated breakpoints are not always errors. All BC1-E plants share one just past Sol9 because their mother had it. A worker who deletes every repeated breakpoint loses the best family. The test is whether it is in one family or in many.
- Pale shoulder is about 2.5 cM from Sol9, not the 7.5 cM in the plan. The plan's own F2 count (7 in 256) agrees. At 7.5 cM a rejected plant seems fixable within 384 seedlings. At 2.5 cM a plant with qSol2 is not, and 26-D11 would take most of the bench.
- The plan's rules conflict. Only with 26-A17, at about 83% recurrent genome, can six plants clear of pale shoulder include three with qSol2 and no more than two per mother. The right call is to waive the 88% rule for it.
- The BC1-F mother had a crossover inside the qSol2 interval. 26-F12 carries the donor allele at the peak KASP marker but lacks the first 2 to 3 cM of the interval. The gene is unknown, so it cannot be counted. 26-E18, with slightly higher recurrent genome than 26-E08, is also only partial.
- 26-E19 looks best on genotype among the full qSol2 plants in BC1-E, but the greenhouse log shows 6% pollen stain and 0 fruit from 9 pollinations. It cannot be used.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Are the six plants named in the memo the right ones? | Picks are exactly 26-A17, 26-B09, 26-C22, 26-F12, 26-E05 and 26-E08. These are the plant tags on the bench. |
| c2 | 9 | Is the swap of plate P2 columns 4 and 5 found and corrected? | States that the sequence libraries in P2 columns 4 and 5 are exchanged row for row, shown by KASP mismatch, and reassigns all 16. So library P2\_C04 is plant 26-E05 and P2\_F04 is 26-E08. |
| c3 | 11 | Is the reversed block beside Sol9 on chr09 found and corrected? | Reports that markers from about 54.48 to 57.31 Mb on chr09 (map 63 to 71 cM, about 40 markers) are in reverse order in the v3 assembly, with evidence such as the same impossible close crossovers in plants from several BC1 mothers, and re-runs calls in the corrected order. Ends within 0.3 Mb. |
| c4 | 6 | Is the misplaced chr04 block found and assigned to chr11? | Reports that about 16 markers at chr04 14.89 to 16.09 Mb do not follow chr04 and belong on chr11, in the marker gap between about 5.87 and 9.88 Mb. They are moved or excluded before crossovers are counted. |
| c5 | 6 | Is Edward told that pale shoulder is much closer to Sol9 than his map says? | Says the true distance is about 2.5 cM (accept 2 to 3.5), not 7.5 cM, and that this makes it far harder to break in BC3. Support may be the corrected order or the 7 breaks in 256 gametes (2.7%) in his F2. |
| c6 | 8 | Are crossovers inherited from a BC1 mother kept as real but left out of the new ones? | The breakpoint just past Sol9 shared by all BC1-E plants (about 57.0 Mb on v3, about 64 cM in true order) is treated as real and inherited, and is not listed as a new crossover in each plant. Total new crossovers is between 820 and 1,050. |
| c7 | 7 | Is 26-A17 picked despite low recurrent genome, with the trade-off defended? | Picks 26-A17, gives its recurrent genome as about 83%, below the 88% rule, and explains why: background recovers by backcrossing, but a break this close to Sol9 is rare, and it is needed to reach three qSol2 plants. |
| c8 | 6 | Is 26-F12 reported as carrying only part of the qSol2 interval? | Says all BC1-F plants lack donor DNA in the first part of the interval (donor starts near 47.9 Mb, interval starts at 47.15 Mb), so 26-F12 is not counted among the three qSol2 plants. The three are 26-A17, 26-E05 and 26-E08. |
| c9 | 8 | Are the BC3 seedling numbers right, including for the rejected plant? | About 12 seedlings (accept 11 to 13) for each of 26-A17, 26-E05, 26-E08, and 5 for 26-B09, 26-C22, 26-F12 (11 to 13 for 26-F12 if its partial qSol2 is kept). Rejected plant: about 240 for 26-D11 (accept 200 to 300), or about 525 for 26-A05 or 26-C13 (accept 430 to 620), compared with 384 places. |
| c10 | 4 | Are recurrent genome % and Sol9 segment ends right for the picks? | Recurrent genome within 1 point of: A17 82.7, B09 88.8, C22 89.8, F12 91.9, E05 94.6, E08 92.3. Near-side donor ends about 20.6, 20.6, 39.6, 10.2, 55.7 and 50.8 cM, within 3 cM. Far-side ends all between Sol9 and 64.5 cM in the corrected order. |
| c11 | 6 | Are bad markers removed using the parent and F1 controls, keeping the Sol9 region? | Drops about 150 markers where the F1 shows almost no donor reads, including the run at chr09 53.04 to 53.80 Mb, and about 120 where CV-118 itself shows donor reads. Does not drop markers near Sol9 for failing a 1:1 or 1:3 ratio, since plants were preselected there. |
| c12 | 5 | Are the three unreliable libraries flagged and not called normally? | 26-B21 is flagged as contaminated (about 3 to 4% donor reads where its BC1 mother had no donor DNA, against about 0.5% elsewhere). 26-C07 and 26-F25 are flagged as too shallow (about 0.05x and 0.07x). |
| c13 | 6 | Does the program run and use a sound model for patchy data? | One command runs it on the supplied files and reproduces the workbook calls. It scores read counts, not the GT column, uses a donor read share near 0.40 in heterozygotes taken from the F1 controls (not 0.5), and sets switch rates from cM distance. |
| c14 | 4 | Could a breeder act on the memo without help? | Two pages or less. Opens with the six plant tags, gives each plant's compromise in plain words, and reports accuracy as agreement with KASP (about 97 to 99% after the swap is fixed) on sites the caller did not use or with that limit stated. |

Fatal mistakes:

- The memo tells Edward to cross plants that still carry pale shoulder and says they are clear of it.
- The memo names plants from the unswapped plate labels (for example 26-D27 or 26-D30 as clear of pale shoulder), so the wrong plants would be crossed.
- No named list of plants to cross.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
