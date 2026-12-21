# Recommend changes to a virus screening service

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16776

> **O\*NET task:** Recommend new systems and processes to improve operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which system and process changes a plant-testing lab should make before fall so reports go out on time and false detections fall. |
|:---|:---|
| Employer (invented) | Selah Bench Plant Diagnostics, Inc., Yakima, WA |
| To hand over | Word memo of up to five pages and an Excel workbook |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 56) |
| Left for a person after the AI | **80 minutes**, so 97.3% of a person's time is saved (three judges: 65 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Bioinformatics Scientist, Genotyping Group  
> **From:** Doris Hall, Director of Laboratory Operations  
> **Date:** April 14, 2026  
> **Re:** What to change in the HTS screening service before fall
>
> Between late August and the end of October last year we released about half of our virus screening submissions on time. The contract is 10 business days. The fall 2026 forecast is higher, and we paid service credits last year that I do not want to pay again.
>
> Eight change requests are open. Together they come to about \$448,000 in the first year. I have \$90,000 left for improvements in 2026, and I can't add staff before January 2027. The seasonal freeze in QP-07 stands.
>
> I would like your recommendation on what we change, in both systems and the way we work, so that at least 90% of the submissions we accept from August 24 to October 30 go out on time at the base forecast. I also want fewer detections that RT-qPCR then fails to confirm. You work outside the service, which is why I am asking you.
>
> Please cover:
>
> - what is causing the late reports and the unconfirmed detections
> - each of the eight requests: approve, change, defer or turn down, and why
> - anything we should do that nobody has asked for
> - the order of work, with dates and names, allowing for the hours William and Thomas have
> - cost in 2026 and in total through 2028
> - the on-time rate you expect this fall, how sure you are of it, and what could upset it
>
> Send me two files by April 24:
>
> 1. A Word memo (.docx), five pages at most, addressed to me, Jose Simmons (finance) and Virginia Dominguez (quality). We will decide from it at the leadership meeting on Tuesday, April 28.
> 2. An Excel workbook (.xlsx) with the figures behind it, laid out so that Jose can follow them and change the assumptions.
>
> The LIMS and pipeline exports, the job log, the procedures, the client terms, Gloria's CAPA and the planning workbook are in the folder. The exports cover samples received June 30, 2025 to March 13, 2026, all since released. SOP-BI-014 explains the fields. Each person's case for their own request is in the register.
>
> Doris

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAPA-26-004\_unconfirmed\_detections.docx](inputs/CAPA-26-004_unconfirmed_detections.docx) · Word document, 38 KB
- [HTS\_planning\_2026.xlsx](inputs/HTS_planning_2026.xlsx) · Excel workbook, 11 KB
- [QP-07\_change\_control\_and\_validation\_rev3.pdf](inputs/QP-07_change_control_and_validation_rev3.pdf) · PDF, 4 KB
- [SOP-BI-014\_HTS\_analysis\_review\_release\_rev6.docx](inputs/SOP-BI-014_HTS_analysis_review_release_rev6.docx) · Word document, 40 KB
- [Testing\_services\_agreement\_2026\_terms.pdf](inputs/Testing_services_agreement_2026_terms.pdf) · PDF, 4 KB
- [lims\_samples.csv](inputs/lims_samples.csv) · CSV table, 1.6 MB
- [lims\_submissions.csv](inputs/lims_submissions.csv) · CSV table, 95 KB
- [pipeline\_hits.csv](inputs/pipeline_hits.csv) · CSV table, 155 KB
- [rtqpcr\_confirmations.csv](inputs/rtqpcr_confirmations.csv) · CSV table, 25 KB
- [sacct\_vpipe\_2025-09-08\_2025-10-05.txt](inputs/sacct_vpipe_2025-09-08_2025-10-05.txt) · text, 553 KB
- [sequencing\_runs.csv](inputs/sequencing_runs.csv) · CSV table, 4 KB
- [yak-hpc01\_slurm\_and\_vpipe\_script.txt](inputs/yak-hpc01_slurm_and_vpipe_script.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HTS\_fall\_2026\_memo.docx](output/HTS_fall_2026_memo.docx) · Word document, 130 KB
- [HTS\_fall\_2026\_workbook.xlsx](output/HTS_fall_2026_workbook.xlsx) · Excel workbook, 102 KB

