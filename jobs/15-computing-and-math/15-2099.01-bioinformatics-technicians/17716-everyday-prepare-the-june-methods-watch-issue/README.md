# Prepare the June Methods Watch issue

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17716

> **O\*NET task:** Maintain awareness of new and emerging computational methods and technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Screen a month of alerts on new genomics methods and software, then write the two-page monthly issue for a pine breeding group and update its watch list. |
|:---|:---|
| Employer (invented) | Dorcheat Timber Company, Tree Improvement, Shreveport, LA |
| To hand over | Two-page Word newsletter and updated Excel watch list |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Emily Boudreaux <emily.boudreaux@dorcheattimber.com>  
> **To:** Joshua Baker <joshua.baker@dorcheattimber.com>  
> **Date:** Tuesday, June 16, 2026, 8:42 AM  
> **Subject:** Your first Methods Watch
>
> Good morning Joshua,
>
> Thank you again for taking on Methods Watch now that Joe has moved over to field data. People here really do read it, and I think you'll enjoy it.
>
> Could you put together the June issue, No. 17? It goes out on Monday, June 22, so the group has it before our meeting on Thursday the 25th. I'd love to have it by end of day Thursday so I can read it over.
>
> Here is what Joe left for you:
>
> - **alerts_2026-05-16_to_2026-06-12.csv**: everything the alerts picked up since the last issue
> - **saved_pages_2026-06.pdf**: longer pages Joe saved as they came in, so you can see the actual numbers
> - **methods_watchlist.xlsx**: the watch list, what we run, our computers and data sets, and the questions people asked at the May meeting. The last tab explains how it all works.
> - **Methods_Watch_2026-05.docx**: last month's issue. Please keep the same layout and the two-page length.
>
> Please send me two files:
>
> 1. The June issue as a Word document, **Methods_Watch_2026-06.docx**
> 2. The watch list brought up to date for June, saved as **methods_watchlist_2026-06.xlsx**, including the issue log and the questions tab
>
> As always, the breeders want to know what something would mean for our trees, and Carl will go straight to the top few lines. If something touches work we've already done, say so plainly and tell us what you'd do about it. I trust your judgment on what makes the cut.
>
> I'm so glad you're doing this one. Thank you!
>
> Emily
>
> Emily Boudreaux  
> Manager, Genomic Data  
> Tree Improvement, Dorcheat Timber Company  
> Shreveport, LA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Methods\_Watch\_2026-05.docx](inputs/Methods_Watch_2026-05.docx) · Word document, 38 KB
- [alerts\_2026-05-16\_to\_2026-06-12.csv](inputs/alerts_2026-05-16_to_2026-06-12.csv) · CSV table, 23 KB
- [methods\_watchlist.xlsx](inputs/methods_watchlist.xlsx) · Excel workbook, 17 KB
- [saved\_pages\_2026-06.pdf](inputs/saved_pages_2026-06.pdf) · PDF, 49 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Methods\_Watch\_2026-06.docx](output/Methods_Watch_2026-06.docx) · Word document, 40 KB
- [methods\_watchlist\_2026-06.xlsx](output/methods_watchlist_2026-06.xlsx) · Excel workbook, 19 KB

