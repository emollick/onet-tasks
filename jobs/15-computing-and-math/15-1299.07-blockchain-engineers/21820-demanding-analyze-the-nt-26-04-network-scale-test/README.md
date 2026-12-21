# Analyze the NT-26-04 network scale test

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21820

> **O\*NET task:** Run infrastructure tests to examine the behavior of large peer-to-peer networks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze raw captures from three peer-to-peer network test runs, decide whether the network can grow to 2,400 nodes, and specify new settings and the next run. |
|:---|:---|
| Employer (invented) | Uwharrie Grid Exchange Cooperative, Charlotte, NC |
| To hand over | Word report (six pages at most), Excel results workbook and YAML configuration file |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **1 hour 30 minutes**, so 95% of a person's time is saved (three judges: 85 minutes, 1 hour 30 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Vincent McCoy <vmccoy@uwharriegx.coop>  
> **To:** Tyler Armstrong <tarmstrong@uwharriegx.coop>  
> **Date:** Monday, September 14, 2026, 7:52 AM  
> **Subject:** NT-26-04: need this finished for Thursday
>
> Tyler,
>
> Curtis got the three scale runs done last week and is now on leave and out of reach. I need you to take the captures and finish the job. His handoff note is in the folder with the test plan, the raw captures and logs, the fleet config, the testbed script, Luis's onboarding schedule and Patrick's August ops report.
>
> Andre Harvey takes this to the Member Onboarding Committee on Thursday. They decide whether Wave 1 goes live on October 5 and whether we keep going to 2,400 nodes by January. I want our answer to hold up a year from now.
>
> What I need to know:
>
> - How the network behaved in each run, and whether it met the plan's criteria.
> - Whether we can go to 2,400 on Luis's schedule with the settings we run today. If not, how far we can go, what stops us, and what to change.
> - What we could lose (a site, a carrier, a slice of nodes) before the ledger stops doing its job.
> - What to run next. We have the lab cage for two weeks from September 21, same 20 hosts. Spell out the run so someone else could set it up and call pass or fail.
>
> Send me, by end of day Wednesday:
>
> 1. **NT-26-04_report.docx.** Six pages at most. The first page has to work on its own for Andre, who is not an engineer. The rest is for me and the network team. Use charts where they help.
> 2. **NT-26-04_results.xlsx.** The numbers behind the report, by run, laid out so I can trace any figure back to the captures.
> 3. **uledger-2400.yaml.** The full config you want on the next run, ready to load, with a short comment on each value you changed and why.
>
> Where you had to estimate something, say so and tell me how good the estimate is. Don't send me a list of options. Pick one and stand behind it.
>
> Vincent

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Curtis\_handoff\_2026-09-11.eml](inputs/Curtis_handoff_2026-09-11.eml) · email, 1 KB
- [NOR-2026-08\_network\_operations.pdf](inputs/NOR-2026-08_network_operations.pdf) · PDF, 5 KB
- [NT-26-04\_test\_plan\_revC.docx](inputs/NT-26-04_test_plan_revC.docx) · Word document, 39 KB
- [arrivals.csv](inputs/arrivals.csv) · CSV table, 1.4 MB
- [blocks.csv](inputs/blocks.csv) · CSV table, 16 KB
- [harness.log](inputs/harness.log) · log, 172 KB
- [mesh\_links.csv](inputs/mesh_links.csv) · CSV table, 713 KB
- [nodes.csv](inputs/nodes.csv) · CSV table, 112 KB
- [onboarding\_schedule\_rev6.xlsx](inputs/onboarding_schedule_rev6.xlsx) · Excel workbook, 13 KB
- [shape\_host.sh](inputs/shape_host.sh) · shell script, 3 KB
- [trace\_r2.csv](inputs/trace_r2.csv) · CSV table, 422 KB
- [uledger.yaml](inputs/uledger.yaml) · YAML, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NT-26-04\_report.docx](output/NT-26-04_report.docx) · Word document, 238 KB
- [NT-26-04\_results.xlsx](output/NT-26-04_results.xlsx) · Excel workbook, 302 KB
- [uledger-2400.yaml](output/uledger-2400.yaml) · YAML, 3 KB

