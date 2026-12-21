# Fix the slide cache policy and hardware

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › everyday assignment for O\*NET task 14623

> **O\*NET task:** Analyze problems to develop solutions involving computer hardware and software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Diagnose why a pathology lab's slide cache is slow, write a better cache policy as a Python plugin, and recommend which drives to buy. |
|:---|:---|
| Employer (invented) | Jones Valley Reference Laboratories, Birmingham, AL |
| To hand over | Python cache policy plugin and PDF technical report |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Slide cache working thread**  
> Wednesday, 14 October 2026
>
> **Beverly Kelly** (Director, Research Computing), 9:12 AM  
> Good morning, Dr. Romero. Digital Pathology has asked for our help with the slow slide opens at sign-out. Infrastructure has proposed larger cache drives for both nodes. Before I sign for hardware, I would like you to establish why the cache is performing poorly and whether a better cache policy would change what we need to buy.
>
> **Miguel Olson** (Manager, Digital Pathology Systems), 9:20 AM  
> Good morning. I have placed three weeks of request trace, the production policy, our replay script and the service note in the folder. Section 3 of the note lists the four targets we agreed with Infrastructure and Computational Pathology. We are able to install a new policy plugin, but we cannot change the gateway or the batch schedule this year.
>
> **Gloria Salazar** (Infrastructure), 9:26 AM  
> The workbook has the four drive options with quoted prices and the current wear readings. The quote is valid until 13 November.
>
> **Beverly Kelly**, 9:34 AM  
> Thank you both. Dr. Romero, please provide two items by Thursday, 22 October:
>
> 1. The cache policy you recommend, as a single Python plugin file that Miguel's team can load into slidecached as it stands.
> 2. A technical report in PDF. It should explain the cause of the slow opens, compare your policy with the production one and with any established policies you consider relevant across the four drive options, and recommend one policy and one drive option against the targets.
>
> Miguel, Gloria and I will decide on the purchase from the report, so please state the recommendation and its cost at the front. Computational Pathology will also read it, as their batch jobs are affected.
>
> **Miguel Olson**, 9:37 AM  
> Please include the policy's settings and how you arrived at them. My team will be maintaining it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DPS-SN-014\_slide\_cache\_service\_note.docx](inputs/DPS-SN-014_slide_cache_service_note.docx) · Word document, 40 KB
- [cache\_node\_hardware.xlsx](inputs/cache_node_hardware.xlsx) · Excel workbook, 10 KB
- [policy\_base.py](inputs/policy_base.py) · Python code, 3 KB
- [replay.py](inputs/replay.py) · Python code, 4 KB
- [slidecache\_trace\_20260921\_20261011.csv.gz](inputs/slidecache_trace_20260921_20261011.csv.gz) · GZ file, 858 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [caseq\_policy.py](output/caseq_policy.py) · Python code, 6 KB
- [slide\_cache\_report.pdf](output/slide_cache_report.pdf) · PDF, 467 KB