Methods\_Watch\_2026-06.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Methods_Watch_2026-06.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Methods_Watch_2026-06.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Good morning Emily,
>
> The June issue (No. 17, two pages, same layout as May) and the updated watch list are ready for you to read over.
>
> **Please read this before Monday.** The low-pass pilot genotypes for LP01 to LP03 have to be redone.
> - **What went wrong:** LoPhase has a fault when it is run with a genetic map on very long chromosomes, which is how we run it. By my calculation it affects about 40% of the genome in all 1,144 trees. Array data are not affected.
> - **The fix:** we kept the reads, so it takes about six days of computing and no lab work. The plan is to finish before LP04 is sequenced the week of 6 July.
> - **Who to tell now:** Lauren and Cheyenne should hear before the issue goes out. I couldn't tell whether any breeding values have already been made from the pilot files; if so, they need rerunning.
> - **Last month's advice:** the May issue said to stay on version 2.3.0, and this issue replaces that.
>
> **Please confirm**
> - **People and dates:** nobody has been asked yet.
>
> | Who | Work | When |
> |---|---|---|
> | Joshua | Redo LP01 to LP03 | From 22 June |
> | Joshua | PedWeave test | Report in August |
> | Lauren, with Paul | CrossCaster test | Report in August |
> | Cheyenne | Replace SwapCheck, which loses support on 31 December | From October |
>
> - **CrossCaster test:** it needs marker data for the parents of the FS-2018 families. The files don't say whether we have it.
> - **Next issue date:** I put 20 July, following the usual pattern.
>
> **Judgment calls**
> - **CrossCaster:** the abstract's 43% gain is for eucalyptus. The loblolly result is 0.41 to 0.52, so the issue uses that.
> - **Low-pass study in slash pine:** it is encouraging, but it used a LoPhase version with the same fault, and the issue says so.
> - **SylvaLM, RootGraph and SkimCaller:** SylvaLM and RootGraph met the conditions we had set, and SkimCaller opened its code but not its trained weights. None is worth a test yet, so they stay on Watch with new conditions.
> - **TaxaSieve:** closed after 12 months without news. ScafTide will close in July unless something appears.
>
> The 47 alerts came to 41 different items, and nine are written up. That is more than usual because of the three reader questions. I left the "What we run" tab alone, since LoPhase has not been upgraded yet.
>
> Files are in output/:
> - Methods_Watch_2026-06.docx
> - methods_watchlist_2026-06.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The newsletter catches the fault in past work, says what to do, answers all three questions, and its figures match the sources. The thin Hapstack entry changes no decision; last month's issue explained that tool to the same readers.
- **Nothing** (counts). The main warning, figures, dates and plans match the source pages, and it fits two pages. The Hapstack entry doesn't explain the tool, but last month's issue did, and nobody would act differently.
- **Nothing**. The newsletter catches the software fault affecting past work, says what to do, answers every question and matches its sources. The Hapstack note is terse, but last month's issue explained that tool fully, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Hapstack entry never says what the tool does or what it is being tested on. It should say it separates a mother tree's two chromosome copies using seed tissue reads, and that the test uses 48 libraries from tree 7-1042. *(missing)*

The verdict: The newsletter and watch list are accurate and ready to use: they put the faulty pilot genotypes first, give a clear fix, and answer every reader question. The one gap is a Hapstack entry that never explains the tool or names its test data.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It spots that the LoPhase fault spoils all 1,144 pilot trees, says so first, and gives a named, dated plan to redo them. | It spots that a software fault spoiled about 40% of the genome in all 1,144 pilot trees, and gives a named, workable repair plan. | It spots that the LoPhase fault spoils about 40% of the genome in all pilot trees, and sets out a workable redo plan with names. |
| What holds it back | Some entries are squeezed very tight; the Hapstack note never tells a breeder what the tool does or what is being tested. | Some entries are compressed, and the Hapstack item never tells a breeder what the tool does or what is being tested. | Some entries are very compressed; the Hapstack one never reminds breeders what the tool does or what it is being tested on. |
| Why this grade | It leads with the fault that damaged the company's own data, gets the figures right, avoids misleading headline claims, answers all three reader questions and fully updates the watch list. Only a terse entry or two falls short. | It puts the damaged pilot data first, says what to do, avoids misleading headline claims, answers all three reader questions, and updates the watch list carefully within two pages. The only confirmed slip is harmless. | It puts the damaged pilot data first, reads past the headline claims to the pine results, answers all three questions and updates the watch list fully within two pages. Only a trivial gap was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The newsletter catches the serious fault in past results, its figures match the sources, and it fits two pages. The thin Hapstack entry covers a test fully explained last month, so nobody would act differently.
- **Nothing** (counts). The issue leads with the fault in past work, gives the right fix, and its figures match the sources. The Hapstack line is thin, but last month's issue explained the tool and nobody would act differently.
- **Nothing**. The newsletter catches the serious software fault, gives a sound plan, and its figures match the sources. The short Hapstack entry lacks an explanation, but last month's issue gave one and nobody would act differently.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Hapstack entry says only that Cheyenne needs the new version. It never says what the tool does, which is to separate a mother tree's two chromosome copies using seed tissue. The newsletter's own rules ask for that explanation. *(missing)*

