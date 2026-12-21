# Write a genotype caller for melon lines

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16789

> **O\*NET task:** Design and apply bioinformatics algorithms including unsupervised and supervised machine learning, dynamic programming, or graphic algorithms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a hidden Markov model program that turns low-depth sequencing counts into parental genotype calls for 91 melon breeding lines, and deliver the calls and a results workbook. |
|:---|:---|
| Employer (invented) | Gila Basin Agricultural Laboratories, Phoenix, AZ |
| To hand over | Python program, R/qtl genotype CSV and Excel results workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dr. Aisha Edwards, Dome Valley Seed Company, Yuma, AZ  
> **To:** Emeka Padilla, Bioinformatics, Gila Basin Agricultural Laboratories, Phoenix, AZ <e.padilla@gilabasinaglabs.com>  
> **Cc:** Joyce Sorensen, Client Services <j.sorensen@gilabasinaglabs.com>  
> **Date:** Monday, November 9, 2026  
> **Subject:** Order GB-26-4471: parental genotype calls for the DVR melon population
>
> Dear Mr. Padilla,
>
> Thank you for the ddRAD data on our DV-1187 x MR-44 recombinant inbred lines, which your laboratory released to us on November 2. We would now like to commission the second stage of the order: parental genotype calls for every line.
>
> The read depth is too low to call each marker by itself, and the sliding-window calls we made here produced many false double crossovers. We therefore ask that you write a hidden Markov model caller and run it on this population. Our specification, MB-014, sets out the marker rules, the calling method, the line checks and the file layouts.
>
> Please deliver three files:
>
> 1. `call_parents.py`, the calling program. We will run it ourselves on next year's population, which will arrive in the same file formats.
> 2. `DVR_genotypes.csv`, the genotype calls in R/qtl format.
> 3. `DVR_RIL_report.xlsx`, the workbook of line results, breakpoints, trait loci and markers.
>
> Kimberly Johnston will load the genotypes for QTL mapping. I will use the trait loci sheet to choose lines for the February trial at Yuma, and our seed room begins pulling packets on November 23. I would be grateful to have the files by Friday, November 20.
>
> I have attached:
>
> - `GB-26-4471_melon_RIL_ddRAD.vcf.gz`: your variant calls for the plate
> - `DVR_sample_sheet.xlsx`: wells, entries, generations and parents
> - `CmDV_2.1_recombination_map.csv`: genetic map anchors on our assembly
> - `trait_loci.csv`: the six loci we are selecting on
> - `MB-014_genotype_delivery_spec_r3.docx`: the specification
>
> Yours sincerely,
>
> Aisha Edwards, Ph.D.  
> Director of Molecular Breeding  
> Dome Valley Seed Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CmDV\_2.1\_recombination\_map.csv](inputs/CmDV_2.1_recombination_map.csv) · CSV table, 4 KB
- [DVR\_sample\_sheet.xlsx](inputs/DVR_sample_sheet.xlsx) · Excel workbook, 11 KB
- [GB-26-4471\_melon\_RIL\_ddRAD.vcf.gz](inputs/GB-26-4471_melon_RIL_ddRAD.vcf.gz) · GZ file, 244 KB
- [MB-014\_genotype\_delivery\_spec\_r3.docx](inputs/MB-014_genotype_delivery_spec_r3.docx) · Word document, 38 KB
- [trait\_loci.csv](inputs/trait_loci.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [call\_parents.py](output/call_parents.py) · Python code, 33 KB
- [DVR\_genotypes.csv](output/DVR_genotypes.csv) · CSV table, 256 KB
- [DVR\_RIL\_report.xlsx](output/DVR_RIL_report.xlsx) · Excel workbook, 248 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Dr. Edwards,
>
> The three files for order GB-26-4471 are ready. Of the 91 recombinant inbred lines, 87 have genotype calls at 1,341 markers, and 3.5% of those calls are dashes. The F1 control reads H throughout, apart from dashes at 10 markers.
>
> **Lines that need attention**
>
> | Line | Status | Detail |
> |---|---|---|
> | DVR-012, DVR-050, DVR-083 | FAILED | Depth is 0.05–0.11 reads per marker. The DNA was 1.9–2.6 ng/µL, and your sheet says DVR-050 has no tissue left. |
> | DVR-061 | OFF-TYPE | 41.9% H at good depth, in long blocks. This looks like a recent outcross rather than leftover heterozygosity. |
> | DVR-037 and DVR-038 | DUPLICATE | They agree at all 1,215 markers called in both. They sat in neighboring wells (B05 and C05), and the data cannot show which entry is correct. Please re-test both from seed before using either; for mapping, keep only one. |
>
> **Choosing lines for February**
> - No line is homozygous favorable at all six loci. DVR-045 has five and lacks only powdery mildew resistance (QPm-5.1).
> - Twenty-one lines have four. Among them, DVR-030, DVR-056 and DVR-063 carry all three disease and aphid resistances.
> - DVR-062, DVR-066 and DVR-073 also have four, each with a dash at one locus, so any of them could prove to have five.
>
> **Misplaced contigs**
> - I removed 12 markers in six places. Their reads contradict their neighbors and fit another chromosome. The Markers sheet shows where each one links.
> - Three thinly read markers on chromosome 2 were kept. Their support is weak, but nothing contradicts their position.
>
> **Accuracy**
> - I tested the program on three simulated populations with your map, generations and read depths. About 0.14% of calls were wrong.
> - It reported about 10% fewer breakpoints than were really there, mainly because closely spaced crossovers are missed at this depth. Please treat the breakpoint counts as slightly low.
>
> **Choices I made where MB-014 is silent**
> - The F1 is decoded with F2 settings. With F1 settings the model could only return H, and the control would test nothing.
> - Duplicates are sought only among lines that are neither FAILED nor OFF-TYPE.
> - The Markers sheet has four extra columns of linkage evidence.
>
> **For Ms. Johnston**
> - I had no copy of R here, so the genotype file has not been loaded in `read.cross`.
> - R/qtl treats A/H/B data as an F2 intercross unless told otherwise, so the cross type must be set for selfed lines.
> - Seven pairs of markers share a position at two decimals; `jittermap` separates them.
>
> **For next year's population**  
> The usage and model settings are in the header of `call_parents.py`. It also ran correctly on a simulated two-plate set of 180 lines from mixed generations. Add `--prefix` to change "DVR" in the file names.
>
> Files are in output/:
> - call_parents.py
> - DVR_genotypes.csv
> - DVR_RIL_report.xlsx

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

- **Nothing**. The program ran cleanly on the supplied data and reproduced both files. Markers, line checks and trait table follow the specification. The mistyped example command is harmless because the correct usage line sits directly above it.
- **Nothing** (counts). The program runs on the supplied data and reproduces both delivered files exactly, following the client's rules. The one fault is a mistyped example command in the notes; the correct usage line sits directly above it.
- **Nothing**. The program ran cleanly and reproduced the delivered genotype file exactly. The files follow the client's specification. The mistyped example command is harmless, because the correct usage line sits directly above it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The worked example command in the program's header ends its continued lines with two backslashes instead of one, so it fails when copied from the file into a terminal. The one-line usage pattern just above it is correct and works. *(does not work)*

The verdict: The program runs cleanly and reproduces the delivered genotype file, and the line checks, breakpoints and trait results hold up. It also catches two misplaced markers that are easy to miss. The only fault is an example command that fails when copied.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The calling model fits selfed lines of each generation exactly, finds twelve misplaced markers with evidence, and reproduces the delivered genotype file when rerun. | It finds the misplaced contigs soundly, testing each marker against the rest of the genome, and models repeated selfing exactly for each line's generation. | The caller models selfing by generation exactly, finds all misplaced contig markers with linkage evidence, and reproduces both delivered data files when rerun. |
| What holds it back | The copy-paste example command in the program header fails, and no short note points the client to the failed, off-type and duplicate lines. | No short note tells the client the main findings, such as the failed, off-type and duplicate lines or that no line carries all six favorable loci. | The example command in the program header has doubled backslashes and fails if pasted, and no short note summarises the findings for the breeder. |
| Why this grade | All three files follow the client's specification, and the program ran cleanly in seconds and reproduced the genotype file. It handles the hard parts, misplaced markers and mixed generations, better than most would. The only slip is trivial. | The program ran cleanly in seconds and reproduced the delivered genotype file exactly. All three files follow the specification, the hard steps are handled with real skill, and the only confirmed fault is a mistyped example command. | All three files follow the specification and the program reruns cleanly in seconds with identical results. Bad markers, failed, off-type and duplicate lines are caught. The only slip found is a harmless typing error in an example command. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs on the supplied files and reproduces the delivered results exactly. It follows the customer's specification, removes the misplaced markers, flags problem lines correctly, and states its limits openly.
- **Nothing** (counts). The program runs cleanly on the client's files and reproduces the delivered genotype file exactly. All requested sheets are there, the rules were followed, and problem lines, misplaced markers and limits are plainly explained.
- **Nothing**. The program runs and reproduces both delivered files. They follow the specification, the trait results match the message, and failed, duplicate and suspect lines are clearly flagged. Mapping and line selection can start now.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs cleanly, reproduces both delivered files exactly and follows the specification. Failed, off-type and duplicate lines, misplaced markers and the best line for the trial are all correctly identified, and the covering message is accurate. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The caller follows the specification, reruns to the same genotype file in seconds, and correctly finds misplaced contigs that neighbor-only checks would miss. | The calling program follows the specification closely, runs in seconds, reproduces the delivered genotypes exactly, and soundly finds wrongly placed contigs. | The program reruns cleanly, reproduces the genotype file exactly, and finds misplaced contigs by testing linkage across the whole genome, not just nearby markers. |
| What holds it back | The genotype file was never loaded in R/qtl, so Ms. Johnston must confirm loading and set the cross type herself. | The genotype file was never loaded in R/qtl, and the exact cross-type setting for selfed lines is left for the client to work out. | The genotype file was never loaded in R/qtl, and the three weakly supported chromosome 2 markers are mentioned but not named. |
| Why this grade | All three files match the specification and the program reruns cleanly. Problem lines are correctly flagged, accuracy was tested on simulated data, and the message tells the breeder which lines to consider and what to distrust. | All three files match the specification and the program reproduces the genotype file. Problem lines and misplaced markers are caught with evidence, accuracy was tested by simulation, and the message gives direct help choosing trial lines. | All three files follow the specification and the program reproduces its own results. Bad samples, duplicates and misplaced markers are caught and explained. The message helps choose trial lines and is honest about error rates and untested steps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran call\_parents.py on the supplied inputs: ran in about 9 s; genotype CSV is byte-identical and all four workbook sheets match the delivered ones
- Recomputed the informative-marker rules separately: 1,353 informative sites, same set as the submission; 12 removed leaves 1,341
- Checked linkage evidence for every informative marker: the 12 removed all have strongly or clearly negative LOD at their own position and link elsewhere; no retained marker has a negative own-position LOD; the three weak chr 2 markers are as the message describes
- Checked each parent well separately: all four wells match their labelled parent, no swap
- Simulated three populations with the real map, generations and depths: 0.15% wrong calls and 10% fewer breakpoints, in line with the message's 0.14% and about 10%
- Line status: 3 FAILED, 1 OFF-TYPE (41.9% H in long blocks), DVR-037/DVR-038 duplicates (1,215 of 1,215), 85 PASS, F1 H throughout with 10 dashes; all agree with the MB-014 rules and the message
- Recomputed every trait locus call from the genotype file and flanking markers: 0 mismatches; DVR-045 has five, 21 lines have four, and the named lines are correct
- Breakpoints: 1,934 rows; counts per line match the Lines sheet and interval sizes recompute exactly
- Genotype CSV layout: R/qtl csv header rows, map order, only A/H/B/- codes, 3.5% dashes, seven marker pairs sharing a position; not loaded in R/qtl because the package was not available
- Ran the program with an uncompressed VCF, no F1 control, a new nested output folder, --prefix, and a sample sheet split over two plates: all ran correctly
- Viewed the page images supplied: legible, no cut-off or overlapping content

Inspector 2:

- Ran call\_parents.py on the supplied inputs: it finished in about 10 s, the genotype CSV was byte-identical to the one submitted, and every workbook cell matched
- Applied the MB-014 marker rules independently: 1,353 informative markers, 12 removed as misplaced, 1,341 retained; IDs, cM values and rejection reasons all agree
- Checked the misplaced markers: the 12 sit in six places with strongly negative LOD at their own positions; no retained marker links better elsewhere, and the three weak chromosome 2 markers are as described
- Wrote a separate HMM (Viterbi plus forward-backward, selfing transitions by generation): 1 call differed out of about 116,700, and all 1,934 breakpoints were identical
- Checked the Lines sheet: depths, FAILED (3), OFF-TYPE (DVR-061, 41.9% H), DUPLICATE (037/038, 1,215 of 1,215 markers agree) and the F1 control (all H, 10 dashes) are correct; the next closest pair agrees at only 80%
- Rebuilt the Trait loci sheet from the flanking markers: every call, REC, dash, favorable count and the sort order are correct; the line picks named in the message are correct
- Checked the R/qtl CSV layout: header rows, map order, codes, 87 lines, 3.5% dashes and seven tied positions are as stated (the qtl package was not available, so read.cross was not run)
- Repeated the accuracy simulation three times with my own simulator: 0.15-0.16% wrong calls and 10-11% fewer breakpoints, which supports the claims in the message
- Ran the program on an uncompressed VCF with shuffled samples, missing AD fields, a two-sheet plate layout, no F1 control and a new output folder: it ran correctly and gave the same genotypes
- Viewed a sample of the workbook page images (Lines and Breakpoints sheets): readable, with no overlaps or cut-off data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Informative markers: 1,353 of 2,094 VCF sites (2,062 are PASS), from the MB-014 section 2 rule applied to pooled parent wells A01+H06 (DV-1187) and B01+G12 (MR-44).
   - The work **agrees**
2. Misplaced markers to remove: 10, which show no linkage to their neighbors but strong linkage to another chromosome: S02\_19004393, S02\_19364888, S02\_19389729, S04\_7454667, S04\_7568134, S06\_31529687, S08\_5156029, S08\_5321011, S11\_26597294, S12\_8114922. This leaves 1,343 retained markers (per chromosome 1-12: 138, 100, 120, 125, 101, 140, 95, 106, 90, 96, 126, 106).
   - The work **differs, and the work is right**: It also removes S02\_19421280 and S12\_8144034, which contradict their neighbors and link to chromosomes 9 and 6.
3. FAILED lines (mean depth below 0.20): DVR-012 (0.05), DVR-083 (0.10), DVR-050 (0.11). The next lowest line is about 0.76 and the RIL median is about 1.84.
   - The work **agrees**
4. OFF-TYPE line: DVR-061, about 42% H (next highest line about 13-14%). The genotype CSV therefore holds 87 lines, and the F1 control reads H at essentially every marker.
   - The work **agrees**
5. DUPLICATE pair: DVR-037 and DVR-038, effectively 100% agreement. No other pair exceeds about 81%.
   - The work **agrees**
6. Overall calls in the 87 lines: about 48% A, 2-3% H, 49% B, with about 3.5% no call. Breakpoints about 1,950 in total (roughly 1,850-2,050 depending on error rate and transition settings), median about 22 per line, range about 11-35. Totals far above this mean false double crossovers.
   - The work **agrees**
7. Trait loci, calls at flanking markers (approximate, plus or minus 2): QPm-5.1 36 A/43 B; QFw-9.1 49 A/33 B; QAg-2.1 42 A/43 B; QSsc-3.2 44 A/42 B; QNet-6.1 38 A/44 B; QFf-11.1 36 A/41 B; the rest are H, REC or dash.
   - The work **agrees**
8. Top line for selection: DVR-045 is the only line homozygous for the favorable parent at 5 of 6 loci (it misses QPm-5.1, where it is A). No line has all 6, and about 21 lines have 4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