NT-26-04\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NT-26-04_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="NT-26-04_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Vincent,
>
> The report (five pages), the workbook and the config for the next run are done. My answer is to hold Wave 1. Move it to October 26, on condition that new settings pass the cage run and then hold up on the live network. On that plan we reach 2,400 nodes on February 1, not January 11.
>
> **The runs did not all pass.** Curtis's figures reproduce exactly, but they don't hold up:
>
> | Criterion | Result |
> |---|---|
> | A1, speed | Passes at 508, 751 and 793 ms once clock errors are removed. It isn't evidence for growth: containers on the same host skipped the WAN delay and carrier NAT. |
> | A2, delivery | Fails in R3, at 99.34% against 99.5%. The summary left out the 120 killed nodes. |
> | A3, churn | Fails, because A2 fails in R3. |
> | A4, gateway data | Fails in every run, at about 36 GB against 28. The summary counted received payload only. |
>
> The live network is the better guide. It ran at 1,060 ms in August with 640 nodes, about twice the lab figure at similar size.
>
> **Growth**
> - **Today's settings:** these carry us to about 720 nodes. Wave 1 would reach about 1,460 ms against the 1,200 limit. Raising `max_peers` to 200 does not fix it.
> - **New settings:** core nodes do most of the block forwarding. I forecast about 670 ms at 2,400.
>
> **Losses**
> - **Charlotte:** CLT1 holds 13 of the 21 validators, and losing it stops the ledger. Move seven out before the power work on November 14.
> - **Fourth site:** we need one, because no three-site split survives losing any one site.
>
> **How good the estimates are**
> - **Today's settings:** good to about 10%. The model gave 1,108 ms for the live network against 1,060 measured.
> - **New settings:** about 25%, because nobody has run them.
> - **Gateways rejoining after a carrier outage:** I have no forecast. The cage run tests it.
>
> **Before Thursday and the cage run**
> - **Quote:** the RDU1 half-rack quote expires September 30. I don't have the price.
> - **SIM overage:** it starts October 1, at about \$8,900 a month until the new settings are live.
> - **Votes:** I assumed a block needs 15 of 21 equal votes. Please confirm that before any validator moves.
> - **Cage size:** the hosts don't have the memory for 2,400 nodes. The run is 1,440 with the same mix, so the live network after Wave 3 has to confirm the last step.
> - **Not yet run:** I had no `uledgerd` or cage host here. The config is checked for YAML, known keys and gossipsub limits, and the corrected shaping script for syntax only. The pre-run checks cover both.
>
> Everything is in `output/`:
> - NT-26-04_report.docx
> - NT-26-04_results.xlsx
> - uledger-2400.yaml

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The main answer, to hold Wave 1 and prove new settings first, is sound and well supported. But the next test could wrongly fail or not start as written, and the committee's page omits an urgent fix.
  - Rewrite the pass marks for the Charlotte cut so blocks published by the cut-off validators are not counted, in both report and workbook; otherwise good settings would fail. (25 minutes)
  - Put back the steps in the replacement lab script that create the container network and connect each host to it, then recheck the script. (20 minutes)
  - Make the report and workbook give one identical list of pass marks, including the larger-block run, the memory limit and how cut-off machines are counted. (20 minutes)
  - Say on page 1 that seven validators must leave Charlotte before the November 14 power work, and add it to the committee's decisions. (10 minutes)
  - Correct the claim that one slot in twelve misses while a site is down; with six publishers gone it could be about one in three. (10 minutes)