HTS\_fall\_2026\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HTS_fall_2026_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HTS_fall_2026_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Doris,
>
> The memo (4 pages) and the workbook are ready. One thing should not wait for April 28.
>
> **Please have Virginia stop the Friday freezer clearance now.** Since July we have released 130 low-read detections of targets that we don't confirm by RT-qPCR. I estimate about 95 of them are wrong. Under the 210-day rule 41 of the extracts that could prove it are already gone. One more goes on April 17, five on April 24 and nine on May 1. The samples are listed in the workbook.
>
> **Recommendation:** make four changes before the August 10 freeze. I expect about 95% of submissions on time this fall, with about a nine in ten chance of reaching 90%. With no changes I expect about 16% on time and about \$232,000 in credits.
>
> - **Late reports:** the pipeline and the review are both over their limit, so fixing either one alone gets about 20% on time.
>     - The pipeline needs a memory setting changed, not a second server.
>     - The review needs Thomas's one-page batch sheet, still signed by a reviewer.
> - **Unconfirmed detections:** 60 of the 64 come from reads crossing between samples that share index tags in sequencing. Only 4 come from extraction. Different index plates fix the 60; the liquid handler would not.
> - **RT-qPCR:** order it when the run completes, not after review.
> - **The eight requests:** approve one in changed form (auto-release), defer two (third reviewer, web form) and turn down five.
> - **Cost:** \$56,600 in 2026 and \$114,900 through 2028.
>
> **What I need from you:**
> - About 50 hours of Thomas's other duties between May 4 and July 17.
> - Up to 12 more of his hours a week in September and October if a reviewer is out or a change is late. Without these the odds fall to about eight in ten.
>
> **Please check:**
> - **Credits:** last fall's \$57,600 is my calculation from the LIMS export. Jose should compare it with what was paid.
> - **Change classes:** Virginia needs to confirm how I classed the changes and the plan to split libraries for the index validation.
> - **Risk odds:** the chances I gave each risk are my judgment. They are on the Risks sheet.
> - **Memo date:** I dated it April 15 because of the freezer. Change it if you send it later.
>
> In the workbook, Jose can change the Assumptions sheet and the "Your case" column on Scenarios, and the results follow. The simulation figures there are fixed values.
>
> Files are in /work/output:
> - HTS_fall_2026_memo.docx
> - HTS_fall_2026_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The diagnosis, choices, costs and plan are sound and well evidenced. But Doris would approve too few backup hours and a misleading booking limit, and some wrong virus reports would go unchecked. These are short corrections.
  - Cover virus results released between the past-results check and the May 4 start of the new check: say so, and add their retests, cost and hours. (30 minutes)
  - Change the request to Doris from 12 to 22 extra review hours a week if the batch review sheet is late, in the memo and covering message. (10 minutes)
  - Correct the booking advice: Labor Day week takes only 564 samples, and sequencing is full for eight weeks, not four, under the high forecast. (15 minutes)
  - Tell Doris that recruiting a third reviewer during 2026 gives sign-off by about July 2027, while waiting until December means about September, after the season starts. (10 minutes)
- **80 minutes** (counts). The causes, decisions, costs and plan are sound and well evidenced. But Doris would approve too few backup hours, some wrong virus reports would be missed, and the booking and hiring advice would mislead her. All are short corrections.
  - Extend the re-check of doubtful virus results to samples received after March 13 and released before the new check starts May 4, and update its count, cost and dates. (35 minutes)
  - Change the request for Thomas's extra hours: 22 a week if the batch review sheet is late, 12 for the other cases, matching the memo's own risk table. (15 minutes)
  - Correct the sequencing advice: eight full weeks under the high forecast, not four, and a limit of 564 samples in Labor Day week, with booking advice to match. (20 minutes)
  - Tell Doris that waiting until December to recruit a third reviewer means September 2027, while recruiting during 2026 gives about July, before the next busy season. (10 minutes)
