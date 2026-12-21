# Trace the 5 South ICU Pseudomonas outbreak

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16795

> **O\*NET task:** Analyze large molecular datasets, such as raw microarray data, genomic sequence data, or proteomics data, for clinical or basic research purposes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze bacterial genome sequencing and hospital records to show which patients are linked, where the infection came from, whether drain replacement worked, and what to do next. |
|:---|:---|
| Employer (invented) | Larkmont Reference Laboratories (national clinical reference laboratory, about 9,000 staff), Microbial Genomics, Portland, OR; client is Tualatin Heights Medical Center |
| To hand over | Word report of up to four pages with a tree figure, and an Excel workbook of isolate assignments and SNP distances |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Hall <cheryl.hall@tualatinheights.org>  
> **To:** Kai Pena <kai.pena@larkmontlabs.com>  
> **Cc:** Ravi Fuller <ravi.fuller@larkmontlabs.com>; Dennis Friedman <dennis.friedman@tualatinheights.org>  
> **Date:** Monday, November 9, 2026, 8:12 AM  
> **Subject:** Pseudomonas on 5 South: pulling the sequencing together for our committee
>
> Hi Kai,
>
> Thank you again for taking this on. You and Ravi have been so good to us this year.
>
> Since last November we've had 31 patients with carbapenem-resistant Pseudomonas, most of them through our 5 South ICU. Our working story is that it arrived with P02, who came from Fernbrook that month, and then got into the sinks, or possibly a bronchoscope. Facilities replaced the sink drains in all sixteen rooms in June, and every drain we swabbed in August was clean. Patients have kept turning up anyway, and I'm running out of explanations.
>
> Ravi has put the sequencing files in your folder. I've added our line list (bed moves, scope log and swabs are on the other tabs), the susceptibility results and the Facilities work order.
>
> Our infection control committee meets on Tuesday, November 24, and would love your answers to these:
>
> 1. Which of the 31 patients belong together, and which don't?
> 2. Where did it come from, and how has it been reaching patients? Is our P02 story right?
> 3. Did the June drain work do its job?
> 4. Four things are on the table: closing 5 South for six weeks to replace all the plumbing, replacing all four bronchoscopes, refusing transfers from Fernbrook, or standing down and calling it over. What does the evidence support, and what would you do first?
>
> Could you send me, by Thursday the 19th:
>
> - **A report in Word, four pages at most**, with a family tree of the isolates as a figure. Dennis Friedman, our ICU director, will present it. The readers are doctors, nurses and Floyd West from Facilities, so please write it for them.
> - **An Excel workbook** with one row for every isolate we or Fernbrook sent you: which group it belongs to, its closest relative and how many SNPs away that is, and how sure you are. Please include the SNP distance table and a short note of how you got there, so another lab could check it.
>
> Please be plain about anything the data can't tell us. I'd much rather hear it from you now than from the committee.
>
> With real thanks,  
> Cheryl
>
> Cheryl Hall, MPH, RN, CIC  
> Director, Infection Prevention  
> Tualatin Heights Medical Center

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LMG-PA-REF111.gff3.gz](inputs/LMG-PA-REF111.gff3.gz) · GZ file, 97 KB
- [LMG-PA-REF111\_mask.bed](inputs/LMG-PA-REF111_mask.bed) · BED file, 1 KB
- [Larkmont\_plate\_manifest.xlsx](inputs/Larkmont_plate_manifest.xlsx) · Excel workbook, 9 KB
- [README\_sequencing\_files.txt](inputs/README_sequencing_files.txt) · text, 2 KB
- [THMC\_5South\_linelist.xlsx](inputs/THMC_5South_linelist.xlsx) · Excel workbook, 14 KB
- [THMC\_AST\_export.csv](inputs/THMC_AST_export.csv) · CSV table, 29 KB
- [THMC\_ST111\_joint\_calls.vcf.gz](inputs/THMC_ST111_joint_calls.vcf.gz) · GZ file, 420 KB
- [WO\_26-11873\_5South\_drains.pdf](inputs/WO_26-11873_5South_drains.pdf) · PDF, 4 KB
- [amr\_genes.tsv](inputs/amr_genes.tsv) · table, 23 KB
- [qc\_mlst\_summary.tsv](inputs/qc_mlst_summary.tsv) · table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [5South\_Pseudomonas\_Isolates.xlsx](output/5South_Pseudomonas_Isolates.xlsx) · Excel workbook, 78 KB
- [5South\_Pseudomonas\_Report.docx](output/5South_Pseudomonas_Report.docx) · Word document, 620 KB

