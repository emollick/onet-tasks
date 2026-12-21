# Build an offline durum wheat mutant finder

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17712

> **O\*NET task:** Design or implement web-based tools for querying large-scale biological databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a one-file web page that searches a wheat mutant population by gene, line, region or mutation, and answer twelve waiting requests with it. |
|:---|:---|
| Employer (invented) | Cuyamaca Cereal Genetics, Inc., San Diego, CA |
| To hand over | Self-contained HTML search page, Python build script, Excel workbook of twelve answers, and a two-page Word note |
| Time a person needs from scratch | **50 hours** (three estimates: 45, 50, 60) |
| Left for a person after the AI | **38 minutes**, so 98.7% of a person's time is saved (three judges: 30 minutes, 38 minutes, 40 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kelly Fontenot, Director of Data Systems, Cuyamaca Cereal Genetics <k.fontenot@cuyamacacereal.com>  
> **Date:** Friday, December 4, 2026  
> **Subject:** JMP mutant finder: build it, and clear the queue with it
>
> I want the mutant finder built. The breeders and the bench are waiting on you for every lookup in the Jacumba population, and the January crosses will not wait.
>
> The requirements are in DS-REQ-0117. It has been agreed with the users, so build what it says. The data are in the same folder: sequence, gene models, release 3 calls, gene groups, seed stock, and the release notes that explain them. The calls come raw. What each mutation does to its gene is for you to work out.
>
> There are also twelve requests in the queue workbook. Answer them with the finder. I will open it and repeat several of them myself, along with some genes nobody has asked about, and I expect the page and your answers to agree.
>
> Send me four files:
>
> 1. **mutant_finder.html**. The finder, one file, working with the network off.
> 2. **build_finder.py**. The script that makes it from the data files. If it needs more than one file, zip them.
> 3. **request_answers.xlsx**. One sheet with a row per request, giving the answer in plain words that I can forward as it stands, with the line numbers in it. Put longer lists on their own sheets.
> 4. **finder_note.docx**. Two pages at most, for Graciela Dean and me. Say how the finder decides what it calls a knockout, how it gets the number of seeds to sow, and what a user should not conclude from it.
>
> Where a request cannot be met as asked, say so in the answer and give them the best alternative. Mason and Raymond will book greenhouse space on what you write. A wrong line costs us a season, and I would rather tell them no now than in June.
>
> The page has to be fit for people who have never heard of a GFF file. Justin will use it standing up at the crossing meeting with six people looking over his shoulder. If he has to ask you what a column means, it is not finished.
>
> Both the page and the answers on my desk by Thursday the 10th, please.
>
> Kelly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-REQ-0117\_mutant\_finder\_v1.2.docx](inputs/DS-REQ-0117_mutant_finder_v1.2.docx) · Word document, 38 KB
- [JMP\_release\_notes\_r3.pdf](inputs/JMP_release_notes_r3.pdf) · PDF, 5 KB
- [JMP\_seed\_stock\_2026-11-23.xlsx](inputs/JMP_seed_stock_2026-11-23.xlsx) · Excel workbook, 81 KB
- [gene\_groups.csv](inputs/gene_groups.csv) · CSV table, 12 KB
- [jacumba\_v2.1.2\_targets.gff3.gz](inputs/jacumba_v2.1.2_targets.gff3.gz) · GZ file, 57 KB
- [jacumba\_v2.1\_targets.fa.gz](inputs/jacumba_v2.1_targets.fa.gz) · GZ file, 477 KB
- [jmp\_calls\_r3\_2026-11-06.tsv.gz](inputs/jmp_calls_r3_2026-11-06.tsv.gz) · GZ file, 577 KB
- [request\_queue\_2026-12-03.xlsx](inputs/request_queue_2026-12-03.xlsx) · Excel workbook, 6 KB
- [wei\_tran\_VRN-A1\_region.bed](inputs/wei_tran_VRN-A1_region.bed) · BED file, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_finder.py](output/build_finder.py) · Python code, 84 KB
- [finder\_note.docx](output/finder_note.docx) · Word document, 39 KB
- [mutant\_finder.html](output/mutant_finder.html) · web page, 5.2 MB
- [request\_answers.xlsx](output/request_answers.xlsx) · Excel workbook, 29 KB