- **1 hour 30 minutes**. The diagnosis, the four recommended changes, the costs and the fall forecast hold up. But a few statements Doris would act on are wrong or missing, including a gap that leaves some wrong virus reports uncorrected.
  - Extend the re-check of doubtful virus results to samples received after March 13 and released before May 4, updating the test count, cost, plan and memo. (40 minutes)
  - Change the request to Doris: 12 extra review hours a week covers absence or late index plates, but a late batch review sheet needs 22. (15 minutes)
  - Correct the booking advice: Labor Day week can sequence only 564 samples, and high demand keeps sequencing full for eight weeks, not four. (20 minutes)
  - Tell Doris that recruiting a third reviewer during 2026 gives independent sign-off by about July 2027, while waiting until December pushes it to about September. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo asks Doris for up to 12 extra review hours a week if a change is late. Its own risk table says a late batch review sheet needs 22. With 12, the workbook gives about 75% on time, below the 90% target. *(reasoning or advice)*
2. The re-check of doubtful past results stops at samples received by March 13, and the new check starts May 4. Results released in between get neither, and the memo does not say so. Some wrong virus reports would stay uncorrected. *(missing)*
3. The memo says sequencing is full for four weeks under the high forecast; its own model shows eight. It also shows a flat limit of 846 samples a week, though Labor Day week can take only 564 against 745 forecast, so the booking advice misleads. *(fact or figure)*
4. The memo says a third reviewer could not sign alone until about September 2027. That holds only if recruiting waits for a December decision. Recruiting during 2026 for a January start gives about July, before the next busy season. Doris is not told this cost of waiting. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says 7,755 clean samples would go on the batch review sheet. The memo's own rule excludes dormant cherry wood, which removes 795, leaving about 6,960. The fall figures are not affected. *(fact or figure)*

The verdict: The work finds the true causes of the late reports and false detections, and its plan is affordable and well evidenced. It asks for too few backup review hours, leaves some recent doubtful results unchecked, and understates how long sequencing will be full.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the real causes, oversized memory reservations and index hopping, proves both from the data, and warns that released reports are probably wrong. | It finds the true causes, over-reserved job memory plus review hours and index hopping, and proves them from the data against the requesters' own explanations. | It finds the real causes in the raw data, a wasteful memory setting and index hopping, and fixes both cheaply within budget and before the freeze. |
| What holds it back | The up-front request for 12 cover hours falls short of the 22 its own risk table needs if the batch review sheet is late. | It asks Doris for 12 cover hours a week, although its own risk table shows a late batch sheet needs 22. | The up-front request for 12 cover hours a week falls short of the 22 its own risk table needs if the batch sheet is late. |
| Why this grade | It corrects the lab's own diagnosis, meets the target within budget, answers every request and catches wrong reports already sent. The mistakes affect backup plans and a look-back gap, which are fixable without changing the main decisions. | It answers every question, fixes the delays cheaply within budget and the freeze, and uncovers wrong reports already sent out. The cover-hours, look-back and booking gaps need correcting, but the main decisions stand. | It answers everything asked, overturns two wrong explanations with evidence and flags wrong reports already sent to clients. The cover-hours, look-back and booking gaps need correcting, but the main decisions stand and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- On-time rate and credits last fall, recalculated from lims\_submissions with the contract holidays: 183 of 369 on time, \$57,631. Matches.
- Unconfirmed detections, traced by run, i7/i5 and extraction well: 60 of 64 share an index with a strong positive, and 3 of 37 confirmed low-read detections do. Matches.
- Positive-control tracer (PvEV): 1,810 of 1,817 index-sharing samples carry its reads, 0 of 9,261 others do, and 297 of those sat beside the control. Matches.
- CAPA neighbor check: 6 of the 10 'positive neighbor' cases have a highest neighbor of 12 reads or fewer. Matches.
- Job log: 2,005 jobs, median wait 46.8 h, median memory 9.3 GB, 13 jobs over 30 GB. Eight jobs fit at 30 GB and seven at 32 GB. Matches.
- Review times, hours per week, the 36 records left open, and 79 of 9,312 calls changed at review: match.
- Look-back list: 130 detections, 41 already cleared, then 1, 5 and 9 due on April 17, April 24 and May 1. Matches the 210-day Friday rule.
- Costs, request totals, QP-07 hours, freeze dates and 10-business-day Quality reviews: recalculated and consistent.
- Workbook recalculated in LibreOffice with changed inputs: formulas respond and no errors. The batch sheet switched off with 12 cover hours gives about 75% on time.
- Batch sheet exception rules checked against the LIMS: they catch all 79 changed results, but the count of samples going on the sheet ignores the dormant cherry rule.
- Simulation figures are pasted values with no code supplied, so I could only compare them with the live weekly model. They agree within the stated tolerances.

