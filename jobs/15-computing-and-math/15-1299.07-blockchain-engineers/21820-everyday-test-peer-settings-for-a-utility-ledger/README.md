# Test peer settings for a utility ledger network

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21820

> **O\*NET task:** Run infrastructure tests to examine the behavior of large peer-to-peer networks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run 36 simulated network tests on three peer-setting profiles and report to a change board which one should ship in January. |
|:---|:---|
| Employer (invented) | Walden Ridge Utility Services, Chattanooga, TN |
| To hand over | Word test report, Excel results workbook, and zip of run files and scripts |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **40 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 40 minutes, 40 minutes, 60 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alejandra Marquez <amarquez@waldenridgeus.coop>  
> **To:** Dakota Alvarez <dalvarez@waldenridgeus.coop>  
> **Date:** Friday, December 11, 2026, 8:47 AM  
> **Subject:** FW: Peer settings for January, what do we have for the board?
>
> Good morning Dakota,
>
> Olga's note is below, and I'd love for this one to be yours. Reggie finished the test plan on Tuesday and the harness is ready to go. Could you run the full matrix and write it up?
>
> Please send me:
>
> - the run report for the change board, as a Word document (WR-TR-031)
> - an Excel workbook with the figures for every run
> - a zip of the run files you used, plus any script you wrote to get the figures
>
> The board has six or seven people on it, and only two of them work on nodes, so put the recommendation up front and include a chart or two where they help. Tuesday noon would be perfect, as that leaves me the evening to read it.
>
> Everything is attached. Reggie suggests doing the reference run first to check your numbers against his. Thank you so much for taking this on. I know the Tri-Cities folks will be grateful too.
>
> Warmly,  
> Alejandra
>
> ---------- Forwarded message ----------  
> **From:** Olga Mitchell <omitchell@waldenridgeus.coop>  
> **To:** Alejandra Marquez  
> **Date:** Thursday, December 10, 2026, 4:22 PM  
> **Subject:** Peer settings for January, what do we have for the board?
>
> Hi Alejandra,
>
> CHG-2026-0418 is on the agenda for Wednesday the 16th at 10. The config push is set for January 12, and Toe River Highlands and Pickwick Shoals come on the week after.
>
> The board will need to know which peer profile we're shipping and that it holds up with the new nodes on. My crew would really like not to spend another evening restarting Tri-Cities nodes by hand like we did in October. Austin will also ask about the LTE bills!
>
> Thanks, and hope you get some rest this weekend.
>
> Olga Mitchell  
> Member Network Operations

Files that came with it ([all of them as text](inputs-as-text.md)):

- [README\_peersim.md](inputs/README_peersim.md) · text, 5 KB
- [WR-TP-014\_RevC\_Peer\_Network\_Test\_Plan.docx](inputs/WR-TP-014_RevC_Peer_Network_Test_Plan.docx) · Word document, 40 KB
- [link\_classes.csv](inputs/link_classes.csv) · CSV table, 1 KB
- [nodes\_2026-12-07.csv](inputs/nodes_2026-12-07.csv) · CSV table, 28 KB
- [peersim.py](inputs/peersim.py) · Python code, 19 KB
- [region\_rtt.csv](inputs/region_rtt.csv) · CSV table, 1 KB
- [run\_reference.json](inputs/run_reference.json) · JSON data, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WR-TR-031\_Peer\_Network\_Test\_Report.docx](output/WR-TR-031_Peer_Network_Test_Report.docx) · Word document, 232 KB
- [WR-TR-031\_Run\_Figures.xlsx](output/WR-TR-031_Run_Figures.xlsx) · Excel workbook, 124 KB
- [WR-TR-031\_Run\_Files.zip](output/WR-TR-031_Run_Files.zip) · ZIP archive, 93 KB

