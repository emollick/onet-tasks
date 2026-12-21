# Write the R4.2 blockchain staging test report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21821

> **O\*NET task:** Test the security and performance of blockchain infrastructures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw load, failover and security test output from a water hauler's shared ticket ledger into a test report with a go or no-go recommendation. |
|:---|:---|
| Employer (invented) | Twelve Mile Bayou Water Services, LLC, Shreveport, LA |
| To hand over | Word test report and Excel results workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Natalie Brown <natalie.brown@twelvemilewater.com>  
> **To:** Janet Mendoza <janet.mendoza@twelvemilewater.com>  
> **Date:** Wednesday, October 14, 2026, 4:52 PM  
> **Subject:** Fwd: R4.2 test report for the members
>
> Hi Janet,
>
> I hope the week is treating you kindly. Hassan and Grace finished the R4.2 staging runs this afternoon, and everything they collected is attached. Could you turn it into the test report, please? Opal's note is below.
>
> Two files, by end of day Friday:
>
> - **RTL-TR-042, the test report (Word).** Follow the layout of Gabriel's R4.1 report. Give a result for every criterion and check in the plan, the findings with ratings and fixes, how R4.2 compares with R4.1, and your go / no-go recommendation.
> - **RTL-TR-042_results (Excel).** The numbers behind it: each load step, the criteria table and the findings register.
>
> The plan has the definitions and the rules for the recommendation. Hassan's run notes say which runs to use.
>
> I'll review it on Monday morning before it goes to Opal. Thank you so much for picking this up. I know it's a lot of rows!
>
> Warmly,  
> Natalie
>
> ---------- Forwarded message ----------  
> **From:** Opal Parker <opal.parker@twelvemilewater.com>  
> **To:** Natalie Brown  
> **Date:** Wednesday, October 14, 2026, 11:20 AM  
> **Subject:** R4.2 test report for the members
>
> Hi Natalie,
>
> The members meet on Tuesday the 20th, and I'd love to have the R4.2 report in their packet. Charlotte Collins at Cypress Bend will be reading for the members, and she isn't an engineer, so a first page she can follow on her own would be a real kindness. Her engineers will read the rest.
>
> She has already asked me whether the ledger will cope once Sligo Ridge and Bodcau join. Could the first page answer that?
>
> Many thanks to you and the team,  
> Opal

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RTL-TP-042\_R4.2\_test\_plan.docx](inputs/RTL-TP-042_R4.2_test_plan.docx) · Word document, 41 KB
- [RTL-TR-041\_R4.1\_test\_report.docx](inputs/RTL-TR-041_R4.1_test_report.docx) · Word document, 87 KB
- [blocks.csv](inputs/blocks.csv) · CSV table, 101 KB
- [node\_metrics.csv](inputs/node_metrics.csv) · CSV table, 437 KB
- [rpc-02\_config.toml](inputs/rpc-02_config.toml) · TOML file, 1 KB
- [run\_notes\_R4.2.txt](inputs/run_notes_R4.2.txt) · text, 3 KB
- [security\_checks\_R4.2.txt](inputs/security_checks_R4.2.txt) · text, 13 KB
- [tx\_log.csv](inputs/tx_log.csv) · CSV table, 1.8 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RTL-TR-042\_R4.2\_test\_report.docx](output/RTL-TR-042_R4.2_test_report.docx) · Word document, 126 KB
- [RTL-TR-042\_results.xlsx](output/RTL-TR-042_results.xlsx) · Excel workbook, 26 KB