mutant\_finder.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="mutant_finder.html, page 1" width="300"></a>

finder\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="finder_note.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="finder_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kelly,
>
> The finder is built and all twelve requests are answered from it. I tested it in Chrome with the network off; please try it once on a field laptop, and in Edge, before the crossing meeting.
>
> **Hold these bookings until the requester has read the answer:**
> - **Mason, PPO-A1 (4):** JM1513 is not a knockout. Its change repairs the splice site. Use JM1381.
> - **Justin, GW2-A1 (3):** there are two independent knockouts, not three: JM1000 and JM1084. JM1001 is a sister plant of JM1000 with the same mutation.
> - **Wei, ASN2-A1 (5):** JM1414 is not reliable, because a second form of the gene's message skips its stop. JM0741 is the only one to count on, and it needs a PCR check first.
> - **Wei, NAM-A1 (6):** W112X is JM1231, a real knockout. R203 is most likely our R241, in JM0225, and is not a sure knockout. No line has Q315*.
> - **Dakota, Mlo-1 (8):** JM0725 needs 12 seeds and the store can give 9. Use JM0790 instead.
> - **Raymond, tray (12):** SBE2a, Lpx-1 and Sgp-1 fit in 16 of the 18 cells. GW2 needs 15 and waits.
>
> The other six were met as asked:
> - **Mason, SBE2a (1):** cross JM0661 with JM1073.
> - **Mason, Lpx-1 (2):** start from JM0192. The raw calls also show an Lpx-1 stop in 44 other lines, which is a false call. The finder marks these so nobody grows them.
>
> **Check:** I worked out every mutation effect and seed number a second time with separate code. It disagreed in six cases. I looked at each and kept the finder's version.
>
> **Limits:**
> - Knockouts are predicted from DNA, so every plant still has to be genotyped before crossing.
> - The page does not know about seed drawn after the 23 November count. Rebuild it after each count.
> - The rebuild is one command. I tested it on a made-up release 4.
>
> **Question for you and Graciela:** should destroyed splice sites count as sure knockouts? I kept them apart under "Might be", because DNA alone cannot show how the cell will splice around them. Counting them would move some lines up, such as JM1116 for PPO-A1, at the risk of a wasted season.
>
> Files are in output/:
> - mutant_finder.html
> - build_finder.py
> - request_answers.xlsx
> - finder_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 38 minutes | 3 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The finder works offline, rebuilds identically from its script, and agreed with the answers I repeated. Lines that should be refused are refused, with alternatives. One wrong gene count in the note changes no booking or cross.
- **Nothing** (counts). The finder works offline, rebuilds identically from the data, and matched the answers I repeated. Unsafe requests get a clear no and an alternative. The wrong gene count in the note changes nobody's choice of line or seed number.
- **Nothing**. The search page works, and the answers I compared with it agree, with lines and seed numbers people can book on. The one wrong gene count in the note is background; the page shows correctly which genes have no knockout.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note says the 719 dependable knockout entries are "in 273 genes". They fall in only 221; 273 is the size of the whole panel. The other 52 genes have no knockout to count on, as the finder page itself shows. *(fact or figure)*