slide\_cache\_report.pdf (the first 2 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="slide_cache_report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="slide_cache_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Beverly, Miguel and Gloria,
>
> I have finished the cache policy plugin and the technical report. **I recommend installing the new policy and buying option B: four more 1.92 TB drives for each node, \$8,680 for both nodes.** This meets all four targets and costs \$22,360 less than option C. The quote expires on 13 November.
>
> | Target | Today | Recommended |
> |---|---|---|
> | T1: sign-out opens from cache (at least 95%) | 55.2% | 98.0% |
> | T2: worst weekday (at least 90%) | 17.1% | 97.1% |
> | T3: batch reads from archive over two weeks (at most 20.60 TB) | 19.62 TB | 19.63 TB |
> | T4: most worn drive at end of 2030 (at most 100% of rating) | 129% | 88% |
>
> **Cause:** Batch reads fill the cache with archived slides, and the production policy makes room by dropping new scans nobody has opened yet. On Monday morning, 5 October, 98% of the replayed cache held slides brought in by batch.
>
> **Other combinations:**
> - **Production policy on option B:** it fails T1 and T2.
> - **New policy on the present drives:** it reaches 87% and still wears the drives out before 2030.
> - **Option C with the production policy:** it meets every target, but T1 by only 0.7 points.
>
> **Before you decide:**
> - **Growth:** option B holds until new-scan volume is about 42% above today's, or roughly 8% a year to 2030. I had no forecast. If you expect more growth than that, option C with the new policy is the better choice.
> - **Warranty:** option B keeps the installed drives in use after their warranty ends in April 2028. A spare is \$1,085 and is not in the price above.
> - **Changeover:** I assumed the cache starts empty after a policy change or a rebuild. Do either on a Friday evening, and expect a slow Monday and Tuesday after the rebuild. Miguel, please confirm this assumption.
> - **Start now:** the policy can go onto the present drives while the new ones are on order.
>
> For Computational Pathology, archive reads are effectively unchanged. They should tell Miguel's team before using chunks larger than 128 slides.
>
> All of this rests on one three-week trace, which I also used to design the policy. Please repeat the check on a new trace two full weeks after the drives go in. The policy's settings, how I chose them and the maintenance notes are in sections 4 and 8 of the report.
>
> Files are in output/:
> - caseq_policy.py
> - slide_cache_report.pdf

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

- **Nothing**. I reran the plugin on the supplied data and got the report's headline results. The cost and drive-life sums also hold. The slip in average past drive writes, 1.62 instead of 1.61, affects no decision.
- **Nothing** (counts). The plugin runs as delivered and reproduces the headline results. The report leads with a clear, costed recommendation that meets all four targets. The one confirmed slip, 1.62 instead of 1.61, changes no decision.
- **Nothing**. The policy file runs as delivered and reproduced the report's headline results. The report states its recommendation and cost first and covers everything asked. The one wrong figure, 1.62 instead of 1.61, changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The endurance section says the installed drives have averaged 1.62 TB of writes per drive per day. The wear sheet gives 1.61; 1.62 is the rate of the most worn drives only. No projection or conclusion changes. *(fact or figure)*

The verdict: The report finds the true cause of the slow opens and recommends a working policy with the \$8,680 drive option. Replaying the trace confirms that this pair meets all four targets. The only error found is a harmless rounding-size slip in one drive-wear average.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It gives a working policy that meets all four targets with the \$8,680 drives, proven by replay, with cause, growth limits and changeover covered. | A working plugin, confirmed by replay, meets all four targets on the \$8,680 option and saves \$22,360 against the proposed hardware. | A simple, working cache policy that meets all four targets on the \$8,680 option, saving \$22,360, with the decision and its cost stated first. |
| What holds it back | The policy was designed and tested on the same three-week trace, so its margins are unproven on new data, as the report admits. | The policy was designed and tested on the same three-week trace, and some passages are dense for the non-specialist decision makers. | The policy was designed and tested on the same three-week trace, so its margins are unproven on new data, as the report admits. |
| Why this grade | The plugin runs as delivered and reproduces the reported results. The decision and cost come first, the cheaper drives are well justified against eleven known policies, and the only slip found is a trivial rounding-size figure. | The recommendation and cost come first, and my replay reproduced the key figures. It tests eleven established policies, drive wear, growth and changeover, and is open about its limits. The only slip found is trivial. | The plugin runs as delivered and reproduces the claimed results. The report explains the cause, compares twelve other policies fairly, checks drive wear and growth, and plans the changeover. The only confirmed slip is trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The plugin runs as supplied, and rerunning the agreed test gave the report's main figures. All four targets are met at the stated price. The recommendation, cost, settings and limits are clear enough to decide on.
- **Nothing** (counts). The plugin runs as delivered and reproduced the report's main results when I replayed it. The report explains the cause, compares policies across all four drive options, and puts the recommendation and cost first, with limits stated.
- **Nothing**. The plugin loads and runs in the supplied test script, and my runs matched the report's main figures. The report opens with the choice and its cost, explains the cause, and states its limits clearly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report correctly explains the slow slide opens and recommends a new cache policy with the \$8,680 drive option. Rerunning the supplied replay confirmed its main figures, the policy file works as delivered, and no mistakes were found.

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
| What it does best | A simple, working cache policy that meets all four targets on the \$8,680 option, with headline figures that reproduce exactly in the agreed replay tool. | A working, simple policy that meets all four targets on the \$8,680 option, with every headline figure reproducible using the agreed replay script. | A simple, working cache policy meets all four targets on the \$8,680 option, and the supplied replay script reproduces its headline hit rates. |
| What holds it back | The policy was designed and tested on the same three-week trace, and the baseline policies' code is not supplied, so those comparisons cannot be rerun. | The policy was designed and tested on the same three-week trace, and the report's dense tables ask a lot of non-specialist readers. | The policy was designed and tested on the same three-week trace, and the dense tables of policy results take effort to read. |
| Why this grade | The plugin ran as supplied and gave the claimed results. The report puts the decision and cost first, explains the cause, tests eleven alternatives, and covers growth, warranty and changeover risks most professionals would miss. | I ran the plugin and its main results matched the report. It explains the cause, compares twelve alternatives, saves \$22,360 against the proposed purchase, and openly states growth, warranty and changeover risks. Few professionals would deliver this much. | The plugin runs as delivered and its main results checked out. The report opens with the decision and cost, explains the cause, compares twelve alternatives fairly, and covers growth, wear, warranty and changeover more thoroughly than most professionals would. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran caseq\_policy.py unmodified through replay.py at all four capacities: T1, T2, T3 and writes/day match the report (option B: 97.97% / 97.1% / 19.63 TB / 2.49 TB/day).
- Replayed production LRU at all four capacities, with and without batch requests: Table 1, the LRU rows and the 8,706 missed opens match.
- Independently coded FIFO, SIEVE, LFU-DA, GDSF, SLRU, ARC and 2Q: default figures match Appendix A to the printed digit; the tuned SLRU and 2Q figures I tried agree with Table 2. LRU-2, LIRS, S3-FIFO and W-TinyLFU were not re-coded.
- Recomputed the endurance projection (129, 117, 91, 88, 13, 13, 15, 16%), the 47% margin, rating-passed dates and the 1.87 TB/day limit: all correct.
- Checked option costs, quote number, quote expiry, wear readings and warranty date against the workbook: correct.
- Growth tests: B with caseq holds T1 at +42% (95.35%) and fails at +45%; C with LRU falls below 95% at about +22%; C with caseq holds at +100%. All as stated.
- Doubled batch work (98.0%, 84.5%, 102% wear), single-pass batch (35% conference) and 128-slide chunks (no change needed): all reproduced.
- Table 3 ablation, Table 4 settings sweeps, Table 6 changeover replays and the slide-by-slide fallback (97.1 / 95.5): reproduced.
- Cause figures (98% batch content on Monday 07:00, 19 h and 61 h waits, 21 h retention, 294 unavoidable misses, 90,310 MB chunk): reproduced.
- Appendix B linear program: got 2.06 TB/day; the variant with free starting contents gave 1.79 against the stated 1.82, same conclusion.
- Fuzzed the plugin with 450,000 random calls including rescans, odd IDs and tiny volumes: no capacity or bookkeeping error; cost per call is close to LRU.
- Ran the Appendix C commands as printed: they work and give the stated daily hit rates.
- Viewed all nine page images: figures and tables are legible and agree with the text; every requested item is present.

Inspector 2:

- Replayed LRU and caseq at all four capacities with replay.py: T1, T2, T3, daily writes and conference/QC rates all match the report (caseq on option B: 97.97% overall, 97.10% worst weekday, 19.63 TB, 2.49 TB/day)
- Rebuilt FIFO, SIEVE, LFU-DA, GDSF, ARC, SLRU, 2Q and S3-FIFO independently: all published-setting results match Appendix A to rounding, and no setting I tried met the targets on A or B. LIRS, LRU-2 and W-TinyLFU were not rebuilt
- Checked costs, capacities, quote number and expiry, wear readings and warranty date against the workbook and service note: all correct
- Recalculated endurance: 129% (A, production), 88% (B, caseq), 91% (B, production), April and September 2029 crossing dates, 47% margin and about 102% with doubled batch work all hold
- Replayed with the batch requests removed: Table 1 matches (77.1/71.9 and 97.0/95.6)
- Checked the cause figures: 98% batch content at 07:00 on 5 October, 19 h and 61 h waits, 21 h LRU age, 294 unseen slides and 90,310 MB between batch passes all reproduce
- Growth tests: caseq on B crosses T1 between 42% and 44%, LRU on C at about 22%, and caseq on C still meets both at double volume, as stated
- Re-ran the component steps (Table 3) and most points of the settings sweep (Table 4): they match, including 39 TB batch reads at a 60 GB guest queue with no readers queue
- Changeover replays (Table 6): all three scenarios match to 0.1 point
- Doubled batch chunks, single-pass batch jobs and ungrouped slide IDs: results agree with the report's claims
- Linear program for the least possible writes: 2.06 TB/day reproduced; my version of the warm-cache case gave 1.79 against 1.82, with the same conclusion
- Randomized plugin test (300 runs of 2,000 calls, small capacities, rescans, odd IDs): no capacity, eviction or bookkeeping error; standard library only and loads as it stands
- Looked at all nine page images: figures and tables are legible and agree with the text
- Checked the brief's requests: single plugin file, PDF report, cause, comparison across four options, one recommendation with its cost at the front, and settings with their derivation are all present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline: production LRU on the present drives (option A, 3.456 TB) serves 55.23% of sign-out opens from cache (10,742 of 19,448) over 28 Sep to 11 Oct. Mondays are worst: 17.1% on 28 Sep and 17.6% on 5 Oct. From replay.py.
   - The work **agrees**
2. Cause: batch cohort reads flush the cache. LRU admits every miss, and batch accounts for about 44% of the 44.6 TB written in the two weeks (19.6 TB). About 95% of batch slides in the measured period are read exactly twice, within one 64-slide chunk, then not again. Capacity is also short: with batch rows removed, LRU at 3.456 TB still reaches only about 77%.
   - The work **agrees**
3. Ceiling: 98.49% of measured sign-out opens are to slides seen earlier in the trace; the other 1.5% are first-ever reads that no reactive policy can serve from cache.
   - The work **agrees**
4. LRU alone needs option C: B (6.912 TB) gives 76.15% with a worst weekday of 36.1%, failing T1 and T2. C (13.824 TB) gives 95.68% with a worst weekday of 93.1%, passing. D gives 98.32%.
   - The work **agrees**
5. A policy that keeps scanner PUTs in a main LRU and holds GET misses in a small probation FIFO, with no promotion on the second batch pass, passes T1 to T3 at option B. With 150 GB probation: 97.49% sign-out, worst weekday 96.3%, batch archive reads 19.63 TB against a T3 limit of 20.60 TB (1.05 x 19.62). Other tunings land at about 95.5 to 97.7%. Probation below roughly 80 GB loses the second pass.
   - The work **agrees**
6. Option A cannot meet T1 with any practical online policy: the reference policy gives 81.9%, and tuned state-aware and size-aware variants reached about 86%. Textbook SLRU, LRU-2, ARC, S3-FIFO and op-blind 2Q also fail at B (about 31 to 80%), because the second batch pass looks like reuse or because new scans are evicted before first view. Refusing all GET misses reaches 97.7% at B but doubles batch archive reads to 39.3 TB, failing T3.
   - The work **agrees**
7. Recommendation: scan-resistant policy with option B, \$8,680 for both nodes (4 x \$1,085 x 2), against \$31,040 for option C, a saving of \$22,360.
   - The work **agrees**
8. Endurance (T4): at B with the new policy, 2.51 TB/day x 2 mirror copies / 8 drives = about 0.63 TB/day per drive. The most worn installed drive (2,061 TB on 12 Oct 2026) reaches about 3,030 TB by 31 Dec 2030, about 86% of 3,504 TBW, so it passes. LRU on the present drives writes about 1.59 TB/day per drive and would pass its rating around April 2029.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