RTL-TR-042\_R4.2\_test\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RTL-TR-042_R4.2_test_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RTL-TR-042_R4.2_test_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Natalie,
>
> The R4.2 test report and its results workbook are ready for your review on Monday. My recommendation is **go with conditions**. Every Must is met, one Should is missed, and three security findings are open: one High, one Medium and one Low.
>
> **Charlotte's question:** yes, the ledger will cope once Sligo Ridge and Bodcau join. It kept up at 30 transactions a second, three times the peak we expect with them on board. The first page says this in plain terms. R4.2's ceiling is about 9% lower than R4.1's, because creating a ticket now stores more.
>
> **Conditions before October 24:**
> 1. **Open port on rpc-02 (High).** Port 8546 answers from the partner VPN with no token and allows admin commands.
> 2. **rpc-02 staging certificate (Medium).** It expires November 9. Production certificates are fine.
> 3. **Restart after losing two validators (the missed Should).** The next block took 133 seconds against a limit of 60. Nothing was lost. My explanation fits the timing exactly, but I haven't checked it against the node logs. The proposed fix, restarting all validators together, is untested.
>
> The Low finding is the val-03 metrics port, still open from R4.1. It doesn't hold up the cut-over.
>
> **Before this goes to Opal:**
> - **Can Hassan check port 8546 on the production gateways now?** The test files only cover staging. The setting came from an August ticket map trial marked "gpeters", so Gabriel may know whether it is still needed.
> - **Are you comfortable sending members a report that names an open port?** I set that fix for Monday the 19th so it can be closed before Tuesday's packet.
> - **Do the owners and dates work?** They are my proposals; Hassan and Grace haven't confirmed them.
>
> **Worth knowing:**
> - I used L4R for 30 TPS and left out L4, as Hassan's notes say. The soak totals also come from his notes, because the per-transaction file wasn't kept.
> - Memory growth on rpc-02 was 8.9% against a 10% limit. It passes, but should be watched after cut-over.
> - The report is marked as a draft for your approval, so that line needs changing once you sign off.
>
> Files are in output/:
> - RTL-TR-042_R4.2_test_report.docx
> - RTL-TR-042_results.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The main figures match the raw logs, every test and check has a result, and the recommendation follows the plan's rules. The first page answers the members' question plainly, so it is ready for Natalie's review.
- **Nothing** (counts). The speed figures I recalculated from the raw logs match, every check in the plan has a result, and the recommendation follows the plan's rules. The first page answers the members' question in plain words.
- **Nothing**. Every test and check in the plan has a result, and the figures I checked match the raw logs. The recommendation follows the plan's rules, and the first page answers the members' question in plain words.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report answers the members' question plainly on page one, gives a result for every test, and reaches the right "go with conditions" recommendation. Its key figures match the raw logs when recalculated, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Its first page gives a non-engineer a clear yes on the new members, a rule-based recommendation and three owned, dated conditions. | Correct figures lead to a rule-based recommendation, with a plain first page that directly answers whether the ledger will cope with two new members. | It applies the plan's rules correctly and gives the members a plain first-page yes on capacity, backed by traceable figures. |
| What holds it back | Many workbook figures are pasted values rather than formulas tied to raw logs, and some first-page wording is still slightly technical. | Measured values in the workbook are pasted in rather than traceable to the raw logs, and the restart explanation remains unconfirmed in node logs. | The engineering pages are dense, and the cause of the slow restart is inferred from timing rather than confirmed in logs, as it admits. |
| Why this grade | Every test has a correct result, the bad run is excluded, and the security ratings and recommendation follow the plan's rules. It also explains the slow restart and says what is unproven, which most engineers would not do. | Load figures I recomputed from the logs match. It covers every check, rates the security hole correctly, explains the slow restart carefully, and gives a non-engineer a clear first page. Few professionals would do all this so cleanly. | Every criterion and check has a correct result, the bad test run is excluded, and the security risk is rated properly. It explains the slow restart with a testable fix, and a non-engineer can follow page one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures I recalculated from the raw logs support every result, the recommendation follows the plan's rules, and the first page answers the member's question plainly. Open decisions are flagged for the manager's normal review.
- **Nothing** (counts). The figures match the raw test logs, every criterion and check has a result, and the recommendation follows the plan's rules. The first page answers the member's question plainly. It is ready for Natalie's Monday review.
- **Nothing**. The load-test figures I recomputed match the raw logs, every test and security check has a result, the recommendation follows the plan's rules, and page one answers the member's question plainly. Open decisions are flagged for the reviewer.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report answers the members' question plainly on page one, and its results match the raw logs. It rates the security gaps correctly and reaches the recommendation the test plan's rules require. No real mistake was found.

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
| What it does best | It answers the member's question plainly on page one, backed by correct results for every criterion and a recommendation that follows the plan's rules. | It answers the member's question plainly on page one and backs every result with correct, traceable figures and well-reasoned security ratings. | Every result follows the plan's definitions, and the slow restart is explained from timing evidence while openly saying the node logs have not confirmed it. |
| What holds it back | The explanation and fix for the slow restart are unconfirmed, and many workbook figures are pasted values that cannot be traced to the logs by formula. | The slow-restart fix is untested and its cause unconfirmed in the logs, though the report says so openly. | The first page is still dense for a non-engineer, and the member-facing report names an open port, which it leaves Natalie to decide on. |
| Why this grade | Every check has a correct result, the bad run was left out, and the security risk is rated sensibly. The first page suits a non-engineer, and the message raises the right questions before release. | Every test is reported correctly, the recommendation follows the plan's rules, and a non-engineer can follow page one. It also explains the slow restart and flags production risks that many professionals would miss. | The figures hold up, every criterion and check has a result, and the recommendation follows the plan's rules. The first page answers the member's question directly, and the cover message raises the decisions the manager needs to make. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load steps L1, L2, L3, L4R and L5 recomputed from tx\_log.csv, blocks.csv and node\_metrics.csv using the plan's 30 s warm-up and 150 s window: counts, committed TPS, p50/p95, failure rates, block fill, intervals, CPU, pool depth and drain time all match the report and workbook
- L4 excluded and L4R used, as the run notes require; the L4 column is labelled not used
- Gas per call recomputed: create 191,399, accept 71,247, settle 118,299. The ceiling of about 35 TPS and the +21% change match
- Heap growth recomputed: rpc-02 is highest at 8.5% to 8.9% depending on how boundary samples are treated, inside the 10% limit; its average did not fall in the idle hour
- Storage projection recomputed by the plan's method: 130.4 GB, 52% of volume, and 128.4 GB at 2,400 tickets a day; both match
- F1 recomputed: longest gap 7 s, p95 6.22 s, average interval 3.36 s, 30 of 89 blocks in a second round, 5,997 accepted and all with receipts, val-03 back at the head in 45 s; all match
- F2 recomputed: last block 10:01:58, next block 10:05:43 in round 5 proposed by val-03, 133 s after the start command, longest wait 225.6 s, 2,996 accepted and none lost; all match, and R-03 is correctly Not met
- SEC-01 to SEC-10 checked against Grace's output and the plan's port table: every result is right, including 8546 and 9545, the 26 days left on the rpc-02 certificate, and the two closed and one still open R4.1 findings
- Ratings checked against the plan's scale (High, Medium, Low) and the recommendation against section 7: go with conditions is correct
- R4.1 comparison figures checked against RTL-TR-041: all match
- Names, owners, dates and weekdays checked against the plan and emails: consistent
- Workbook formulas traced: no error values, links go to the right cells, and the displayed figures agree with the report
- All report and workbook page images viewed: charts match the data, the summary fits on page 1 and answers the Sligo Ridge and Bodcau question, and no text is unreadable
- Message claims checked against the files: the 9% lower ceiling, soak totals from the notes, the gpeters config comment and the untested restart fix are all accurate