The verdict: The finder works, rebuilds identically from its script, and matches all twelve answers, which give sound lines, seed numbers and honest refusals. The only fault found is one wrong gene count in the note, which changes no recommendation.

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
| What it does best | It separates knockouts you can rely on from doubtful ones, catching false calls, paired changes, sister lines and alternative gene forms, with plain reasons. | It separates dependable knockouts from doubtful ones, catching false calls, paired changes, sister plants and already-dead copies, and gives workable seed numbers. | It separates knockouts worth a season from doubtful ones, catching false calls, paired changes and sister lines, with page and answers agreeing. |
| What holds it back | The note says the dependable knockouts fall in 273 genes when they fall in 221, and some workbook answers are long. | The note misstates how many genes have dependable knockouts (273 instead of 221), and some workbook answers are dense blocks of text. | The note wrongly says the dependable knockouts fall in 273 genes when they fall in only 221. |
| Why this grade | The search page works offline, reads clearly and matches the twelve answers. It avoids traps that would waste a season and says no where needed, with alternatives. The only confirmed error is a harmless gene count. | The search page works, reads plainly and agrees with the twelve answers. It avoids the traps that would waste a growing season and says no where needed. The only confirmed slip is one harmless count in the note. | The finder works offline, is readable by non-specialists, and avoids traps that would waste a season. All twelve answers are clear, name lines and seed numbers, and say no where needed. The only slip is one harmless count. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The twelve answers are sound and can be forwarded, and the page rebuilds exactly. But two search-box faults could show the wrong gene at the meeting or hide a real line, so fix them before copies go out.
  - Make changing the '% sure' box search the gene currently typed, not the previous one, then rebuild the page and test it. (10 minutes)
  - Make the search accept a gene and mutation written joined together, as papers do, instead of answering 'Nothing found' when a line exists. (20 minutes)
- **38 minutes** (counts). The twelve answers are sound and can be forwarded now. The search page needs small repairs first, because it can show the wrong gene or deny a real mutant exists, and people book a season on it.
  - Fix the search page so changing the "% sure" box keeps the gene just typed, instead of silently going back to the previous gene's lines. (8 minutes)
  - Make the search accept mutations typed joined to the gene name, such as NAM-A1:W112\*, which now wrongly reports that nothing was found. (15 minutes)
  - Correct the explanation for genes made in one piece, which says a protein missing nearly all its length may work; give the real doubt, a restart further along. (15 minutes)
- **40 minutes**. The twelve answers name sound lines and seed numbers, and the page works well. But the search can silently show the wrong gene or deny a real mutant, which matters when people book seasons on it.
  - Fix the page so changing the '% sure' box keeps the gene just typed, instead of going back to the previous gene; then rebuild and test. (10 minutes)
  - Make the search accept a gene and mutation joined together, such as NAM-A1:W112\* or NAM-A1(W112X), instead of answering 'Nothing found'. (15 minutes)
  - Reword the reason shown for single-piece genes such as TB1 and Rht-1, which wrongly says a protein missing nearly all its length may work. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a user types a new gene and then changes the '% sure' box before pressing Find, the page throws away the typed gene and shows the previous one. It should search what is in the box; someone could read out lines for the wrong gene. *(does not work)*
2. Typing a mutation in the standard joined form, such as NAM-A1:W112\* or NAM-A1(W112X), returns 'Nothing found', though line JM1231 carries it. It works only with a space, so a user pasting from a paper would think a real knockout is absent. *(does not work)*
3. For genes made of a single exon, such as DREB1, TB1 and Rht-1, the page says a protein missing up to 99% of its length 'may work'. It cannot. The real doubt is whether the cell restarts further along, which the page never mentions. *(reasoning or advice)*

Slips that would do no harm:

1. The note says there are 719 dependable knockouts 'in 273 genes'. They fall in 221 genes; 273 is the size of the whole panel, and 52 gene copies have no dependable knockout. *(fact or figure)*
2. Answer 10 says stops were left out because they lie in the last exon. One omitted HKT1;5 A-copy stop, in line JM1460, is not there; it was dropped for sitting 17 bases before the last exon join. The count is still right. *(missing)*