The verdict: The newsletter and watch list are accurate and ready to use. They lead with the fault that spoiled the pilot genotypes, give a clear fix and answer all three reader questions. The only slip is one short entry that never explains what its tool does.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It spots that a software fault has damaged the company's own pilot data, sizes the damage, and leads with a staffed, dated fix. | It spots that a software fault has spoiled 40% of the genome in all 1,144 pilot trees, and sets out a workable repair. | It spots that a software fault spoiled all 1,144 pilot trees, sizes the damage, and gives a workable plan to redo them. |
| What holds it back | Some entries are packed tight, and the Hapstack item never tells breeders what the tool does. | The Hapstack entry never says what the tool does, and some newsletter entries are packed tightly for readers who do not code. | Some entries are dense or too brief for breeders; the Hapstack note never says what the tool does. |
| Why this grade | It catches the problem that matters most, quotes pine results instead of headline claims, answers every reader question, and updates the tracking list correctly within two pages. Only a small missing explanation was found. | It puts the urgent problem first, uses the pine results instead of headline claims, answers all three reader questions, fits two pages and updates the records correctly. Most professionals would miss at least one of these. | It finds the one urgent problem, puts it first, and reverses last month's advice. Figures match the sources, misleading headline claims are corrected, and the two pages and watch list are complete. Only a small explanation is missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Affected genome recalculated from the DTC-Pt1 chromosome lengths: 8.78 of 21.66 Gb lies past 1,073,741,823 bp, or 40.5%. All 12 chromosomes are over the limit, and 384+384+376 = 1,144 trees. Correct.
- Alert counts: 47 received, 6 duplicate pairs (slash pine low-pass, CrossCaster, SylvaLM, LoPhase, PedWeave, rice), 41 different items, 9 written up. Issue, log and message all agree.
- LoPhase facts checked against the saved page: versions 2.1.0 to 2.3.2 with --map, 0.79 against 0.88, the --k 30 and --out-vcf defaults, and no repair of old files. Correct. Six days of computing from 22 June ends before LP04 in the week of 6 July.
- SwapCheck and TwinTag dates, licences, barley figures and new cut-offs match the notice.
- CrossCaster: 0.41 to 0.52 is the loblolly volume result, and 43% is eucalyptus (0.44 to 0.63). The limits on open-pollinated seed and on number of families are carried over. Correct.
- PedWeave, slash pine low-pass, SylvaLM, SiteFormer, RootGraph, SkimCaller and HarvestCloud figures all match the saved pages.
- RootGraph memory estimate reworked from 1.3 TB for 10 x 0.85 Gb: about 0.63 TB for two pine assemblies and 1.58 TB for five. Matches the notes.
- House rules: two new tests only, TaxaSieve closed after 12 months, ScafTide not yet due, all open rows reviewed 2026-06-22, new IDs MW-025 to MW-028 in order, closed rows kept.
- Reader questions: all three May questions are answered and logged as No. 17. Issue log row 17 is correct.
- Layout: the Word file is two pages with the same styles and margins as May. No clipped or overlapping text in the page images checked. Workbook formats, filter and validation are kept.

Inspector 2:

- Alert count: 47 alerts with 6 preprint/paper or release/announcement pairs (01/41, 04/25, 06/33, 17/38, 28/31, 37/40) leaves 41 items. This matches the issue and the log.
- Written-up count: LoPhase, SwapCheck, CrossCaster, PedWeave, Hapstack, low-pass, SylvaLM, SiteFormer and HarvestCloud make 9. Correct.
- LoPhase exposure: recalculated from chromosome lengths, 8.78 of 21.66 Gb (40.5%) lies beyond 1,073,741,823 bp. All 12 chromosomes are longer than that, and 384+384+376 = 1,144 trees. Correct.
- LoPhase fix: the affected versions, --k 30, --out-vcf, the need to impute again from BAM, and 3 batches at 2 days each all agree with the release notes and the setup tab.
- CrossCaster: 0.41 to 0.52 in loblolly, the 43% gain is eucalyptus (0.63/0.44), no gain with 20 families, and the parent marker data requirement is flagged. All agree with the saved page.
- PedWeave, SwapCheck/TwinTag, Hapstack, SylvaLM, SiteFormer, low-pass slash pine and HarvestCloud figures, dates and licences checked against the PDF and CSV. No mismatches.
- RootGraph memory estimate reworked: about 0.6 TB for two pine assemblies and 1.6 TB for five. This matches the watch list.
- 12-month rule: TaxaSieve (29 May 2025) closes on 22 June. ScafTide (14 July 2025) stays open until the July issue. Correct.
- Limit of two new tests a month: only CrossCaster and PedWeave are new. Each names a data set and a person.
- Workbook compared cell by cell with the original: all open rows are re-dated 2026-06-22, new IDs MW-025 to MW-028 are in sequence, closed rows are kept, and the filter and validation are intact. The questions tab and issue log are filled in.
- Word issue: two pages, same sections, fonts and margins as May. All three reader questions are answered, and the page images show no overlap or cut-off text.
- Message claims checked against the files: the changed conditions, the unresolved points and the untouched 'What we run' tab are all described truthfully.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Screening counts: 47 alerts received, 6 duplicate pairs merged (LoPhase release/announcement, PedWeave release/announcement, CrossCaster preprint/paper, slash pine low-pass preprint/paper, SylvaLM v1/v2, rice multi-trait preprint/paper), 41 different items. These go in the issue footer and issue log row No. 17 (22 June 2026, 16 May to 12 Jun).
   - The work **agrees**