Inspector 2:

- Recalculated every load step (L1, L2, L3, L4R, L5, and L4) from tx\_log, blocks and node\_metrics using the plan's window rules: throughput, p50/p95, failure rate, block interval, block fill, CPU and pool depth all match the report and workbook.
- Recalculated average gas per call and the gas ceiling (191,399 / 71,247 / 118,299; about 35.4 TPS against 38.8 for R4.1): matches.
- Confirmed L4 was left out and L4R used, and that the soak totals match Hassan's run notes.
- Recalculated heap growth: rpc-02 comes out at 8.5% to 9.1% depending on which edge scrapes are counted. The reported 8.9% is inside that range and P-07 passes either way.
- Recalculated storage: 3.75 MB an hour idle, 0.0078 MB a ticket, 130.4 GB in 12 months, 52% of the volume; 128.4 GB at 2,400 tickets a day. All match.
- Recalculated F1: longest gap 7 s, p95 6.22 s while val-03 was down, 30 of 89 blocks needed a second round, 5,997 accepted all got receipts, val-03 level with the head at 45 s. All match.
- Recalculated F2: last block 10:01:58, next block 10:05:43 in round 5 proposed by val-03, 133 s after the start command, no accepted transaction lost. R-03 is correctly Not met, and the round-timer explanation fits and is marked as unconfirmed.
- Checked SEC-01 to SEC-10 against Grace's output, rpc-02\_config.toml and the R4.1 report: results, the High/Medium/Low ratings, 26 days left on the certificate, and closed/open statuses are right.
- Applied the plan's section 7 rules: every Must met, no Critical open, the missed Should and the High and Medium findings fixable by configuration or procedure. Go with conditions is right.
- Checked R4.1 comparison figures against RTL-TR-041: all match.
- Traced workbook formulas and links and looked for error values, hidden sheets and stray comments: none found, and the results agree with the Word report.
- Viewed all Word pages and the workbook pages: readable, the chart matches the table, and the first page answers Charlotte's question in plain terms.
- Checked what was asked for: both files, the R4.1 layout, a result for every criterion and check, findings with ratings and fixes, comparison and recommendation are all there. The message agrees with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Load steps (150 s window after 30 s warm-up, using L4R not the aborted L4): committed TPS 4.98 / 9.97 / 19.95 / 29.93 / 34.75 at 5/10/20/30/40 offered (99.6, 99.7, 99.8, 99.8, 86.9%); p50 1.50 / 1.55 / 1.61 / 1.87 / 18.5 s; p95 2.41 / 2.45 / 2.52 / 3.17 / 28.9 s; failure rate 0.13 / 0.13 / 0.23 / 0.22 / 0.20%. P-01 to P-04 all met.
   - The work **agrees**