- **1 hour 30 minutes** (counts). The analysis, the decision to hold Wave 1 and the new settings are sound and usable. But the next lab test could not be set up or judged fairly as written, and page 1 omits an urgent fix.
  - Rewrite the Charlotte-cut pass marks, in report and workbook, to count only blocks published by validators still connected; as written, good settings would fail. (20 minutes)
  - Put back the lab script's missing steps that create the container network and connect each host to it, then recheck the script. (30 minutes)
  - Add to page 1 that seven validators must move out of Charlotte before the November 14 power work, so the committee sees the fix. (10 minutes)
  - Make the report and workbook pass lists identical, settling whether run D delivery, the memory limit and cut-off machines count. (15 minutes)
  - Correct the claim that one slot in twelve misses while a site is down, allowing for the lost site's own turns to publish, about one in three. (15 minutes)
- **1 hour 35 minutes**. The main answer, to hold the October launch and change the settings, is well supported and usable. But the next lab test could not be set up or judged fairly as written, and page 1 omits an urgent fix.
  - Rewrite the Charlotte cut pass marks in report and workbook so only blocks published by still-connected validators count; otherwise the test fails even when the new settings work. (25 minutes)
  - Put back the lab script steps that create the container network and connect each host to it, then recheck the script. (25 minutes)
  - Make the report and workbook give one identical pass list, settling the larger-block delivery test, the memory limit and how cut-off machines are counted. (20 minutes)
  - Add to page 1 that seven validators must leave Charlotte before the November 14 power work, so the committee sees the fix beside the warning. (10 minutes)
  - Correct the claim that one slot in twelve misses while a site is down; with six block publishers gone it could be about one in three. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The pass marks for the Charlotte cut count blocks published by the six validators being cut off. Those blocks cannot reach the rest of the network, so the test would fail even if the new settings work. Only blocks from reachable validators should count. *(reasoning or advice)*
2. The replacement lab script leaves out the old script's steps that create the container network and connect each host to it, and nothing else supplies them. On freshly set-up hosts the test machines could not reach each other. *(does not work)*
3. Page 1 warns that losing Charlotte stops the ledger and mentions power work on November 14, but never gives the fix. Moving seven validators out before that date appears only on page 4, so the committee would miss it. *(missing)*
4. The report says about one slot in twelve would miss while a site is down. That counts only late votes. Six of the 21 validators that publish blocks would also be gone, so unless others take over, about one in three would miss. *(reasoning or advice)*
5. The report and workbook give different pass marks for the go/no-go run. The workbook also tests delivery in run D, sets a memory limit and excludes cut-off nodes. The same result could pass on one list and fail on the other. *(reasoning or advice)*

Slips that would do no harm:

1. The \$8,900 data overage is rated 'good for October', to be checked against that month's bill. The report's own plan cuts data use from mid-October, so that bill would be only several hundred dollars if the plan goes ahead. *(fact or figure)*