WR-TR-031\_Peer\_Network\_Test\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WR-TR-031_Peer_Network_Test_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WR-TR-031_Peer_Network_Test_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **Subject:** RE: FW: Peer settings for January, what do we have for the board?
>
> Hi Alejandra,
>
> The report (WR-TR-031), the workbook and the zip of run files are ready. I ran the full matrix of 36 runs, after first matching Reggie's reference figures. **The recommendation is profile B**, the only one that met all six criteria with the new nodes on.
>
> | Worst of three runs | A (today) | B | C (vendor default) |
> |---|---|---|---|
> | Tri-Cities rejoins after a cut (limit 120 s) | Never | 31 s | 31 s |
> | Busiest LTE line, 30 days (limit 40 GB) | 34.0 GB | 37.0 GB | 48.7 GB |
> | All six criteria met | No | **Yes** | No |
>
> - **For Olga:** in the simulation, Tri-Cities caught up by itself under B, with no restarts. I also tried a 52-minute cut like October's, and the slowest run took 82 seconds. Until the January 12 push, a region cut would still mean restarting nodes by hand.
> - **For Austin:** B adds about 5 GB a month to the average LTE line, and every line still fits the 50 GB plan. There should be no overage if SCADA and remote access stay within their 10 GB. I had no plan rates, so there is no dollar figure.
>
> The report asks the board to attach two conditions:
>
> 1. **Finish the client upgrades before the push.** On the December 7 inventory, 54 of our 258 nodes were not yet on client 24.10, and the test assumes they all are. They are listed in the workbook. Could you ask who has this in hand, and whether January 12 is realistic?
> 2. **Watch the LTE lines once the new utilities are on.** The test uses November block sizes. If every block grew 13%, in step with the node count, the busiest line would reach 41.5 GB, over our limit. Someone will need to own that check.
>
> These results come from a model. It is within about 5% of the November field capture, but that capture was on today's settings. We have never run peer rotation, the feature that makes B recover, on the live network.
>
> I added a few checks beyond Reggie's plan, including the 52-minute cut and the larger blocks. They are labeled as extra and did not decide the recommendation.
>
> Dakota
>
> Files are in output/:
> - WR-TR-031_Peer_Network_Test_Report.docx
> - WR-TR-031_Run_Figures.xlsx
> - WR-TR-031_Run_Files.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommendation is clear and well supported. Rerunning the supplied files reproduced the main test figures exactly. The few missing helper scripts cover side figures, which are correct and do not affect the board's decision.
- **Nothing** (counts). The recommendation is clear and supported. Rerunning the supplied files reproduced all the main test figures exactly. The missing code covers only a few side figures, already confirmed correct, and would not change the board's decision.
- **Nothing**. The recommendation is clear and sound. Rerunning all the planned tests from the supplied files gave identical figures. A few supporting percentages and one chart lack their small scripts, but they change nothing the board decides.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The request asked for every script written to get the figures. The zip lacks the code behind the cellular-only repeat-block shares (46, 54, 62 %), the Figure 1 line and the workbook's cross-checks. The figures are correct but cannot be traced from the files. *(missing)*

The verdict: The report clearly recommends profile B, and rerunning every test reproduced its figures exactly. The explanations are sound and the limits are stated openly. The only gap is that a few supporting scripts were left out of the zip, which does not change any result.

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
| What it does best | A first page a lay board can act on, backed by all 36 runs, plain explanations, and useful extra checks such as the 52-minute cut. | Page one gives a clear, correct recommendation with measured results for every criterion and two practical conditions, including 54 nodes still needing upgrades. | It gives a clear, correct recommendation on page one, backed by a full test matrix that reproduces exactly from the supplied files. |
| What holds it back | The zip omits the code behind the cellular repeat-block shares, Figure 1 and the workbook cross-checks, so those cannot be retraced. | The zip omits the code behind a few secondary figures and Figure 1, so those cannot be traced from the files. | The zip omits the code behind the cellular repeat-block shares, the first chart and the cross-checks, so those figures cannot be traced. |
| Why this grade | The recommendation is correct, up front and fully supported. It spots 54 nodes not yet upgraded and a thin data margin, which many would miss. The only gap is a few missing helper scripts. | All 36 tests were run and scored correctly, and the answer is plain to non-specialists. It also checks a full-length outage and traffic growth, which most would skip. The missing helper scripts change nothing for the board. | All 36 tests were run and scored correctly, and rerunning them gave identical figures. The board gets a plain answer, the un-upgraded nodes are flagged, and useful extra checks cover data growth and an October-length outage. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 36 tests were run, the recommendation is sound and up front, and three runs I repeated matched. The larger-blocks warning is cautious, but the report says short samples run high, and watching those lines is sensible anyway.
- **Nothing** (the middle answer). Rerunning all 36 tests gave identical figures, and the recommendation is right and clearly explained. The growth warning is cautious but follows the plan's own measure, and watching data use is sensible anyway. The other faults change no decision.
- **Nothing**. Rerunning all the tests gave identical figures, and the recommendation follows the plan's rules. The growth warning is cautious, but the report explains that short samples run high, and watching data use remains sensible advice.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Rerun the 13% bigger-block check over four hours, then correct the figure and over-limit warning on page 1, in the extra-checks table and message, and update the run files.
- **40 minutes** (counts). Rerun the 13% bigger-block case over four hours, then correct the figure and over-limit warning on page 1, in the extra-checks table, the message and the run files.
- **60 minutes**. Rerun the 13% growth case over four hours, then replace the 41.5 GB over-limit warning with about 38 GB, within limit, in the report, message, workbook and run files.