2. P-05: sustainable throughput is 30 TPS. Limit is the 9,000,000 block gas limit: blocks are about 99% full at 40 TPS and the pool passes 1,000 pending, while validator CPU is about 42%. Average createTicket gas rose from 158,210 (R4.1) to about 191,400 (+21%), accept and settle unchanged, average about 127,000 per transaction, so the ceiling fell from about 38 to 39 TPS to about 35 (9,000,000 / 127,000 / 2 s). Committed at 40 TPS fell from 38.17 to 34.75.
   - The work **agrees**
3. P-06 met: average interval at 20 TPS 2.0 s, longest 2 s. P-07 met: highest average CPU at 20 TPS about 41% (rpc-01); heap growth in the soak highest on rpc-02 at about 8.7% (limit 10%), up from a highest of 3.1% in R4.1, worth watching. P-08 met: idle 3.75 MB/h, about 0.0078 MB per ticket (soak growth 194.8 MB less 7.5 MB idle, over 24,000 tickets), about 41.7 GB a year plus 88.75 GB now = about 130.4 GB, 52% of 250 GB.
   - The work **differs, and the work is right**: Only rpc-02 heap growth differs: recomputing the plan's 30-minute windows gives 8.9 to 9.0%, not 8.7%. All else matches.
4. R-01 met: with val-03 down, longest gap 7 s, average interval about 3.3 s (every third block goes to round 1), p95 about 6.2 s, every accepted transaction has a receipt (only 3 rejected at submission in F1). R-02 met: val-03 at the head by the 09:37:45 sample, about 45 s after the start command.
   - The work **agrees**
5. R-03 (Should) not met: start command 10:03:30, next block 10:05:43 CDT = 133 s against 60 s; block 6454185 is round 5 and the total gap is 225 s. Cause is the QBFT round timeout doubling from 4 s while there is no quorum. No fork and no accepted transaction lost. Fixable by procedure, such as restarting all validators together so they begin again at round 0, then retesting.
   - The work **agrees**
6. New findings: High, rpc-02 WebSocket 8546 reachable from partner VPN and office VLAN with no token and with ADMIN and TXPOOL enabled (admin\_removePeer succeeded); cause is the ws block in rpc-02\_config.toml left from an August trial; fix is to disable or bind locally and restrict it. Medium, rpc-02 staging certificate expires 2026-11-09, 26 days after the test against a 45-day minimum; production certificates run to 2027-09-15. SEC-03, 05, 06, 07, 08 and 09 met.
   - The work **agrees**
7. Retest of R4.1 findings: S41-01 closed (val-03 key file now 0600); S41-02 closed (TLS 1.1 not offered on rpc-01); S41-03 (Low) still open on val-03 port 9545 from the office VLAN, fixed on val-04.
   - The work **agrees**
8. Recommendation under plan section 7: go with conditions. Every Must is met and no Critical is open, but the High finding, the Medium finding and missed R-03 must be fixed and retested before October 24. The ledger copes with the two new members: expected peak 10 TPS, design target 20, sustained 30. A good report may add that with one validator down the ceiling is about 21 TPS, only just above the design target.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