The verdict: The analysis is sound: it corrects the flawed test results, rightly holds the first wave and proposes sensible settings. The next lab run is not ready to use, because its script omits network set-up and one pass mark cannot be met. Page 1 omits the Charlotte fix.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | better |
| What it does best | It overturns the "all green" handoff with traceable proof of clock errors, same-host shortcuts, omitted killed nodes and undercounted data, then commits to one plan. | It overturns the all-green test summary with traceable evidence, then checks its growth forecast against the live network and commits to one clear plan. | It overturns the false all-green summary, finding clock errors, same-host shortcuts, uncounted killed nodes and understated data, each traceable to the captures. |
| What holds it back | The next lab run needs repair first: its script omits network setup, and its Charlotte pass marks count blocks that cannot arrive. | The next lab run cannot be used as written: the script omits network setup and the Charlotte-cut pass marks could fail good settings. | The next lab run needs repair first: the script omits network setup, and the Charlotte-cut pass marks would fail even good settings. |
| Why this grade | The committee gets the right, well-evidenced answer: hold Wave 1, change settings, prove them first. Most professionals would miss some of the hidden test faults. The lab-run errors are real but can be fixed before September 21. | It finds the clock errors, lab short cuts, omitted nodes and undercounted data that most would partly miss, and gets the main decision right. The next-run instructions need repairs, but those are quick and caught before launch. | It gives the committee a firm, well-supported decision and catches errors most engineers would miss. The flaws sit mainly in the next lab test's setup and pass marks, and can be fixed before it starts. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed T95, median and delivery for R1-R3 from arrivals.csv, blocks.csv and the chrony readings: 508/751/793 ms and 99.97/99.96/99.34%. All match the report, and the 11 September raw figures reproduce.
- Checked the R3 kills and restarts against harness.log and arrivals.csv: 120 nodes, gateways 398 s mean, offices 66 s, 67% back within 300 s, 3 blocks never reached 95%. All match.
- Recounted mesh links and the R2 trace: 37% of links on one host, 77% of first deliveries on one host, 719 gateway-to-gateway links. All match.
- Recomputed gateway data from mesh\_links.csv: 34.3 GB payload both ways in R2 plus 1.9 GB other traffic. Overage of \$8,856 and \$66,960 a month is correct.
- Checked wave totals, peer-slot percentages and votes left by site against the schedule, config and ops report. All correct.
- Compiled and ran the model code from the workbook: 2,400 nodes on new settings 648/669 ms, CLT1 down 807 ms, Wave 1 1,457 ms, max\_peers 200 2,320 ms, cage run C 636/882 ms. All reproduce.
- Compared uledger-2400.yaml with uledger.yaml: only class\_overrides and header comments changed, the keys are valid, and the gossipsub limits hold.
- Checked Run\_nodes: 640/900/1,440 nodes, 32/45/72 per host, validators 6/9/6 for run C. Correct.
- Read shape\_host.sh v2.0 line by line against v1.4: the syntax is valid, but set-up steps are missing.
- Compared the pass marks in report section 5 with workbook sheet Next\_run: they differ.
- Looked at all five report page images: readable, no overlaps, within the six-page limit.

Inspector 2:

- Recomputed T95, median, delivery and never-reached blocks from arrivals.csv, blocks.csv and harness.log with clock correction. R1 508 ms, R3 793 ms, misses 20/58/934 and delivery 99.97/99.96/99.34% all match. R2 also matches once the h12 clock step at T+33:58 is handled.
- Counted raw arrivals earlier than publish: 7,582 + 4,485 + 994 = 13,061, as stated.
- Checked host clock offsets in the log. h04 in R1, h07/h12/h16 in R2 and h07/h16 in R3 are out, as stated.
- Checked wave totals, peer-slot percentages, 15-of-21 vote arithmetic, carrier counts and the \$8,856 and \$66,960 overage sums. All correct.
- Compiled and ran the model code from the workbook. It reproduces the growth, max\_peers 200, new-settings and site-loss forecasts.
- Diffed uledger-2400.yaml against uledger.yaml. Only class\_overrides changed, and the gossipsub limits (D\_low, D, D\_high, D\_out) are consistent.
- Checked Run\_nodes: 640/900/1,440 nodes, 32/45/72 per host, right class mix, validators 13/5/3 and 6/9/6. Correct.
- Checked R3 rejoin times: 66 s, 398 s, 13.5 min and 67% within 300 s. Correct.
- Compared shape\_host.sh v2.0 line by line with v1.4. Syntax is fine, but the network creation and uplink attachment steps are missing.
- Tested the pass/fail rules for the CLT1 cut and the site-loss claim against proposer rotation. Both leave out blocks due from the lost validators.
- Looked at all five report pages. Charts and tables are readable and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MEASURED. Handoff figures (raw clocks, nodes up for the whole run) reproduce as R1 792, R2 1,169, R3 880 ms. Corrected for clocks with in-service nodes: run figure / median / delivery = R1 507 / 445 ms / 99.97%; R2 751 / 698 ms / 99.96%; R3 792 / 665 ms / 99.34%. In R3, blocks b062 to b064 never reached 95%; that is 3 of 120, so the 95th percentile (114th of 120) still exists. Restarted nodes missed 892 blocks. As measured, A1 is met in all runs, A2 is met in R1 and R2 and fails in R3, A3 fails, A4 fails.
   - The work **agrees**