### Confirmed mistakes

Mistakes that matter:

1. Page 1 and the message say 13% bigger blocks would push the busiest cellular line to 41.5 GB, over the 40 GB limit. That scales up a 15-minute sample the report itself says runs high; four-hour runs give about 38 GB, within the limit. *(reasoning or advice)*

Slips that would do no harm:

1. The report says 46%, 54% and 62% of blocks reaching cellular nodes were repeats. The figures are right, but the workbook shows only a different all-nodes share and no supplied script calculates them, though scripts were requested. *(missing)*
2. The workbook says its shaded limits drive the pass and fail results. Two of them, the zero limits for snapshots where the network was not connected, feed no formula, so changing them does nothing. The results shown are still correct. *(does not work)*

The verdict: The report correctly recommends profile B, and its test figures held up when all 36 runs were repeated. Its main fault is warning the board that modest block growth would break the cellular data limit, when longer runs stay just inside it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It puts a clear, correct recommendation on page one, backed by all 36 runs and a plain explanation of why today's settings fail. | It runs all 36 tests correctly, recommends profile B up front, and explains to non-specialists why today's settings leave Tri-Cities stuck. | It leads with a correct, fully tested recommendation and explains in plain words why today's settings get stuck and profile B recovers. |
| What holds it back | The page-one warning of 41.5 GB on the busiest cellular line rests on short samples the report itself says run high. | Page 1 warns of 41.5 GB if blocks grow, without saying the short sample runs high and longer runs stay within the limit. | Page 1 warns that modest block growth breaks the 40 GB limit, relying on a short sample the report itself says runs high. |
| Why this grade | The board gets the right choice, tested fully and explained plainly, with useful extra checks and files to repeat it. One growth warning is overstated, but it errs on the cautious side and leaves the decision unchanged. | The recommendation is right, tested in full and readable by a mixed board. It also flags 54 nodes not yet upgraded and tests an October-length cut. One growth warning is overstated, but it errs on the cautious side. | All 36 tests were run and the right settings recommended, in a four-page report non-specialists can follow. It also flags 54 nodes needing upgrades. One growth warning is overstated, but it errs on the cautious side. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the reference run, all 36 matrix runs and the 16 extra checks from the submitted zip. The scored CSVs matched the submitted figures/ and figures\_extra/ exactly.
- Compared the harness, README, CSV inputs and reference file in the zip with inputs/: byte-identical. The run files match plan sections 2 to 4 on profiles, timings, seeds and node statuses.
- Read the scoring script against plan section 5 (eligible pairs, nearest rank, settled nodes, rejoin, join, LTE scaling): correct.
- Rescored with interval end points excluded: no criterion 1, 2, 3, 5 or 6 result changed, as the report says.
- Checked every row of the workbook sheets Runs, LTE nodes and Snapshots against my own rerun: no differences.
- Checked the Summary formulas and pass/fail results: A fails criterion 4, C fails criterion 6, B passes all six. The recommendation is right.
- Checked the inventory claims: 258 in service, 34 planned, 55 Tri-Cities nodes, LTE nodes 84 to 99, and 54 nodes not on client 24.10 with 8 in Tri-Cities. All correct, and the upgrade list matches exactly.
- Checked the LTE text: averages 27.7, 32.8 and 44.5 GB, repeat blocks 46, 54 and 62 %, and profile C over 40 GB on 98 or 99 of 99 lines. All correct.
- Logged every dial in the profile A region-cut runs: the last dial came 303 to 339 s after the cut and none came after restoration. The 'within six minutes' and 'not one node tried' statements hold.
- Checked the extra-check claims (52-minute cut, 13 % growth, 258 nodes, four-hour run) and the figures in the cover message: all match the runs.
- Looked at all four report pages and both charts: readable, and they match the data and the text.