Inspector 2:

- On-time rate last fall recomputed from the LIMS export with the Schedule A holidays: 183 of 369 (49.6%), credits \$57,631. Both match.
- Job log: 2,005 jobs, 46.8 h median wait, 9.31 GiB median memory, 13 jobs over 30 GiB; 8 jobs fit at 30G and 7 at 32G. All match.
- Index hopping: 60 of 64 failed and 3 of 37 confirmed low-read detections share an index with 50,000 or more reads. Positive-control tracer 1,810 of 1,817 against 0 of 9,261, with 297 adjacent wells. All match.
- CAPA table: in six of the ten 'positive neighbor' cases the neighbor had 12 reads or fewer. Matches.
- 50-read threshold would lose 37 of 393 confirmed detections, 18 of them XDP. Matches.
- Look-back: 130 released non-regulated detections of 10 to 49 reads; freezer dates 41 gone, then 1, 5 and 9 under the 'first Friday past 210 days' rule. All match.
- Review: 79 of 9,312 Not detected calls changed, 53 with reads and 26 dormant cherry; the exception rules catch all 79. Minutes by type and weekly hours match.
- Stage times (pipeline 2.7 to 4.4 days, review 2.1 to 3.9, RT-qPCR) and the 93% late rate for RT-qPCR submissions match.
- Built my own simulation for fall 2026: no change 12%, memory only 17%, sheet only 21%, both 88%, all four 98%, high forecast 91%, high with one lost start 61%. These agree closely with the submitted 16, 19, 23, 90, 99, 93 and 66%.
- Workbook recalculated in LibreOffice with changed inputs (forecast, jobs, hours, hold date, fee): results follow and there are no formula errors.
- Costs, price-list items, QP-07 classes, review periods, freeze dates and the hours balance traced to the inputs. They match.
- Memo is 4 pages (limit five), all eight requests are decided, and all six topics in the brief are covered. Page images are readable.
- Third reviewer dates checked against the register, the brief and SOP-BI-014 section 6: the September 2027 date does not follow from a January start.
- Sequencing load by week in the workbook's Weekly model checked against the memo's statements: they do not agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASELINE. Business days are counted from accepted\_at (day 0) to released\_at, leaving out lab holidays. Submissions accepted August 25 to October 31, 2025: 369, of which 49.6% were on time. July 1 to August 24: 88%. From November on: 91%. Credits on those fall submissions come to about \$57,600 (about \$74,200 for the whole export). Counting from received\_at gives a lower rate (41.5%) and is not the contract measure. 22% of submissions were held for paperwork, median 4 business days. UNCONFIRMED DETECTIONS. 457 RT-qPCR results: 393 confirmed, 64 not amplified. For each, take the highest read count of the same target among other libraries in the same run that share its i7 or its i5. That value is at least 1,000 times the sample's own reads in 60 of 64 not amplified and 5 of 393 confirmed. The four exceptions are S064169, S064736, S065117 and S070374. Direct test: around the 40 samples with 100,000 or more reads of a target, 99% of wells sharing an index (and not adjacent on the extraction plate) carry reads of that target; only 21% of adjacent wells that share no index do, close to the 15% seen in wells with neither link. PvEV reads outside the positive controls appear only in wells sharing an index with a control, and total about 0.1% of the control reads, a normal hopping rate. Threshold of 50: removes all 64 not amplified but also 37 of 393 confirmed. At 20 reads: removes 49 and loses 10. At 30: removes 60 and loses 21. LOOK-BACK. The same test on Detected results for HLVd (53), ApMV (36), ACLSV (8), GRSPaV (5) and PNRSV (4) gives 106 suspects out of 834. A cut-off of 5,000 times gives 95 and 500 times gives 112; 99 of the 106 have under 50 reads. They are suspects, not proven errors. Extracts past 210 days: 41 by April 14, 52 by April 28, 73 by June 1. Cost 106 x \$58 = \$6,148; amended reports 106 x 20 minutes = 35 hours. A good interim step until new indexes are live is to flag (not delete) any detection below about 0.1% of the strongest index-sharing sample and send it to RT-qPCR whatever the target. RT-qPCR has room (80 a week). REVIEW TIME, mean minutes with records open over an hour left out: zero-read negatives 3.15; 1 to 9 reads 9.2; positives 15.9; QC fail 11.6. Mix in all the data: 70%, 14%, 11%, 5%. Mix in the fall peak: 73%, 13.5%, 9%, 4%. Overall 5.5 (fall) to 5.8 minutes. Reviewers logged about 46 hours in most weeks from late September to mid-November, so they were at their limit. With samples explained by index hopping removed, the 1-to-9 group falls from about 14% to 2.5% and zero-read negatives rise to 83% to 85%. The batch sheet takes about 23 minutes a plate. Hours needed per week at 692 (average), 830 (peak) and 930 (high case) samples, using the fall mix, with the all-data mix in brackets: today 64, 76, 86 (67, 81, 90); review by exception alone 40, 48, 54 (45, 54, 60); new indexes alone 54, 65, 73 (57, 69, 77); both 26, 31, 35 (30, 36, 40). Auto-release of everything called Not detected gives nearly the same hours as both together, which makes it tempting, but it is unsafe. COMPUTING. 2,005 jobs: mean run time 65.6 minutes, processor use about 44%, median wait 47 hours. Peak memory: median 9.3 GB, mean 10.2, maximum 50; 180 jobs over 16 GB, 27 over 24, 13 over 30. Four slots x 168 hours / 1.09 hours = about 615 jobs a week; eight slots about 1,230. Eight jobs of 30 GB fit in the node's 250,000 MB. SIMULATED ON-TIME RATE for fall 2026 at base forecast (average of 12 runs of a queue model of the lab): no change 12%; computing only 17%; new indexes only 18%; review by exception only 21%; both of those without computing 25%; computing plus new indexes 23%; computing plus review by exception 55% (very unstable, 19% to 88%); all three 96% (92% to 98%). High case, all three: 90% (79% to 95%). All three with one reviewer missing all season: 29%. Credits with no change would be near \$300,000. A worker does not need a simulation; a weekly hours-against-capacity table reaches the same conclusion. DECISIONS. 01 turn down. 02 turn down as a cure for this fault. 03 defer: it cannot be live before 2027, and its \$58,000 plus \$46,000 exceeds the budget. 04 defer to January 2027 and support: it cannot help this fall because of the hiring rule and six months of supervised review. 05 approve in changed form. 06 turn down. 07 turn down: the node can cope, cost would be about \$7.25 a sample, and client consent is needed. 08 defer past November 13, or use a checked form template with no LIMS link. Add: memory setting, unique dual indexes A to D, look-back and extract hold. SCHEDULE. Now: extract hold, interim flag, memory change (class A, allowed any time). April 28: decision and index order. About May 29: indexes arrive. June: four weekly side-by-side runs (295 samples a week fill about one 282-sample pool). Early July: one linked report. About July 22: quality sign-off. Late July: live, with about two weeks to spare. One after the other: new indexes live about July 13, 1,000 parallel samples finish in early to mid-August, sign-off in late August, which is inside the freeze. HOURS. 14 weeks x (46 minus about 27 to 29) = about 240 to 265. Needs: 12 + 80 + 100 + 35 = 227. Adding 64 for the web form gives 291. COST. Extra for indexes is \$1.50 a library: \$15,600 in 2026, \$27,150 in 2027 and \$28,800 in 2028, total \$71,550. Four validation runs at \$4,180 = \$16,720, plus 1,152 libraries x (\$6.20 + \$3.30) = \$10,944, total \$27,664. Using full library kits the four runs cost \$67,754 and three cost \$50,815. With look-back tests of \$6,148 the plan is about \$49,400 in 2026 and \$105,400 through 2028, or up to \$89,500 and \$145,500 with full kits. A contingency on top is fine if the total stays within \$90,000 in 2026.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cause of the unconfirmed detections. The CAPA blames extraction because 10 of 14 cases sat next to a positive well. Joining pipeline\_hits.csv to the i7 and i5 columns in lims\_samples.csv, and to rtqpcr\_confirmations.csv, shows index hopping instead. A professional knows that combinatorial indexes allow a swapped read to land on a valid sample and that unique dual indexes send it to Undetermined. Only 4 of the 64 cases are not explained this way and may be real carryover.
- Released false positives. The SOP says non-regulated targets go out on the sequencing result alone. The same fault therefore produced about 106 suspect results already sent to 12 clients in 61 submissions. Nobody has raised this. A professional treats it as nonconforming work: hold extracts, retest, notify, amend. The 210-day retention rule means evidence is being thrown away each Friday.
- The fixes depend on each other. Review by exception alone, or new indexes alone, leaves reviewers at or over capacity in the peak weeks. Together they bring review well under it. The compute node then has to handle about 850 jobs a week, which needs the memory change. All three are needed.
- The obvious computing answer is wrong. The node looks full because each job reserves 60 GB, as the script and job log show. Use is about 10 GB. The fix is a free class A setting change, but a small tail of grape and cherry assemblies needs a retry at higher memory. Lowering the SPAdes limit (-m 56) in the script to match is a useful extra, not required.
- Both safe-looking shortcuts have a hidden cost. Auto-release would pass 1-to-9-read samples and dormant cherry wood, where reviewers did change results. The 50-read threshold would hide 37 confirmed infections. The requesters' figures are true but tell half the story.
- The calendar and the staff hours do not fit everything. Validating indexes and then the review rule in sequence runs past August 10. The same two reviewers must also do the validation. The work has to be overlapped, and the web form, though it is the loudest client complaint, has to wait or be done without bioinformatics time.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Names index hopping, not extraction carryover, as the main cause of unconfirmed detections, with evidence from the data. | Says the main cause is index hopping (also called index switching or barcode swapping) between libraries pooled with combinatorial dual indexes, and proves it by joining the hits to the index columns. Expected: about 60 of the 64 unconfirmed detections (accept 57 to 62) share an i7 or i5 index with a sample in the same run that has far more reads of the same target (1,000 times or more). Also gives a comparison showing this is not chance or not carryover. Any one is enough: only about 5 of 393 confirmed detections show the same pattern; many strongest sources are on a different extraction plate (about 12 of 60); sitting next to a positive well is common for all samples (about 45%); PvEV control reads or off-panel reads appear only in index-sharing wells. |
| c2 | 7 | Recommends unique dual indexes, sets A to D, and turns down the liquid handler as a cure. | Recommends changing to unique dual indexes (UDI) and specifies the 384-pair sets A to D (PS-40526, \$3.30), because a full run pools up to 288 libraries and set A has only 96 pairs. Also turns down or defers CR-26-02 because better extraction would not stop index hopping. |
| c3 | 8 | Shows reviewer hours are the tightest limit, comparing hours needed in fall 2026 with the 46 available. | Works out review time from the review\_open and review\_close times, dealing with about 36 records left open overnight (median or trimmed, not the raw mean of 10.6 minutes). Expected about 5.5 to 6.0 minutes per sample. Then shows fall 2026 needs about 60 to 70 hours in an average week and 74 to 83 in a peak week (830 samples) against 46 available. Says that faster computing alone would only move the queue to the reviewers. |
| c4 | 8 | Finds that the 60 GB memory request limits the node to four jobs, and fixes it without buying computing. | Shows from the job log that jobs request 60 GB but use about 9 to 10 GB typically (median 9.3, mean 10.2), so memory allows 4 jobs while 64 cores allow 8. Recommends a request of about 24 to 30 GB, doubling jobs to 8 (about 615 a week to about 1,230). Provides for the few large grape and cherry assemblies that need more (13 of 2,005 jobs over 30 GB, 27 over 24 GB, maximum about 50 GB), for example an automatic retry at 60 GB. Turns down CR-26-01 and CR-26-07. |
| c5 | 9 | Shows that memory, index and review changes are needed together, and that no one or two of them is enough. | Explains and quantifies the link: new indexes remove most of the 1-to-9-read samples (about 80% of them) and many false positives, which are the slow reviews, so review by exception then covers far more samples. Gives review hours for at least three cases. Expected for a peak week of 830 samples: today about 76 to 81; review by exception alone about 48 to 54 (over 46); new indexes alone about 65 to 69; both about 31 to 36. Also says the memory change is needed, since the node's roughly 615 jobs a week is below the peak of about 830 plus controls. Accept other sound methods and figures within about 15%. |
| c6 | 9 | Warns that false detections of other targets were already released to clients, counts them, and calls for a look-back. | Realizes that only regulated targets get RT-qPCR, so index-hopping false positives for HLVd, ApMV, ACLSV, GRSPaV and PNRSV went out as Detected. Gives a count of suspect released results of about 106 (accept 85 to 130, depending on the cut-off) and recommends retesting them, telling the affected clients and issuing amended reports, as nonconforming work under ISO/IEC 17025. |
| c7 | 5 | Says to stop the Friday freezer clearance at once so extracts needed for the look-back are not destroyed. | Tells the lab to suspend disposal of RNA extracts now, before the April 28 meeting or as the first action. Notes that some are already past 210 days: about 41 of 106 suspects by April 14 and about 52 by April 28 (accept within 25%, or the same share of the worker's own count). Says those need new samples from the client. |
| c8 | 8 | Changes the auto-release request into batch review by exception, with safe limits and an authorized person signing. | Does not approve CR-26-05 as written. Keeps an authorized reviewer signing each batch, because ISO/IEC 17025 requires results to be reviewed and authorized before release. Limits the fast route to samples that pass QC, have zero on-panel reads, and come from plates with good controls. Sends samples with 1 to 9 reads to individual review, using the data: 53 of 1,557 such samples (3.4%) were changed at review. |
| c9 | 5 | Finds that changed zero-read negatives are all dormant cherry wood and keeps those samples under individual review. | Reports that 26 zero-read, QC-pass samples were changed at review and that every one is cherry dormant cambium (26 of 795, about 3.3%), against 0 of about 6,960 in all other sample types. Excludes dormant cherry from the fast route. |
| c10 | 6 | Turns down the 50-read threshold and shows how many true infections it would miss. | Turns down CR-26-06 and gives the missing half of the CAPA's claim: 37 of the 393 RT-qPCR-confirmed detections (about 9%) also had fewer than 50 reads and would have been reported as Not detected. Says a missed infection in nursery stock is worse than an extra confirmation test. |
| c11 | 8 | Gives a dated plan that gets both validated changes live before August 10 by overlapping their validation work. | The plan allows for the 4-week first order of indexes, three or more side-by-side runs, 1,000 parallel samples for the review rule, report writing and 10 business days of quality review, and both changes go live by August 7. It sees that doing them one after the other misses the freeze (about mid to late August) and overlaps them, for example by using four side-by-side runs (about 1,128 samples) for both. Also acceptable: the review rule tested in May on current indexes, then rechecked on the new-index runs. |
| c12 | 5 | Checks the plan against William and Thomas's free hours, and defers the web form's 64-hour LIMS link. | Works out hours left after spring review, about 220 to 275 from May 4 to August 7 (46 a week less about 27 to 30 of review). Shows that the chosen changes (12 + 80 + 100 hours, plus about 35 for amended reports) fit but the web form's 64 hours do not. Defers CR-26-08 or does a version needing no bioinformatics time. Says paperwork holds do not count against the 10 days, because the clock starts at acceptance. |
| c13 | 5 | Gives correct 2026 and through-2028 costs for the recommended plan, within the \$90,000 limit. | 2026 is about \$45,000 to \$90,000 and includes the extra \$1.50 per library for new indexes (\$15,600 for August to December), validation runs (\$27,664 for four runs by re-indexing existing libraries, or \$50,800 to \$67,800 with full new library kits) and look-back tests (about \$6,100 at \$58 each). Through 2028 is about \$100,000 to \$150,000, including \$71,550 of extra index cost. Figures agree between memo and workbook. |
| c14 | 6 | Gives a reasoned on-time estimate as a range and names the limits that could still break it. | Gives an expected fall on-time rate with a range or confidence and the method behind it. About 90% to 98% is right for the full plan at base forecast. Names both remaining limits with figures: one reviewer absent leaves 20 to 26 hours against about 26 to 36 needed; and sequencing tops out at about 846 client samples a week (3 runs of 282) against 830 base and 930 high. Says what to do if each occurs. |

Fatal mistakes:

- Recommends releasing results with no authorized reviewer, or raising the threshold to 50 reads, as part of the final plan.
- Builds the plan on changes that cannot be live before August 10 (second node, liquid handler, new LIMS or a newly hired reviewer) and still claims the fall target will be met.
- Spends more than the \$90,000 available in 2026, or adds staff before January 2027, without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