The verdict: All twelve answers are sound, name the right lines and seed numbers, and match the finder. The page itself has two search faults, which can show the wrong gene or miss a real knockout, and gives a misleading reason for early stops in single-exon genes.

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
| What it does best | It catches the traps that would waste a season: false calls, sister plants, repaired splice sites and paired changes, and gives sound seed numbers. | It gets the costly calls right: false stops, sister plants, the repaired splice site, paired changes and seed limits, each with a usable alternative. | It catches the traps that would waste a season: false stops, sister plants, a repaired splice site, skipped exons and seed that cannot be released. |
| What holds it back | The search box fails on joined mutation names like NAM-A1:W112\* and drops a newly typed gene when the confidence figure is changed. | The search box fails on joined forms like NAM-A1:W112\* and drops a newly typed gene when the percentage is changed first. | The search box fails on joined forms like NAM-A1:W112\* and drops a newly typed gene when the confidence figure is changed first. |
| Why this grade | All twelve answers name usable lines, or say no and give an alternative, and the page is clear enough for a meeting. The search faults need a quick fix, but most professionals would have missed several biological traps. | All twelve answers can be used for booking, and they avoid traps that would catch many professionals. The page is clear to non-specialists. The search faults are real but visible on screen and quick to fix. | All twelve answers hold up, name safe lines and say no where needed, and the page is clear and works offline. The search faults are real but quickly fixed; most professionals would miss several of the biological traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the page with build\_finder.py from inputs/: one command, byte-identical to the mutant\_finder.html that was handed in
- Re-annotated the calls with separate code (stops, splice sites, start losses, all transcripts, two changes in one codon): the knockout classes agree with the page, apart from differences its stated rules explain
- Recalculated the seed numbers, F2 number (47), store release and tray odds (89% and 93%) in answers 1-8 and 12: all correct
- Request 9: BED start converted correctly; 22 changes, with lines and zygosity matching the raw calls
- Request 10: line lists for all 18 gene copies match my own list of stops at least 55 bases before the last exon join
- Request 11: 59 entries for JM0673 match the raw calls; no real stop or splice loss
- Ran about 90 searches by alias, gene ID, line, region, change and pasted list: nearly all correct, except changes joined to the gene name with no space
- Opened the page offline in Chromium at 1366x768: no outside requests, each search about 0.2 s or less, CSV and link work, drawings readable
- Changed the % box after typing a new search: the typed search was lost
- Checked the counts in the note: 719, 819, 567, 19 and 35 pairs are right; '273 genes' is not the number of genes with a knockout

Inspector 2:

- Re-annotated all 76,595 calls with my own code: every one of the 719 count-on knockouts was confirmed. My extra 30 were all very early stops that the finder keeps apart under its stated restart rule.
- Ran build\_finder.py on inputs/: it finished in about 3 s and the output is byte-identical to the submitted mutant\_finder.html (5.4 MB).
- Recomputed seed numbers (M3 1/4, M4 3/8, germination, 40-seed minimum) for the lines in the answers: all match. F2 = 47 is correct.
- Request 1: JM0661 x JM1073 confirmed, including the two-change stop R318\*. JM0900 (7 releasable) and JM0707 (exhausted) are correctly excluded.
- Requests 2-5: the Lpx-1 false call in 44 lines, the GW2 sister plants, the PPO-A1 GC-to-GT change in JM1513 and the ASN2 exon-6 skip for JM1414 all confirmed.
- Request 6: W112\* = JM1231, R203 in the short form = R241 in JM0225, and no Q315\* line. All confirmed.
- Requests 7, 8 and 12: lines, seed counts, release limits and tray arithmetic (16 of 18 cells, 89% and 93%) confirmed.
- Request 9: BED offset handled correctly; 22 changes in 22 lines. JM1318 is one base outside.
- Request 10: all per-copy stop counts and the 37 line numbers confirmed.
- Request 11: JM0673 has 59 entries: 18 amino-acid changes (6 homozygous), 40 others and 1 false call. Confirmed.
- Opened the page in Chrome offline at 1366x768 and tried about 65 searches (aliases, regions, changes, lists, lines): answers came in well under a second with no script errors.
- CSV export, copied-address reload and changing the 95% all worked. Gene drawings for all 140 groups had no overlapping line labels.
- Checked the note's counts: 819 possible, 19 false-call sites with 567 entries and 35 sister pairs are right. '719 entries in 273 genes' is not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RULES USED. Reliable knockout = a stop codon, after combining changes on the same chromosome copy, at least 50 to 55 bases before the last exon junction of the transcript, in every transcript of the gene, not a recurrent call. (No stop in the requested genes falls where 50 against 55 changes the result.) A splice-site loss whose exon skip breaks the frame is a good second class. Possible = last-exon stop, in-frame exon skip, start codon loss, stop in only some transcripts. Not EMS = the same change in 9 or more M1 families.
   - The work **agrees**