Inspector 2:

- Reran the reference run, all 36 matrix runs and the 16 extra runs with the supplied peersim: per\_run, snapshots and lte\_nodes CSVs came out byte-identical to the zip's figures/ and figures\_extra/.
- Wrote a separate scorer from section 5 of the plan: T50/T95/T99, coverage, connectivity, fewest peers, rejoin, join and LTE figures all agree. B is the only profile that meets all six criteria.
- Rescored with strict interval ends and settled-only paths: no pass or fail changes, as the report says.
- Compared the workbook's Runs, LTE nodes and Snapshots sheets with my rerun: no wrong values. Summary formulas point to the right rows.
- Checked the run files against plan sections 2 to 4 (profiles, seeds, times, events, snapshots): correct.
- Checked the node counts: 258 + 34 = 292, 55 in Tri-Cities, 84 to 99 LTE, 54 not on client 24.10 with 8 of them in Tri-Cities. All correct.
- Instrumented S3 profile A: last dial at 543 to 579 s and none after restoration, as stated. Profile B had 30, 33 and 41 cross-links at 870 s, as stated.
- Checked 260 power losses per S2 run and the LTE repeat shares of 46/54/62 %: correct.
- Ran the 13 % larger block case for four hours on seeds 101, 102 and 103: busiest LTE line 38.0, 38.2 and 38.2 GB, with no node over 40 GB. This contradicts the report's 41.5 GB warning.
- Looked at all four report pages and a sample of the workbook pages: charts match the data and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: ship profile B (dial target 8, max 30 peers, 60 s rotation). It is the only profile that meets all six criteria in all three seeds. A fails only criterion 4; C fails only criterion 6.
   - The work **agrees**
2. S3 region cut, rejoin time for seeds 101/102/103: A never rejoins (all 55 Tri-Cities nodes still behind and the network in two parts at the end, 1500 s); B 7.2 / 30.6 / 7.1 s; C 5.4 / 15.9 / 30.5 s. Limit 120 s. B and C are connected at every snapshot from 960 s on.
   - The work **agrees**
3. Why A stays split: keepalive drops the cross-region peers within 30 s, both sides refill their outbound slots from their own side during the 10-minute cut, and with rotation off a node at its dial target never dials again. Cross-region connections in A stay at 0 from 270 s to the end; in B they go from 0 to 30-41 by 870 s and 72-83 by 900 s.
   - The work **agrees**
4. S1 LTE data, highest line per 30 days for seeds 101/102/103: A 32.7 / 34.0 / 32.4 GB; B 37.0 / 35.8 / 35.7 GB; C 47.9 / 46.4 / 48.7 GB, with 98 or 99 of 99 LTE nodes over the 40 GB limit. B's worst line leaves about 3 GB (8 %) of headroom. Formula: (bytes\_in + bytes\_out) / 900 s x 2,592,000 s.
   - The work **agrees**
5. S1 arrival delay, T95 for seeds 101/102/103: A 668 / 663 / 663 ms; B 402 / 432 / 397 ms; C 257 / 237 / 241 ms. T99: A 847 / 841 / 835 ms; B 795 / 800 / 803 ms; C 759 / 755 / 758 ms. All pass 750 and 1,000 ms. T99 barely moves between profiles because the tail is announced blocks that wait the fixed 500 ms before a fetch.
   - The work **agrees**
6. S1 and S2 coverage is 100 % for every profile and seed, and every snapshot is connected. Fewest peers on a settled node: S1 A 5, B 8, C 14; S2 A 5, B 6, C 6 to 8. Criteria 2 and 3 pass for all.
   - The work **agrees**
7. S4 join time (the later of slots filled and caught up): A 30 s, B 40 s, C 60 s in every seed. All 34 nodes hold the earlier blocks within about 11 s. All pass 120 s.
   - The work **agrees**
8. Reference run check: T50 133 ms, T95 626 ms, T99 826 ms, coverage 100 %, highest LTE line 34.8 GB, matching the README.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