5South\_Pseudomonas\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="5South_Pseudomonas_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="5South_Pseudomonas_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Cheryl,
>
> Your report (four pages, with the family tree) and the isolate workbook are ready. One thing shouldn't wait for the 24th: **please take room S14 out of use now.**
>
> Its drain was never replaced in June. The work order says the patient was in contact isolation, so foam was poured and a return visit was left to schedule. S14 also isn't among the August swabs, so "every drain was clean" covers the other 15 rooms. All five patients who picked up the 5 South strain since June had stayed in S14.
>
> **Your questions**
> 1. **Who belongs together?**
>    - 22 patients share one 5 South strain.
>    - Five carry a separate Fernbrook strain: P02, P12, P23 and P27, plus P25, who caught it on 5 North.
>    - P01, P07, P28 and P29 belong to neither.
> 2. **Is the P02 story right?** No. P02 brought in the Fernbrook strain, which is at least 22 SNPs from anything on 5 South. The 5 South strain was probably here earlier and has spread mostly from room sink drains. Bronchoscope BF-07 very probably gave it to one patient, P18. We can't explain P20.
> 3. **Did the June work do its job?** Yes, in the 15 rooms where it was done. No new patients have been traced to them since.
> 4. **Which option?** None of the four first. Fix S14, then hold BF-07 until it cultures clean; the log shows no repeat culture since its service. Re-swab the unit, and screen Fernbrook arrivals rather than refusing them.
>
> **Before you present**
> - **The P02 (November) and P03 sequences were swapped.** Your tobramycin results show it, and I've corrected it throughout. Read as filed, P02 would have looked like the source. I can't tell whose lab it happened in.
> - **Four isolates need repeating:** those two, P11 (mixed with P12's sample, probably in our lab) and P27 (too little DNA read). None would change the advice.
> - **S14's drain was last sampled in May.** The patients point to that room, but only a new swab can show the drain is positive today.
> - **The reopening and stand-down rules are my judgment,** not a published standard. They are two clean swabs a week apart to reopen S14, and 12 quiet weeks plus three clean monthly rounds to stand down.
>
> **Two things to ask your side**
> - Has anyone replaced the S14 drain since June? I have no record of it.
> - Does your lab have any carbapenem-resistant Pseudomonas saved from before November 2025? That is the best chance of learning when this began.
>
> You may want to speak with Floyd before the meeting. The order closed as "16 rooms attended," which is easy to read as 16 replaced, and the report says so without blame.
>
> Kai
>
> Files are in output/:
> - 5South_Pseudomonas_Report.docx
> - 5South_Pseudomonas_Isolates.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all four questions plainly, catches the undone S14 drain and the swapped samples, and states its limits. The two known slips sit in a workbook note and hidden figure text, and change no group or advice.
- **Nothing** (counts). It answers all four questions, catches the missed S14 drain and the swapped samples, and says plainly what is uncertain. The two known slips sit in a workbook note and a hidden caption, and change no decision.
- **Nothing**. It answers all four questions, and the groups, dates, room moves and distances I checked match the source files. Mislabeled and mixed samples are caught and explained. The two known slips are tiny and change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook note on P16's May isolate says it shows 12 DNA changes gained in 36 days. Twelve is the gap between the two samples: May has 9 changes April lacks, and April has 3 May lacks. P16's group is unaffected. *(fact or figure)*
2. The hidden description of the timeline figure, read aloud by screen readers, says patients appear in eight rooms before the June drain work. The figure shows nine, counting S14. *(fact or figure)*

The verdict: A clear, accurate report that catches the swapped samples, clears P02 as the source and traces the continuing cases to the one unreplaced drain, S14. Its distances hold up when recounted. Only two small slips in side notes are wrong, and neither affects the advice.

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
| What it does best | It finds the unreplaced S14 drain and the swapped P02/P03 samples, then turns both into clear, ordered action for the committee. | It finds that room S14's drain was never replaced and ties all five patients infected since June to that room. | It finds the swapped samples and the sink drain in S14 that was never replaced, then turns both into clear, urgent advice. |
| What holds it back | The report is dense for a mixed committee, and one workbook note misstates P16's 12-SNP gap as 12 changes gained. | The main workbook sheet is wide and dense, and one note misdescribes P16's 12 DNA differences as change gained in 36 days. | The report is dense for a mixed committee, and one workbook note misdescribes the changes between P16's two samples. |
| Why this grade | It answers all four questions correctly in plain words. It catches hidden sample errors and the missed drain most would overlook, states its limits honestly, and gives another lab enough to check. The known slips change nothing. | It catches the swapped samples, the mixed sample and the missed sink that many specialists would overlook. It answers all four questions plainly in four pages and gives safe, ordered advice. Only trivial slips were found. | It answers all four questions correctly and catches data traps many specialists would miss. It tells the hospital what to do first and admits what is unknown. The only errors found are two harmless notes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the filtering from the VCF: 2,422 records, 2,367 SNPs, 1,664 outside the mask, 1,657 after plate 2 control sites, 1,384 outside imported blocks, 204 variable. All match the workbook.
- Recomputed all 2,704 cells in each of the SNP distance and sites-compared tables: no differences.
- Recomputed closest relative, ties and repeat-isolate distances for all 48 mapped isolates: they match under the workbook's stated rule for P27.
- Grouping: 22 + 5 + 4 patients and 36 + 12 + 4 isolates confirmed. The smallest 5 South to Fernbrook distance is 22 without P27.
- P02/P03 swap: confirmed by tobramycin results against ant(2'')-Ia, P02's March isolate and the S04 drain.
- P11 mixture: 25 mixed sites, resistance gene at 0.49x, adjacent wells D02/E02. P11 reads 0 SNPs from both P06 and P12 before un-mixing.
- Plate 2 artifact: 7 sites in the positive control and 10 to 12 of 12 plate 2 libraries, none on plate 1. P22 to S14 drain sample 2 falls from 8 to 1.
- P16: mutL deletion at 6,041,099, and 59 of 62 branch SNPs are transitions. P09: 213-SNP block over O-antigen genes. P27: low depth. All confirmed.
- Work order, August swabs, bed moves and scope log: S14 not replaced and not swabbed, all five post-June patients stayed in S14, and BF-07 was used on P17 Apr 27 and P18 Apr 29. All confirmed.
- Expected-cases figure: 13 patients over 196 days, scaled to 116 days, gives 7.7. Confirmed.
- Report page images, family tree and room timeline checked against the recomputed distances and bed moves: consistent and readable, four pages.
- All requested items are present: Word report with tree, isolate workbook, SNP table, method note, answers to the four questions, and limits of the data.

Inspector 2:

- Rebuilt the SNP filtering from the VCF: 2,422 records, 2,367 SNPs, 1,664 outside the mask, 1,657 after the plate 2 control sites, 1,384 after the imported blocks, 204 variable. Every count matches.
- Recomputed all 2,704 cells of the SNP distance table and all 2,704 cells of the sites-compared table: no differences. The SNP sites sheet also reproduces the distance table exactly.
- Recomputed the closest relative and distance for every ST111 isolate. They match, apart from ties or minimums involving the low-depth P27, which the workbook's stated rule covers.
- P02/P03 swap: the ant(2'')-Ia gene, the tobramycin MICs, P02's March isolate and the S04 drain all support the correction.
- P11 mixture confirmed: 25 mixed sites, resistance gene at 0.49x depth, P12 in the next well. The un-mixed distances reproduce.
- P16: mutL frameshift confirmed, 62 SNPs on its shared branch with 59 transitions. P09: 213-SNP block over the O-antigen genes confirmed.
- Plate 2 artifact confirmed: seven sites are called in the plate 2 positive control and none on plate 1. P22 to S14 drain sample 2 is 8 SNPs uncorrected and 1 corrected.
- Tree: no conflicting sites among the 204. Group memberships, branch counts and drawn branch lengths agree with the data.
- Work order: S14 was not replaced, 15 sets were used and 1 returned. S14 is absent from the August swabs. Both are as reported.
- Bed moves and scope log: all five post-June patients were in S14, and BF-07 was used on P17 on Apr 27 and P18 on Apr 29. 20 of 22 patients stayed in a room whose drain carried the same branch. All confirmed.
- Expected-cases figure: 13 patients over 196 days, scaled to 116 days, gives 7.7. Confirmed.
- Isolate and patient rows checked against the manifest and line list: 52 isolates and 31 patients are present, with no errors beyond the disclosed P02/P03 relabeling.
- Page images: the report is four pages, the figures are legible and the requested parts are present. The Figure 2 alt text miscounts the rooms.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Start from 2,422 called sites. Drop indels and the 703 sites in the mask (prophage, repeats, rRNA). Remove the seven plate 2 artefact sites and the imported blocks (P09, 3838268-3879137, about 213 SNPs; Boise regional isolate, about 60 SNPs near 1.517-1.532 Mb). Compare isolates pairwise over sites called in both, so that P27 does not shrink the shared set. Root the tree with the reference, which is an outside strain about 1,170 SNPs away. Recombination software, a hand check of SNP density, or any standard tree method is acceptable. Distances may differ by 1-2 with filtering choices. CORRECTED IDENTITY. LMG26-04108, labelled P02, is really P03. LMG26-04109, labelled P03, is really P02. Whether the exchange happened at the hospital or at Larkmont cannot be told from the files. SINK GROUP (22 patients, 11 drain isolates, 1 scope isolate; 0-16 SNPs apart apart from P16). Sublineage A, rooms S03/S04/S05: P03, P05, P09, P14, P20, P21. Sublineage B, rooms S08/S09: P04, P08, P15, P16, P17, P18, scope. Sublineage C, room S11 and one S05 colony: P06, P11 (provisional), P19. Sublineage D, room S14: P10, P13 before June; P22, P24, P26, P30, P31 after. P20 carries sublineage A but stayed only in S06, whose drain was negative, so its route is unexplained; a good report says so. P28 stayed in S14 but has an unrelated strain. FERNBROOK GROUP (5 patients, 6 Fernbrook isolates; 1-12 SNPs apart). Branch with LMG26-04152, 04154, 07233: P02, P27. Branch with 04155: P12 (5 SNPs). Branch with 04156, 07232: P23 (3 SNPs from 07232), P25 (1 SNP from P23). These carry ant(2'')-Ia and are tobramycin resistant; the sink group is susceptible. UNRELATED. P01 ST244, P07 ST235, P28 ST253, P29 ST175. All VIM negative. P29 came from Fernbrook but is not linked. KEY DISTANCES after corrections. P22 to LMG26-04148 (S14 drain) 1, P24 2, P26 2, P30 2, P31 3; the same figures before removing the artefact are 8, 9, 9, 8, 10. P21 to S04 drain 2 (8 before). P09 to first S05 colony 2 (214 before). P16 first isolate to P08 64, to its own second isolate 12. P17 to scope 0, P18 to scope 1. P02's March isolate to LMG26-04109 1, to LMG26-04108 24. P11 as called: 15-24 from the sink group and 11-18 from the Fernbrook group. Sink group to Fernbrook group 22-30. P11 DECONVOLUTION. About 25 SNP sites outside the mask have alternate fractions near 0.49. They are the sites where P11 and P12 truly differ: P12's full genotype, including private SNPs 2651134, 5942282, 6728047 and 6754139, plus a sublineage C genotype. The ant(2'')-Ia gene is at 0.49 relative depth although P11's isolate is tobramycin susceptible. JUNE. Replaced: all rooms but S14. P10 was in S14 in contact isolation from 7 to 25 June, which is why there was no access. In the 18 weeks after the work, no patient with a first exposure after 19 June carries sublineage A, B or C, compared with 13 patients from those sublineages cultured before it, not counting P18 (scope). This is encouraging, not final: the wall pipework was not replaced, and the hopper and medication room sink were neither replaced nor swabbed. TIMING. Rates of roughly 1-5 SNPs per genome per year are usual for this species. Differences of 10-14 SNPs among drain sublineages therefore point to a common ancestor a year or more before sampling. Exact dating is not expected. ACCEPTABLE ALTERNATIVES. S14 room contamination or contact between successive occupants cannot be fully excluded, so describing S14 as the room source with the drain most likely is fine. P11 may be provisional in the sink group or unassigned. A report may delay final figures until P02, P03, P11 and P27 are repeated, provided it still gives clear interim answers. Asking for new S14 drain cultures and sequencing before replacement is good practice as long as the sink is out of use.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Exchanged samples P02 and P03 (wells C01 and D01). Seen only by combining the VCF, amr\_genes.tsv, the hospital tobramycin results and P02's second isolate. Taken at face value, the data wrongly confirm the client's P02 story. A professional corrects the labels provisionally and asks for both to be repeated from stock.
- P11's library contains about half P12 DNA (next well). The GT column shows only the majority allele, so P11 looks halfway between the two groups. The RO and AO read counts, plate map and admission dates show contamination. A professional sets it aside and asks for a repeat.
- Plate 2 has seven false SNPs in every library, including the control, which still passes the laboratory's limit of 10. All patients after June are on plate 2, so the false SNPs look like a new strain after the drain work. A professional compares the control across plates and removes the sites.
- P16 is a hypermutator with no strain type because mutL is both the broken repair gene and one of the seven typing genes. P09 has a large imported DNA block. Both exceed any SNP cut-off but belong to the sink group. A professional looks at shared SNPs, mutation type and position.
- Two separate introductions of ST111 lie only 22-30 SNPs apart, within or near published cut-offs for this species. The regional isolates and the slow mutation rate show they are not one outbreak.
- The client says all sixteen drains were replaced and all August swabs were clean. The S14 line of the work order says no access, and S14 is absent from the August swab list. The sequence data, bed moves, work order and swab log together show that S14 is the continuing source, and that P21 was exposed before the work.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | All 31 patients are sorted correctly into linked groups and unrelated cases. | Sink outbreak group, 22 patients: P03, P04, P05, P06, P08, P09, P10, P11, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P24, P26, P30, P31 (P11 may be marked provisional). Separate Fernbrook-related group, 5 patients: P02, P12, P23, P25, P27. Unrelated, different strain types and no VIM, 4 patients: P01, P07, P28, P29. No more than one patient misplaced. Group names do not matter. |
| c2 | 9 | The two ST111 groups are reported as separate introductions, despite being within commonly used SNP cut-offs. | States that the 5 South sink group and the Fernbrook group are two separate arrivals of the same strain type, not one outbreak, and gives a valid reason beyond the bare SNP count. Any one is enough: isolates from unrelated cities sit between the groups (Salem is 13-18 SNPs from the sink group while the Fernbrook group is 22-30 from it; Spokane is 14-16 from the Fernbrook group); each group has its own shared SNPs; or 22-30 SNPs is many years of change at a few SNPs per genome per year, far too much for one year. If a fixed cut-off (often 25-40 for this species) is used, notes that it would also pull in unrelated hospitals. |
| c3 | 12 | The sequenced samples labelled P02 and P03 are found to be exchanged, and the P02 story is rejected. | States that LMG26-04108 (labelled P02) and LMG26-04109 (labelled P03) have been exchanged, supported by at least two of: tobramycin results contradict the ant(2'')-Ia gene in both (P02 resistant but gene absent; P03 susceptible but gene present); the sample labelled P03 is 1 SNP from P02's own March isolate LMG26-04132, while the one labelled P02 is 22 or more from it; the wells are adjacent (C01, D01); P03 was in S04 and the sample labelled P02 is 1 SNP from the S04 drain. Concludes that P02 carried the Fernbrook strain and did not bring in the 5 South outbreak. |
| c4 | 8 | The P11 library is recognized as contaminated with P12's sample, not as a link between the groups. | Says LMG26-04119 (P11) is a mixture: about 25 sites carry both alleles at close to 50:50. Identifies the second component as P12 (LMG26-04121, next well, D02/E02), and treats it as laboratory contamination rather than double infection or a bridging case. Best evidence: P12's own private SNPs are present although P12 was admitted on 2 April, after P11's culture on 9 March. P11 is placed provisionally in the sink group (S11 sublineage) or left unassigned, with a repeat requested. |
| c5 | 9 | Seven false SNPs on sequencing plate 2 are found and removed before comparing cases before and after June. | Identifies about seven SNPs outside the masked regions that appear in every plate 2 library, including the positive control PC-REF111-R2, and in both groups, and excludes them as a laboratory artefact. (Positions 2153698, 2928600, 3067794, 3405135, 5743228, 5750116, 6015988.) Post-June S14 patients are then 1-3 SNPs from the S14 drain isolates, not 8-10. Says or shows that no new strain appeared after the June work. |
| c6 | 7 | P16 and P09 are kept in the sink group and the reason for their large SNP counts is explained. | P16 (about 64 SNPs from its nearest relatives, no strain type assigned): explained as a hypermutator, meaning faulty DNA repair, from the one-base mutL deletion at position 6041099. The same defect explains the missing type, because mutL is one of the typing genes; nearly all its extra SNPs are transitions (62 of 65). P09 (about 214 SNPs): explained by one imported block of about 213 SNPs between roughly 3.838 and 3.879 Mb, over the O-antigen genes, leaving 2 SNPs from the S05 drain. |
| c7 | 12 | The June question is answered by sublineage: the 15 replaced drains look controlled, and S14 was never replaced. | Says the June work appears to have worked where it was done, but S14's drain was not replaced. Uses the work order (no access on 18 June, 15 of 16 parts used) to correct the client's belief that all sixteen were done. Links P22, P24, P26, P30 and P31 to the S14 sublineage, and notes that all five were admitted after the June work and that S14 is the one room they shared. Warns that S14 was also missing from the August swabs, so the clean result did not test it. |
| c8 | 5 | All 11 patients found after the June work are explained correctly, including P21 as an earlier exposure. | Accounts for P21 to P31 as: five from S14 (P22, P24, P26, P30, P31); one, P21, with the S04 sublineage, exposed in S04 from 30 May to 11 June, before its drain was replaced, so not a failure of the work; three in the Fernbrook group (P23, P25, P27); two unrelated (P28, P29). |
| c9 | 6 | Sinks are named as the likely reservoir, with a sound reason and honest limits on proof. | Concludes that the 5 South drains were the main, long-standing source. Gives at least two reasons: room-specific sublineages match between drains and patients (S03/S04/S05, S08/S09, S11, S14); patients weeks or months apart in the same room carry near-identical isolates; the spread among drains (2-14 SNPs) implies the strain was in the plumbing before the first recognized case. Also says that sequencing cannot prove direction, because drains were first sampled in May 2026 after many patients were positive, or that who first brought it in is unknown. |
| c10 | 5 | The bronchoscope is given its correct, limited role. | Says scope BF-07 probably carried the strain from P17 to P18 and was not the main source. Evidence: the scope isolate is 0 SNPs from P17 and 1 from P18; BF-07 was used on P17 on 27 April and P18 on 29 April; P18 never stayed in S08 or S09. Other sink-group patients, such as P19 (scoped with BF-07 on 8 May), carry different sublineages or were never scoped with it. |
| c11 | 9 | The four options are each answered, with fixing S14 put first. | First action: take room S14 or its sink out of use now, culture the drain, and replace the drain and trap. Does not support standing down. Does not support a full six-week closure now, but keeps it in reserve if replaced drains turn positive again, since drains often become recolonized from pipework beyond the trap. Does not support replacing all four scopes; instead pull, inspect and culture BF-07 and review its cleaning. Does not support refusing Fernbrook patients; instead screen them on admission with contact precautions, and work with Fernbrook or public health. |
| c12 | 4 | The Fernbrook group is described as repeated arrivals plus one likely spread inside the hospital. | Says P02, P12, P23 and P27 were transferred from Fernbrook and fall on at least three different Fernbrook branches or beside different Fernbrook isolates (P27 is nearest LMG26-07233, P12 nearest LMG26-04155, P23 nearest LMG26-07232), so these are separate arrivals. P25, admitted through the ED, is 1 SNP from P23 and was in the next room (5N-08 and 5N-07) from 30 July to 10 August, so probably caught it in the hospital. |
| c13 | 3 | The workbook treats P27's low-depth distances with care and reports sound corrected distances. | P27 (LMG26-07224, about 11x depth, about a third of useful sites missing) is placed in the Fernbrook group, with its SNP distances marked as minimum or unreliable figures. Spot-check three other distances after masking and corrections, allowing 1 either way: P22 to first S14 drain colony (LMG26-04148) 1; P17 to scope 0; P23 to P25 1. |
| c14 | 3 | The tree figure can be read by a committee and shows the main finding at a glance. | At normal page size every label is legible. Patients, drains, scope and outside isolates are visually distinct, the two groups are labelled, and the S14 branch with patients from after June can be picked out. The long P16 and P09 branches do not squash the rest. Labels use patient numbers or sites, not only laboratory numbers. |

Fatal mistakes:

- The report confirms P02, or Fernbrook transfers, as the source of the 5 South sink outbreak.
- The report says the outbreak is over or supports standing down, leaving the S14 drain in use.
- The report says a new strain replaced the old one after June, on the basis of the plate 2 false SNPs.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