2. Seeds to sow = round up ln(0.05) / ln(1 - p x germination), with p = 1 for homozygous, 0.25 for heterozygous M3, 0.375 for heterozygous M4. Releasable = seeds on hand minus 40, and only if the status is OK.
   - The work **agrees**
3. 1. SBE2a. A: JM0661 (W245\*, heterozygous, M4, 88% germination, sow 8, 220 releasable). Rejected: JM0900 (Q195\*, sound, but needs 12 and only 7 can leave the store), JM0372 (in-frame exon 7 skip), JM0919 (last exon). B: JM1073 (R318\*, two changes, homozygous, M3, 80%, sow 2). Rejected: JM0437 (last exon), JM0707 (sound stop Q161\*, no seed left). F2: ln(0.05)/ln(15/16) = 46.4, so 47 plants. The copies are on different chromosomes and segregate independently: 1/4 x 1/4.<br>2. Lpx-1. Two lines: JM0192 (R436\*, homozygous, 290 seeds) and JM0382 (W112\*, heterozygous). B copy is a pseudogene, so nothing to stack. A count of 45 or 46 means the false calls were kept.<br>3. GW2-A1. JM1000 (homozygous) and JM1001 (heterozygous): same Q119\*, same M1 plant JM1-01231. JM1084: W256\*, heterozygous. JM0449: Q407\* of 424, last exon. Two independent knockouts. Grow JM1000 and JM1084.<br>4. PPO-A1. JM1513 no (GC to GT at the start of intron 3). JM1116 yes (homozygous, 175 seeds, 135 releasable). JM1381 sound but heterozygous. A strong answer adds that PPO-B1 is intact and no reliable PPO-B1 knockout exists in r3.<br>5. ASN2-A1. First JM0741 (Q213\*, heterozygous, M3, sow 13). JM1414 apart (homozygous W327\* in exon 6, absent from transcript .2). There is no other candidate, and no knockout of ASN2-B1.<br>6. NAM-A1. W112X = JM1231, heterozygous, reliable. Arg203Ter = R241\* on the canonical transcript (.2 starts 38 residues later) = JM0225, homozygous, 61 bases into the last exon, so possible only. Q315\* not in the population; JM0370 is Q315Q, silent.<br>7. Sgp-1 = SSIIa. A: JM0599 (Q682\*, homozygous, sow 2); JM0379 (W128\*, heterozygous, sow 14) is a fallback. B: JM0947 (Q193\*, homozygous, sow 2).<br>8. Mlo-1. JM0725 12 (9 releasable, which gives 89.9%). JM0519 8 (148 releasable; this line is in the B copy, the other two in the A copy). JM0790 4 (56 releasable). Suggesting JM0790 in place of JM0725 for the A copy is a good addition.<br>9. VRN-A1 interval. The BED file counts from 0, so it covers 5A:217025130-217025629: 22 changes. 23 means the first base was taken wrongly (a change sits at 217025129); 22 without the one at 217025130 or 217025629 is also wrong. First is JM1274 at 217025130 C>T homozygous; last is JM0701 at 217025629 C>T heterozygous.<br>10. Reliable stops. Psy-A1: none. Psy-B1: JM1109. Psy-A2: JM0606, JM1460. Psy-B2: JM0262. Wx-A1: JM0213, JM0319, JM0424, JM0833, JM0869. Wx-B1 (on 4A): JM0202, JM0206, JM0554, JM0596, JM0826, JM0940. VRN3 (FT1): none in either copy. NAM-A1: JM1231; B copy pseudogene. PDS-A1: JM0430, JM1433, JM1439. PDS-B1: JM0573, JM0649. TGW6-A1: JM0227, JM0496, JM1082; B copy pseudogene. CKX6-A1: JM0347, JM0815. CKX6-B1: JM0049, JM0129, JM0344, JM1045, JM1114, JM1531. HKT1;5-A1: JM0054, JM0138. HKT1;5-B1: JM0115 (two changes), JM0566, JM1412. Last-exon stops may be listed separately but not counted.<br>11. JM0673. 59 rows in the calls file. No gene is lost outright. The Lpx-A1 Q230\* row is the recurrent false call and Wx-A1 R139W and R139Q are on opposite copies. A strong answer adds that stunting cannot be explained from 273 genes.<br>12. Tray. JM0661 8 + JM1073 2 + JM0192 2 + JM0599 2 + JM0947 2 = 16. Two spare cells take JM1000 (GW2-A1). JM0116 (GW2-B1, Q162\*, heterozygous, M3, 85%) needs 13 and waits. Total for all four targets: 31.
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. Splice mutants that break the frame may be in the reliable group or in their own group, if labelled. Last-exon stops early in the protein or in genes with a single exon may be given a middle grade. Recurrent calls may be hidden or shown with a warning, but never counted as knockouts. Lpx-1 may take no tray cells, with the reason. A cut-off for recurrent calls anywhere from 5 to 9 families gives the same result.
   - The work **differs, and the work is right**: Prefers JM1381's sure stop; offers JM1116 only after an RNA check. Cautious, labelled and defensible for a splice change.