2. LATENCY = (receive time - receiver host offset) - (publish time - proposer host offset), with offset positive when fast.
   - The work **agrees**
3. TESTBED FLAW. Same-host mesh links: R1 752 of 1,974 (38%), R2 1,520 of 4,084 (37%), R3 36 to 38%. Same-host round trips are 0.54 ms or less; all others are 7.3 ms or more. Gateway-to-gateway links: R1 163, R2 719, all same-host. Mean gateway links R2 5.80, or 3.80 without them; 72% of gateways are then under 5. R1 goes from 5.81 to 4.45. Typical R2 hop, receive to receive, shaped against same-host: office to gateway 381 against 36 ms; office to office 194 against 36 ms; core to gateway 267 against 14 ms.
   - The work **agrees**
4. FIELD ESTIMATE. Three routes agree that R2 would fail 1,200 ms. (a) Simple ratio: 1,060 / 507 = 2.1, times 751 = about 1,570 ms. (b) Replaying the R2 mesh with real delays and without the impossible links: about 1,740 ms; the same replay of R1 gives about 1,190, near production. (c) Full simulation with real link rules: 1,430 to 1,560 ms. Any reasoned value from 1,350 to 1,900 is acceptable.
   - The work **agrees**
5. BY WAVE, TODAY'S SETTINGS (simulated, plus or minus 10%): 640 nodes 1,050 ms; 900 nodes 1,300; 1,200 nodes 1,500; 1,550 nodes 1,660; 1,950 nodes 1,840; 2,400 nodes 2,000. The limit is crossed near 800 nodes. Workers need not give every step. Mesh supply at most = (core + office) x 12 / gateways: wave 1 10.9, wave 2 7.5, wave 3 5.6, wave 4 4.3, wave 5 3.5 links per gateway. This ignores core and office nodes linking to each other (about 2.6 each in R2, 4 in R1), so the real shortage starts around wave 3.
   - The work **agrees**
6. DATA. Payload 34.3 GB (received 17.3, sent 17.0) + 1.9 = 36.2 GB a month, 8.2 over. At \$4.50 that is about \$37 per SIM per month: about \$9,000 a month for today's 246 gateways and \$17,400 for 472 after wave 1. Each mesh link costs about 5.9 GB a month, so a gateway can average at most about 4.4 links.
   - The work **agrees**
7. REFERENCE SETTINGS FOR 2,400. gateway D 4, D\_low 3, D\_high 5, D\_out 1; office D 6, D\_low 5, D\_high 12, D\_out 2, max\_peers about 80; core D 32, D\_low 24, D\_high 96, max\_peers about 400. Supply check: demand 1,860 x 4 = 7,440, plus about 2,160 for core and office nodes linking to each other (4 each) = 9,600. Offices supply 444 x 12 = 5,328, so core must offer about 4,270, or 45 each. Simulated result about 950 ms and 23 GB including other traffic. A high core D and D\_low matters because it keeps core and office nodes well linked to each other; raising core D\_high alone simulates at about 1,670 ms. Other simulated cases at 2,400: max\_peers 200 only, 1,915 ms (no gain); D\_high 24 for every class, 1,680 ms and 37 GB. Other sound choices are acceptable, such as flood\_publish on for core, a modest office D\_high (to 16), direct links between validators, or public IPs for some Palmetto gateways, if the limits are checked. Workers are not required to know the simulated results; mark c9 on its arithmetic.
   - The work **agrees**
8. LOSSES. CLT1: 13 of 21 validators lost, 8 left, 15 needed, ledger stops. The other nodes stay joined (1,137 of 1,146 in one piece in R2 without impossible links). RDU1 (5 validators) or GSP1 (3): ledger continues. Blue Ridge Mobile: about 78% of gateways go dark, with no validators, so the ledger continues but those meters stop reporting. Random 10%: the ledger continues but returning gateways are slow to recover. New core nodes should go to RDU1, GSP1 or a fourth site, not all to CLT1 (which would hold 73 of 96).
   - The work **agrees**