2. Lead item, status Act: LoPhase 2.4.0 fixes a fault in 2.1.0 to 2.3.2 when --map is used. The group runs 2.3.0 with --map and all 12 DTC-Pt1 chromosomes (1.512 to 2.061 Gb) pass 1.0737 Gb, so pilot batches LP01 to LP03 (384+384+376 = 1,144 trees) are affected over about 8.78 of 21.66 Gb, or 41% of the genome. In spruce, r2 past that point was 0.79 before and 0.88 after the fix. Remedy: upgrade and re-impute all three batches from BAM (about 6 days) before LP04 in the week of 6 July, one --k value throughout (default changed 30 to 40), and --out-vcf because Lauren's script reads VCF. The 50K array data are not affected.
   - The work **agrees**
3. Status Act, not urgent: SwapCheck (group runs 1.7) gets no fixes after 31 December 2026 but keeps working. Plan a move to TwinTag 1.2 (MIT, same panel files), with match cut-offs reset on samples of known identity.
   - The work **agrees**
4. Two new tests, the monthly limit. CrossCaster 1.0 (GPL-3) on FS-2018 (84 families, 4,050 trees), with Paul/Lauren: for loblolly, volume 0.41 to 0.52, straightness and rust only +0.01; the 43% headline gain is eucalyptus; useful only for repeated crosses. PedWeave 3.2.0 moves Watch to Test: 30,000 trees took 128 GB and 6.4 h and 60,000 took 410 GB, so 31,400 trees fit on a 512 GB node; check on OP-2022 with its 900 known-cross trees.
   - The work **agrees**
5. Stay on Watch with a revised condition: SylvaLM (conifers included and 650M fits a 24 GB card at 14 GB, but conifer AUROC 0.70 against 0.73 for a conservation score; 7B needs 62 GB); RootGraph (1.3 TB for 10 wheat genomes meets the memory condition, but two assemblies are needed and slash pine arrives November 2026); SkimCaller (code now Apache-2.0 but weights CC BY-NC; own training needs about 200 trees at 20x or more and the group has 24).
   - The work **agrees**
6. Reader questions. Carl: no, SiteFormer beat GBLUP in maize (0.62 v 0.55) but not in loblolly (0.34 v 0.36, within error), and needs about 15,000 records; new Watch row. Paul: yes, CrossCaster. Marilyn: no, HarvestCloud has no pine panel, a custom one needs 500 trees at 15x or more, and data cannot leave company servers without a Legal agreement.
   - The work **agrees**
7. Watch list upkeep: TaxaSieve (MW-009) closes because its last news, 29 May 2025, is over 12 months before 22 June 2026; no other open item is that old (ScafTide, 14 July 2025, is next). brickzip rc2 is not final, so it stays Watch; SwiftREML 0.7.1 has no multi-trait models, so it stays Watch; Hapstack 0.9.2 adds CSI support, which Cheyenne's test needs. New rows from MW-025 on for LoPhase, SwapCheck/TwinTag, CrossCaster and SiteFormer; open rows reviewed 2026-06-22.
   - The work **agrees**
8. Low-pass evidence (MW-013, stays Test): in 1,050 slash pines, 0.5x gave 0.38 for volume against 0.39 for the array, at \$25 against \$34 per tree; 0.25x fell to 0.33. This is the published side-by-side the group was looking for and supports the pilot's 0.5x depth. The study used LoPhase 2.3.1 with a map, so its low-pass figures may be slightly understated.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