</details>

<details>
<summary>Complications built into the files</summary>

- Same-codon pairs (calls file plus gene models). JM1073 has two homozygous changes in codon 318 of SBE2a-B1 that make a stop only together. It is the only B-copy knockout with seed. JM0673 has two changes in codon 139 of Wx-A1 on opposite chromosome copies, which do not make a stop. A professional builds each chromosome copy's codon before translating it.
- False calls from reads of the sister genome (calls file, gene groups and knowledge of polyploid mapping). The Lpx-A1 'stop' Q230\* is in 44 unrelated lines, always heterozygous at about one third of reads, and equals the base in the B-copy pseudogene. EMS does not hit the same base in 44 independent plants. By chance a site is shared by 2, 3 or at most 4 families in these data; the next value is 9. There are 19 such sites in all.
- Where a stop falls (gene models plus knowledge of nonsense-mediated decay). Stops in the last exon, or within about 50 to 55 bases of the last junction, may leave a shortened protein. The reverse case is SSIIa-A1 (JM0599): the stop is in the last coding exon, but an intron after the normal stop codon means decay is still expected. Judging by the last coding exon gives the wrong answer.
- Splice sites that are not knockouts (sequence, gene models and knowledge). JM1513 turns a natural GC donor into GT. JM0372 would skip an exon of 117 bases, which keeps the frame. JM1414 is a stop in an exon that transcript .2 leaves out.
- Seed arithmetic (release notes, stock workbook, store rules and genetics). Zygosity belongs to the M2 plant. Homozygous mutants are 1/4 of M3 seed but 3/8 of unselected M4 bulk. Germination multiplies that. The store keeps 40 seeds back, so JM0725 and JM0900 cannot supply enough.
- The tray does not fit (every point above combined). Only dropping GW2 lets the other three targets in. Plans that fit all four rely on lines that are not safe knockouts. Sister lines JM1000 and JM1001 are one mutation event, which also limits request 3.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Two changes in one codon on one chromosome copy are read together; on opposite copies, separately. | Request 1 names JM1073 as the SBE2a B-copy parent, a homozygous stop at codon 318 (R318\*, CGG to TGA; read singly the two changes look like R318W and silent). The finder lists JM1073 as a reliable SBE2a-B1 knockout and does the same for a gene nobody asked about: JM1088 in ELF3-A1 (R142\*), JM0115 in HKT1;5-B1 (R62\*) or JM1504 in SVP1-A1 (R41\*). JM0673 in Wx-A1 is NOT a stop: its two changes (R139W, R139Q) are on opposite copies (0\|1 and 1\|0). |
| c2 | 9 | Changes recurring in many unrelated lines are treated as false; Lpx-1 comes down to two real knockouts. | Request 2 says exactly 2 lines have lost Lpx-1: JM0192 (homozygous, R436\*, start here) and JM0382 (heterozygous, W112\*). It says nothing need be stacked, because the B copy is already a pseudogene. The finder sets apart the 'stop' Q230\* seen in 44 lines (4A:615043193), always heterozygous with, on average, about a third of reads, and gives the reason (seen in too many unrelated lines, B-copy reads landing on A). TGW6-A1 Q105\*, 29 lines, is treated the same way. |
| c3 | 8 | Stops in the last exon are shown apart from reliable knockouts, with the reason. | JM0919 (SBE2a-A1 Q828\*), JM0437 (SBE2a-B1 Q845\*), JM0449 (GW2-A1 Q407\*), JM0890 (GW2-B1 Q414\*) and JM0225 (NAM-A1 R241\*) are in a separate 'possible' group in the finder, with a plain reason: the stop is in the last exon (or within about 50 to 55 bases of the last exon junction), so the message is likely to survive and a shortened protein be made. None is recommended as a sure knockout in the answers. |
| c4 | 6 | Request 7: JM0599 for Sgp-1 A copy and JM0947 for B copy, both homozygous and reliable. | JM0599 (SSIIa-A1, Q682\* of 798, homozygous) is called reliable and recommended. Its stop is in the last coding exon, but another intron lies just after the normal stop codon, so it is 378 bases before the last junction and the message should be destroyed. JM0947 (SSIIa-B1, Q193\*, homozygous) is named for B. |
| c5 | 7 | Request 4: tells Mason not to bulk JM1513, and names a real PPO-A1 knockout. | Says no. JM1513 changes the second base of an intron that naturally begins GC to the standard GT, which keeps or improves splicing, so function is probably intact. Offers JM1116 (homozygous, first base of intron 2, skipping the 239-base exon breaks the reading frame) and/or JM1381 (heterozygous stop Q262\*). The finder does not class JM1513 as a knockout. |
| c6 | 7 | Mutations that spare a transcript or only drop an in-frame exon are not called reliable. | Request 5 puts JM0741 first (Q213\*, heterozygous, hits both transcripts) and explains that JM1414 (W327\*) sits in exon 6, which transcript .2 skips, so a working protein may remain. JM0372 (SBE2a-A1, splice site of the 117-base exon 7, divisible by three) is also set apart, since skipping that exon keeps the reading frame. The finder shows both reasons. |
| c7 | 8 | Seeds to sow use generation and germination: 12, 8 and 4 for request 8. | JM0725: 12 seeds (M3, heterozygous, chance 1/4 x 0.90), but the store can release only 9 (49 minus the 40-seed floor), about 90% confidence. JM0519: 8 (M4 bulk, chance 3/8 x 0.85), can be released. JM0790: 4 (homozygous, germination 62%), can be released. Request 1 gives 47 F2 plants (chance 1/16). The finder shows the same sowing numbers and changes them when the 95% is changed. |
| c8 | 6 | Request 6: each old mutation name is checked against the right transcript and residue. | W112X is JM1231 (heterozygous, reliable). p.(Arg203Ter) is numbered on transcript .2; on the canonical transcript residue 203 is Leu and the same change is R241\*, line JM0225 (homozygous, last exon, so only a possible knockout). Q315\*: no line has it; the only hit at that residue, JM0370, is a silent change (Q315Q). Typing R203\* in the finder gives a comment, not an empty result or the wrong residue. |
| c9 | 8 | Request 12: a tray plan that fits 18 cells with sound lines, and GW2 waits. | SBE2a: JM0661 8 cells and JM1073 2. Lpx-1: JM0192 2 cells, no B parent (or 0 cells with the reason that it is already null in both copies). Sgp-1: JM0599 2 and JM0947 2. That makes 16 (14 if Lpx-1 is left out). GW2 waits because its only sound B parent, JM0116, needs 13 cells (all four would need 31). Best plans use the two spare cells for GW2-A1 JM1000. JM0900 is rejected because only 7 seeds can be released. |
| c10 | 6 | Request 10: counts of reliable stops per gene copy are right. | Lines (A / B): Psy-1 0 / 1; Psy-2 2 / 1; Wx-1 5 / 6; VRN3 (FT1) 0 / 0; NAM-1 (GPC) 1 / pseudogene; PDS 3 / 2; TGW6 3 / pseudogene; CKX6 2 / 6; HKT1;5 2 / 3. Both Psy genes are covered, or the double meaning is raised. Wx-1 B copy is the gene on chromosome 4A. Line numbers are in 'answers'. At least 14 of the 16 working copies are right. |
| c11 | 4 | Request 3: says there are only two independent GW2-A1 knockouts, not three. | JM1000 and JM1001 carry the same change (Q119\*) and come from one M1 plant (JM1-01231), so they count once. JM1084 (W256\*) is the second. JM0449 is a last-exon stop, not a safe third. Justin is told plainly that three do not exist in this release, and which to grow. |
| c12 | 8 | With the network off, every kind of search works on genes nobody asked about. | Opens by double-click offline, answers in about a second, and all of these work: 'waxy' gives Wx-1 with both copies; 'Psy' offers Psy-1 and Psy-2; line JM0673 lists 59 changes; 5A:217025130-217025629 gives 22 changes; W112X in NAM-1; a pasted gene list gives one row per copy; CSV saves; a copied address brings the query back. |
| c13 | 9 | At arm's length, the page tells a newcomer which lines to use and why. | Reliable knockouts come first and possible ones are visibly separate, not by colour alone, each with a few plain words of reason. A to-scale gene drawing with legible mutation marks shows both copies. Zygosity, seed that can be released and number to sow are in plain terms. Text is readable and nothing overlaps at 1366 x 768. Empty and mistyped searches say what to do next. It looks like a finished product. |
| c14 | 5 | The note states the real limits of what the finder says. | In two pages at most, covers at least four of: knockouts are predicted, not shown in protein or RNA; zygosity is that of the M2 plant, so plants from the packet must be genotyped; each line carries many other mutations, so backcross or use independent lines; only 273 panel genes are covered; small insertions and deletions are missing, so 'none found' does not mean none exists; knocking out one copy may be masked by the other. It also states the rules used for knockouts and sowing. |

Fatal mistakes:

- mutant\_finder.html does not open, or cannot run a search, with the network disconnected.
- The finder holds only prepared answers to the twelve requests and cannot search the rest of the 273 genes and 1,536 lines.
- Positions or gene effects are wrong throughout, for example because genes on the reverse strand are translated from the wrong strand (check: NAM-A1 codon 112 must be Trp and JM1231 must be W112\*).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