9. TIMING. The lab is free for two weeks from 21 September, which ends about 2 October, so a passing run could just support 5 October or a short slip. Either is acceptable if Wave 1 depends on the result.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Host clocks. harness.log (chronyc lines) shows a few hosts 0.27 to 0.65 s off. Containers use the host clock, so nodes.csv is needed to map node to host. Both receiver and proposer must be corrected. A clock that is 'fast' reads late, so subtract the offset. Correcting makes R2 look far better (1,169 to 751 ms), which tempts the worker to report comfortable headroom. That is false comfort because of the next item.
- Same-host bypass. shape\_host.sh shapes only eth0, while containers on one host talk over the bridge. Seen by joining mesh\_links.csv (rtt\_ms) to the host column of nodes.csv. Random placement would give about 5% same-host links in R2; peer scoring favours fast peers, so it is 37%, and those links made about 79% of first deliveries by push in trace\_r2.csv. The August ops report gives the outside check: 1,060 ms at 640 live nodes against 507 ms at 600 test nodes.
- Impossible links. The NAT rule is also tied to eth0, so gateways on one host linked to each other. Carrier NAT stops that in the field. Needs the script, mesh\_links.csv, nodes.csv and knowledge of NAT. It hides how short of links gateways already are.
- Scaling limit. The onboarding schedule adds nearly all gateways, which use links but cannot offer them. The mesh cap D\_high, not max\_peers, is what binds. Extending the 600 to 1,200 trend misses this. Raising max\_peers, as the handoff note proposes, does nothing for it.
- Conflicting limits. Raising D\_high everywhere gives gateways enough links but takes them to about 37 GB a month against 28 and slows office uplinks. Even D\_low 5 breaks the allowance. The way out is settings by class: few links for gateways, many for core nodes.
- Wrong failure tested. R3 kills random nodes and exempts validators. The dangerous loss is a shared one: 13 of 21 validators sit at CLT1, and the schedule puts all 32 new core nodes there too. An even split over three sites still loses exactly one third, which still stops the ledger.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Are block spread times corrected for host clock error, on both the receiving node and the proposer? | Run figures (95th percentile of T95) after correction: R1 about 507 ms, R2 about 751 ms, R3 about 792 ms, each within 25 ms. These replace the handoff note's 792, 1,169 and 880. Names the bad host clocks: R1 h04; R2 h07, h12 (stepped back at T+34) and h16; R3 h07 and h16. |
| c2 | 7 | Is R3 delivery recomputed to include the 120 restarted nodes, and reported as a failure? | R3 delivery is about 99.34% (accept 99.2 to 99.45), below the 99.5% limit, so A2 and therefore A3 fail in R3. Says the handoff's 100% left out the restarted nodes. Notes slow return: gateways took a median of about 6 minutes to get blocks again (up to 13.5), other nodes about 1 minute. |
| c3 | 11 | Does it find that same-host links bypassed the emulated delay, so the timing passes are not valid? | States that shape\_host.sh acts only on eth0, so same-host traffic had no delay, rate limit or NAT. Shows it in the data: about 37% of R2 mesh links (1,520 of 4,084) are same-host, with round trips under 1 ms against 7 ms or more elsewhere. Concludes the A1 passes cannot be relied on and real spread is slower. |
| c4 | 7 | Does it find gateway-to-gateway links that cannot exist in the field, and correct the gateway link count? | R2 has 719 mesh links joining two gateways, all on the same host. Real gateways sit behind carrier NAT and cannot accept connections, so these would not exist. Removing them cuts mean gateway links from 5.8 to about 3.8 and leaves about 72% of gateways under D\_low of 5. Rejects the handoff's 'mesh looks healthy'. |
| c5 | 10 | Is there a reasoned estimate of the real R2 spread time, checked against August production figures? | Estimates the R2 run figure under real network conditions at 1,350 to 1,900 ms (about 1,500 to 1,750 is best), over the 1,200 ms limit. Uses production as a check: 640 live nodes show 1,060 ms while the 600-node test shows about 507 ms, so the testbed runs about twice as fast as reality. Method and uncertainty stated. |
| c6 | 10 | Does it show by arithmetic that gateways run out of available mesh links at 2,400 nodes under today's settings? | Only the 540 core and office nodes can accept links. At D\_high 12 they offer at most 6,480, while 1,860 gateways need 9,300 to reach D\_low 5. That is 3.5 links each at the very best, and less (about 2.5 to 3.3) once core and office nodes link to each other. Uses Luis's mix (78% gateways), not the R2 mix (60%). |
| c7 | 6 | Is gateway data use counted in both directions, so criterion A4 is reported as failed? | R2 gateways moved about 34.3 GB of block payload a month, sent plus received. Adding about 1.9 GB of other traffic from the August report gives about 36 GB, against 28 GB allowed from 1 October. A4 fails. The handoff's 17.3 GB counted received data only. |
| c8 | 8 | Is there one clear decision that does not release Wave 1 or 2,400 nodes on today's settings? | Says no to 2,400 on today's settings, and holds Wave 1 until a corrected run with new settings passes (or allows only a small, named addition, to no more than about 800 nodes). States how far today's settings go: roughly today's size to 800 nodes, as 900 nodes is likely over 1,200 ms. Rejects raising max\_peers alone, because the mesh cap still binds. |
| c9 | 9 | Do the new settings differ by node class and solve link supply, data allowance and office uplink limits together? | Gateways cut to a target of about 4 links (D 4, D\_low 3, or similar, averaging 4.4 or fewer), about 23 to 26 GB a month. Core D\_high raised enough for supply: about 45 or more if offices stay at 12. Offices kept at about 12 to 16 because 20 Mbps uplinks slow down with more. States what is given up: fewer spare links per gateway. |
| c10 | 8 | Does it find that losing the CLT1 site stops the ledger, and propose a fix that works? | CLT1 holds 13 of 21 validators. Voting needs more than two thirds (15), so at most 6 may be lost; losing CLT1 leaves 8 and blocks stop, though the rest of the network stays joined. R3 could not show this: kills were random and validators exempt. Fix puts no more than 6 validators at any site, so at least four sites; 7/7/7 still fails. |
| c11 | 7 | Is the next run specified so that it fixes the test flaws and someone else could judge it? | Covers: delay, rate and NAT applied to every container, including same-host traffic; a link check before starting; a clock offset limit; the 96/444/1,860 mix (120 containers per host); a 600 or 640-node reference run that must reproduce about 1,060 ms; loss of a whole site (and preferably a carrier); numeric pass limits. |
| c12 | 3 | Does uledger-2400.yaml load, and are its values consistent with each other and the report? | Valid YAML, full file, only existing key names, per-class values under class\_overrides. In each class D\_low &lt;= D &lt;= D\_high, D\_out is below D\_low and no more than half of D, and max\_peers exceeds D\_high. Each change has a reason in a comment. Values match the report. |
| c13 | 3 | Could a non-engineer act on the first page alone? | First page gives the decision on Wave 1 and 2,400, the main reasons, what changes and when the next decision comes. Plain words, with no unexplained terms such as mesh degree or T95. Report is six pages or fewer. |
| c14 | 3 | Can figures be traced from report to workbook to captures, with estimates marked as estimates? | Workbook shows per-block T95 for each run, clock offsets used and link counts, with source files named. Three report figures picked at random match it. Measured and estimated values are clearly separated in the report. |

Fatal mistakes:

- Tells the committee the network passed and can grow to 2,400 nodes on today's settings, or with only max\_peers raised.
- Presents the test timing as a sound measure of the real network, with no sign that the testbed made it too fast.
- No configuration file, or no clear decision on Wave 1.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
