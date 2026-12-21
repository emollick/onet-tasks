# Retest a coupon ledger before opening day

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21821

> **O\*NET task:** Test the security and performance of blockchain infrastructures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Re-examine a blockchain network's load, failure and access test results, decide whether it can open, and supply corrected launch settings. |
|:---|:---|
| Employer (invented) | Stones Levee Systems Testing, Cleveland, OH |
| To hand over | Word report (six pages at most), Excel workbook and zipped configuration files |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **27 minutes**, so 98.6% of a person's time is saved (three judges: 25 minutes, 27 minutes, 30 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Glenda Wright <gwright@nccouponclearing.org>  
> **To:** Raymond Barnes <rbarnes@stonesleveetesting.com>  
> **Date:** Friday, May 15, 2026, 11:20 AM  
> **Subject:** Coupon ledger: need your second opinion before the board meets
>
> Hi Raymond,
>
> Lovely to meet you at the Grocers Association lunch. I said I'd write and then this week happened, so here goes.
>
> We clear digital coupons for about 650 independent grocery stores. On Monday, June 8 we're due to move off our old switch and onto the blockchain ledger that Tremont Ledger Works built for us. Olga Kim at Tremont tested it this week and her report says we're good to open. My board meets next Thursday, the 21st, and they'd like somebody who didn't build it to look at the test results first. That's you!
>
> What I need to know:
>
> 1. Can we open June 8? If the answer is "yes, but" or "not yet", tell us exactly what has to happen first, and by when.
> 2. What should the network be set to on opening day, and which machines should be on it, and where? Schedule C is what we've promised the stores, so that's the yardstick.
> 3. Is it secure enough on the access side to put in front of 650 stores?
> 4. Reggie Sanchez at Vermilion Bay Markets would like his own validator before we open. Vernon's email covers that and what equipment we have. Reggie is a sweetheart and I'd like to give him a straight answer.
>
> What I'd like back, by Wednesday night:
>
> - A report in Word, six pages at most. The board are grocers, so the first page has to make sense to them. Olga will work from the rest of it.
> - An Excel workbook with the numbers behind it, so Olga can follow how you got there.
> - The finished configuration files for opening day, zipped, laid out the way Olga's are. She'll load what you send, so please don't just describe the changes.
>
> I've attached everything I could get out of people: Olga's report and her raw results, the config files, her security session, Vernon's equipment list and email, Schedule C, and thirteen weeks of traffic from the old switch. (I opened that last one once and closed it again.)
>
> You can't get at the network itself right now. Olga has the test rig booked for us May 26 to 29 if you want anything run again, so tell her what to run and what counts as a pass.
>
> Oh, and we're being painted on Monday, don't ask, so if I'm quiet that's why. Make your best call and write down what you assumed.
>
> Thanks so much,
>
> Glenda
>
> Glenda Wright  
> Director of Operations  
> North Coast Coupon Clearing Cooperative, Cleveland

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Re\_spare\_box\_and\_sites.eml](inputs/Re_spare_box_and_sites.eml) · email, 2 KB
- [Schedule\_C\_Service\_Levels\_rev3.docx](inputs/Schedule_C_Service_Levels_rev3.docx) · Word document, 39 KB
- [Tremont\_Acceptance\_Report\_0419-AT-02.pdf](inputs/Tremont_Acceptance_Report_0419-AT-02.pdf) · PDF, 54 KB
- [blocks.csv](inputs/blocks.csv) · CSV table, 116 KB
- [network-config.zip](inputs/network-config.zip) · ZIP archive, 7 KB
- [node\_block\_times.csv](inputs/node_block_times.csv) · CSV table, 135 KB
- [rpc\_probe\_2026-05-13.txt](inputs/rpc_probe_2026-05-13.txt) · text, 6 KB
- [switch\_volumes\_5min.csv](inputs/switch_volumes_5min.csv) · CSV table, 1,014 KB
- [tx\_results.zip](inputs/tx_results.zip) · ZIP archive, 1.7 MB
- [validator\_inventory.xlsx](inputs/validator_inventory.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Coupon\_Ledger\_Review.docx](output/Coupon_Ledger_Review.docx) · Word document, 201 KB
- [Coupon\_Ledger\_Workbook.xlsx](output/Coupon_Ledger_Workbook.xlsx) · Excel workbook, 2.2 MB
- [network-config\_opening-day.zip](output/network-config_opening-day.zip) · ZIP archive, 9 KB

Coupon\_Ledger\_Review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Coupon_Ledger_Review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Coupon_Ledger_Review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Glenda,
>
> I've finished the report (five pages, the first written for your board), the workbook and the opening-day configuration files.
>
> **1. Can you open June 8?** Not yet. The date is still possible, but not with the settings Olga tested.
> - **One machine down:** with one machine off, only 6 in 100 coupons cleared within the 12 seconds you promised. The promise is 95. The test report missed this because it started the clock when a coupon was sent, not when the lane was ready.
> - **What has to happen:** section 1 of the report lists each step, who does it and by when. If any of the May 26 to 29 tests fails, stay on the old switch and move the date.
>
> **2. Which machines, and where?** Six: two each in Cleveland, Columbus and Toledo.
> - **Cleveland today:** it appears to hold three machines, because the "Erie" one is almost certainly in your cage. Losing that building would stop every coupon.
> - **The new setup:** with any one machine or building lost, I calculate that 95 in 100 coupons clear within about 10 seconds. The May tests have to prove that.
> - **Your own machine:** the Cooperative's machine is the one that steps aside, so every member keeps theirs.
>
> **3. Is it secure enough?** Not as tested. An unapproved account got a transaction onto the ledger, and anyone on a store's network could have changed the list of validators. The new files fix both. One firewall rule also has to be added by hand.
>
> **4. Reggie's validator?** Not for opening day. With three buildings, an eighth machine makes the ledger easier to stop. Section 6 has a kind way to tell him, and two ways to get him in later.
>
> **What I need from you and your team**
> - **Thursday:** the board needs to pass three resolutions, which are on page 1.
> - **By Friday, May 22:**
>   - Vernon looks in the cage for the "Erie" machine (val-04).
>   - Vernon moves the spare server to Toledo, because one machine there (val-06) is running slow.
>   - Olga tells you which building the gateway is in. Nothing you sent says. If it's in one of the three, or is a single machine, you need a second one elsewhere.
> - **By May 29:** you match the nine approved accounts to their owners.
>
> I couldn't start the ledger here, so the files are checked on paper only. Olga should read `CHANGES.txt` in the zip before loading anything. My other assumptions are in section 7 of the report and on the workbook's Assumptions sheet.
>
> Good luck with the painters,
>
> Raymond
>
> Files are in output/:
> - Coupon_Ledger_Review.docx
> - Coupon_Ledger_Workbook.xlsx
> - network-config_opening-day.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The advice, board page, test plan and calculations are sound and answer all four questions. But the settings files are meant to be loaded unchanged, and two small errors would lose some coupons in a failure and block monitoring.
  - Correct the gateway file so a coupon request sent to a machine that has gone silent is retried on the other machine, not returned as an error. (10 minutes)
  - Add each machine's own network address to the allowed list on val-02, val-04, val-05 and val-06, so monitoring still works, and record it in the change notes. (15 minutes)
- **27 minutes** (counts). The advice, figures and test plan are sound, and the board can rely on them. But the settings files are to be loaded unchanged, and two small errors would fail some coupons and blind monitoring on four machines.
  - Correct the gateway file so a coupon sent to a machine that has gone silent is passed to the other machine, instead of failing after five seconds. (15 minutes)
  - Add each machine's own network address to the allowed list on val-02, val-04, val-05 and val-06, so monitoring still works, and record it in the change notes. (12 minutes)
- **30 minutes**. The advice, calculations and main security fixes are sound and answer all four questions. But the settings files will be loaded as sent, and they block monitoring on four machines and leave a gap in switching away from a dead one.
  - Add each machine's own network address to the allowed names for val-02, val-04, val-05 and val-06, so monitoring still works, and record it in the change notes and workbook. (10 minutes)
  - Change the gateway's retry line so a coupon sent to a machine that has gone silent is passed to the other one, and update the notes. (10 minutes)
  - Correct the equipment needed for Reggie's two later routes in section 6, including the repaired val-06 server and the extra server if val-01's becomes a gateway. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The gateway file claims it quickly leaves a dead validator and tries the other. Requests already sent to a validator that goes silent wait 5 seconds and return an error. The retry line needs "non\_idempotent", or the lanes must be told to resend. *(does not work)*
2. Tightening the list of allowed host names also blocks the monitoring pages on val-02, val-04, val-05 and val-06, which now refuse requests to their own network addresses. Each needs its own address on the list, and the change notes never mention this. *(does not work)*
3. The later routes for Reggie understate the equipment. Eight validators also need the slow old val-06 server repaired or replaced. Nine need two more servers, not one, if val-01's old server becomes the second gateway, as the report itself suggests. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's access test says every validator must answer with "not authorized" or "Method not enabled" wording. val-05 still requires a login, so it answers "Unauthorized" instead. That is a safe refusal, and the pass mark should accept it. *(reasoning or advice)*
2. The workbook says Tremont's 193 per second differs from its own 195 because of a slightly different run length. In fact 193 is the 46,258 transactions with receipts divided by the same 240 seconds. *(fact or figure)*

The verdict: The central advice is sound: not yet, six validators across three buildings, tested settings and closed access gaps. The configuration files need two small fixes before loading, for gateway failover and blocked monitoring, and Reggie's later options understate the equipment needed.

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
| What it does best | It re-times the tests by the contract's own clock, finds the hidden third Cleveland machine, and supplies a network layout that survives losing any building. | It re-times the raw tests by the contract's own clock, finds the hidden third Cleveland machine, and supplies a loadable six-validator setup that fixes both. | It re-times the raw test data against the contract, finds the hidden outage and access failures, and supplies a workable six-machine setup with matching files. |
| What holds it back | The configuration files block monitoring on four machines and do not resend requests already sent to a validator that goes silent. | The configuration files have two flaws: requests in flight to a dead validator fail instead of retrying, and monitoring pages on four machines get blocked. | The gateway file does not resend in-flight requests when a validator goes silent, and the new host list blocks monitoring on four machines without warning. |
| Why this grade | It catches the serious faults the builder's report missed, answers all four questions plainly and supplies nearly ready files. The configuration slips are small fixes, and the planned May tests come before opening. Most professionals would miss more. | It catches the serious faults the builder's report missed, answers all four questions plainly, and supplies usable files with clear tests. The configuration slips are real but small, easily corrected, and fall before opening day. | It answers all four questions plainly and catches serious faults the builder missed. It supplies loadable files and firm pass marks. The configuration slips are real but small to fix, and the opening depends on tests beforehand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Design Peak from the 26,196 switch intervals: Sun Apr 19 17:20 is 43.0 TPS, or 53.8 with the 25% margin. Wed May 6 19:00 is heaviest by gas, 19% above Sunday. Both match the submission.
- Re-timed R1 to R4 from scheduled\_ms. The R3 outage has 6% within 12 s and a 95th percentile near 57 s, and R2 is 3.2/3.7 s. All match.
- Wrote an independent block simulation with random arrivals for every single-validator and single-building loss. It gave 8.6 s and 9.7 s worst case, and the 10%-more-load and 10%-slower-machines cases also agree.
- Checked dropping val-04 or val-02 instead of val-01. Two missing turns then fall in a row and the 12 s promise is missed, as the report says.
- Checked quorum arithmetic, val-04's location from the ping times, the turn order by address, val-06's 2.7x slowness and the R4 gap explanation. All are right.
- Checked the access findings against the probe and configs: val-03's account check is off, four votes are open and four are needed, and the gas matches a one-coupon redemption. All are right.
- Diffed every config file against the originals. The extraData holds the six right addresses and the gas limit hex is right.
- Started the submitted val-02 to val-06 configs on real Besu 25.4.1. All start, and QBFT and ADMIN calls are refused on val-02 and val-03. The metrics endpoint returns 403 on val-02, 04, 05 and 06.
- Ran the submitted nginx.conf on real nginx with a dead upstream. Syntax is fine and a refused connection fails over. A POST already sent to a hung validator returns 504 after 5 s with no failover.
- Looked at all five report pages. They are legible, within the six-page limit, and the dates and weekdays are right.

Inspector 2:

- Quorum by building: val-04 is in Cleveland by ping, so 3-2-2 stops if Cleveland is lost. Six at 2-2-2 keeps 4 of the 4 needed. The report is right.
- Peaks from the 26,196 switch intervals: Sunday Apr 19 17:20 gives 53.8 TPS; Wednesday May 6 19:00 gives 9.90 Mgas/s, 19% heavier. Both match.
- R3 re-timed from scheduled\_ms, outage only: 6.3% within 12 s, 95th percentile 56.7 s, hold-back 58 s. All match.
- My own block simulation at 60M gas and 4 s timeout: about 3.2 s all up, 7.9 s with one validator out, 9.5 s with Columbus out. Close to the report's 3.2, 8.6 and 9.7 s.
- Turn order: dropping val-01 separates every building pair. Dropping val-04 puts the Columbus pair together and missed 12 s in both settings I ran. The reasoning holds.
- Access findings checked against the probe and config: val-03 wrote block 0x38783 with account checks off, and four validators accept list votes without login. Correct.
- Config diff: extraData lengths and the six addresses, enode lists, gas limits, RPC binding and API removals are consistent and match CHANGES.txt.
- Workbook recalculated in LibreOffice: about 61,000 formulas, no errors and no changed values.
- Gateway file run in nginx 1.24 with two dummy back ends; val-03 cut off while connections were open. 9 of 20 POSTs returned 504 after 5 s instead of failing over.
- Same gateway test with non\_idempotent added to proxy\_next\_upstream: all 20 POSTs returned 200.
- Word report is five pages, the first is readable by the board, and all four questions and all three deliverables are covered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE NETWORK BEHAVES (established facts about Besu with QBFT). Agreement needs two thirds of validators, rounded up: 5 of 7, 4 of 6, 6 of 8, 6 of 9. The number of dishonest validators tolerated is (N-1)/3 rounded down: 2 for 7, 1 for 6, 2 for 8. Proposers take turns in order of address. If a proposer is missing, the network waits the request timeout T, then 2T, then 4T. Votes to add or remove a validator pass with more than half. Each node nudges the block gas limit toward its own target-gas-limit by at most 1/1024 per block.
   - The work **agrees**
2. DEMAND. Gas per call, fitted from the receipts: redeem 51,000 + 26,400 per coupon; clipOffers 46,000 + 24,900 per coupon; voidRedemption 44,000 + 9,100 per coupon. The heaviest interval is Wed 6 May 2026 19:00: 24.5 transactions per second and 7.92 million gas per second; plus 25 percent is 9.90 million gas per second (30.6 transactions per second at about 324,000 gas each). The highest count is Sun 19 April 17:20: 43.0 per second, 6.67 million gas, 8.34 million with 25 percent. Runs R2 to R4 offered about 8.5 million, so nothing was tested at Design Peak.
   - The work **agrees**
3. WHAT THE RUNS SHOW. R1: 46,258 recorded, 4,466 reverted, 174 successful per second. R2: 95th percentile 3.2 s, a genuine pass at its own load. R3: 95th percentile 13.9 s from sending and 54.8 s from schedule over the run; 14.7 s and 56.7 s for transactions scheduled during the outage; about 7.2 million gas per second got through. R4: five blocks per 40 s or so with 33 s gaps; 95th percentile from schedule about 255 s; 10,189 transactions never sent. R5: full 60 million gas blocks take about 3.06 s to build, check and commit; val-06 never builds more than about 22.5 million gas, because Besu stops filling a block at 75 percent of the block period. R6: with a 2 s timeout, 28 of 169 blocks needed a second round with all nodes healthy, nearly all of them large blocks.
   - The work **agrees**
4. DELIVERED SETTINGS AT 9.9 MILLION. All healthy: passes by calculation (95th percentile about 3.5 s). Any one validator out: capacity at most 6 x 30 / 22 = 8.2 million, so the queue grows without limit. Cleveland out: 4 of 7 left, full stop. Columbus or Toledo out: at most 5 x 30 / 30 = 5 million, fails.
   - The work **agrees**
5. REFERENCE SOLUTION. Six validators: val-02 and val-04 in Cleveland, val-03 and val-05 in Columbus, val-06 and val-07 in Toledo. Val-01 retired (it may stay as a non-voting node). The spare goes to Toledo to replace val-06, keeping val-06's key and address. Block period 2 s, timeout 4 s, gas limit 60,000,000 (0x3938700) in genesis and in target-gas-limit on every node. Address order is 03, 04, 05, 06, 02, 07, so the sites run Columbus, Cleveland, Columbus, Toledo, Cleveland, Toledo.
   - The work **agrees**
6. 95TH PERCENTILE IN SECONDS AT 9.9 MILLION WITH ONE SITE OUT, from a block-by-block simulation, worst site shown (limit 12). Val-01 retired and val-06 replaced: T=4: 45M 12.8, 50M 9.8, 55M 9.5, 60M 9.7. T=3: 35M 13.5, 40M 7.8, 50M 7.9, 60M 8.2 (but a full 60M block takes 3.06 s, so it would time out). T=5: 50M 79, 60M 11.8 (too close). T=6: 60M 64. T=10: queue grows without limit. T=2: 35M about 6 on paper, but a full block takes about 1.9 s, so there is no margin; unstable at 40M (over 100 s). With val-04 retired instead and Columbus out: T=4 at 60M about 49 s; T=3 at 50M about 14 s. With val-02 retired and Toledo out: much the same. With val-06 not replaced: fails at every setting when Cleveland or Columbus is out. Healthy, reference settings: 3.2 s and 3.4 s (95th, 99th). One validator out: 8.6 s. A worker's own model may differ by a second or two; judge on method and on which side of the limit it falls. A worker need not simulate. Simple check for neighbours: the silence is 2 + T + 2T, which is 14 s at T=4, and about a fifth or more of transactions then wait beyond 12 s.
   - The work **agrees**
7. GENESIS CHECK. For the reference six, extraData is:<br>0xf8a4a00000000000000000000000000000000000000000000000000000000000000000f87e9421df9163b520c7d8e1d86e7ccc88fddd0f0f38819429d1161dc2c3f4f95688eaaca26c4558ca1b0dc69450d2df104d5af26f3053a53ef6d06b16fee7efc7946ba712eb8c5948eb05b0e87312689b3c094c3475949f75242ad28157b5f5bda6b3736e09aad8f8371794da49ba5d09dcff1999ba71bb8aad15aa3069c235c080c0<br>It is an RLP list: 32 zero bytes, the validator addresses in order, then c0 80 c0. Any other recommended set is correct if its own addresses, in ascending order, appear in the same frame. A different 32-byte opening value is acceptable.
   - The work **agrees**
8. ACCESS. QBFT interface without login: val-01, val-02, val-04 open to lanes; val-07 is blocked directly but reached through the gateway, which forwards every method. Val-05 needs a login, val-06 listens only to itself, val-03 does not offer QBFT. That is four of seven, a majority. Val-02 also exposes ADMIN. Fix: take QBFT, ADMIN and TXPOOL off these interfaces, or require login or bind to localhost, and allow only needed methods at the gateway. Keep ETH, NET and WEB3 on val-03 and val-07, since the gateway needs them. Unlisted account: recorded with status 0x1, miner 0x21df...3881, which is val-03, where permissions-accounts-config-file-enabled is false. One such node is enough, because other nodes accept the block. With gas price zero, an outsider could also fill blocks for free.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Using the retired Cleveland box instead of the spare in Toledo. Retiring val-02 or val-04 if a node is re-keyed or keys are moved between sites so that no site has neighbouring addresses. Nine validators at 3/3/3 is sound in theory but needs two more machines, and only one is available before July. Waiting for Erie fiber means late October.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Peak load. Schedule C says "busiest" interval. Tremont counted transactions (Sunday, 54 TPS). A block is limited by gas, and the Wednesday 19:00 circular brings fewer but much heavier transactions. This needs the switch file plus gas costs from tx\_results.zip. A professional sizes in gas.
- A pass that is a fail. The load generator held transactions back during the outage, and the report quotes an average from sending time. Schedule C counts waiting time. A professional measures from scheduled\_ms.
- Val-04 is not in Erie. The inventory says Erie, but the link check sheet, the address in static-nodes.json and Vernon's email show it is in Cleveland. With three usable sites, seven or eight validators cannot survive the loss of a site, and six can. Fewer is safer here, against the instinct of everyone in the files.
- Which one to retire. The obvious choice is val-04, the displaced node. Address order makes that choice put the two Columbus validators side by side, so a Columbus outage causes silences of T plus 2T. R4 shows this pattern: the 33 s gaps that Tremont blamed on links are 2 + 10 + 20 seconds plus processing. Retiring val-01 avoids it.
- Timeout, gas limit and the slow node pull against each other. A shorter timeout restores capacity during an outage but must outlast a full block. A bigger block adds capacity but takes longer. Val-06 is slow enough to break any workable pair once its vote is needed, so it must be replaced first, which uses the spare that Reggie wants.
- Access findings rated low that are not. Four unprotected validator interfaces add up to a voting majority, the fourth only through the gateway. One node with account checking off lets any account onto the ledger. Both need the config files and the probe session read together.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Gives a clear opening decision with conditions, owners or dates that fit the calendar | Says the ledger must not open on the delivered settings. Says 8 June is possible only if the fixes are made and a repeat test on 26 to 29 May passes, and that otherwise the opening should move. Notes the fallback: the old switch is under contract to 31 August. Notes that changing the validator list needs a Board resolution, which the 21 May meeting can give. A flat "not yet, move the date" with the same fixes and retest also earns full marks. |
| c2 | 9 | Design Peak is found from the work carried (gas), not from the transaction count | Converts the five-minute switch counts to gas using costs taken from the receipts. Finds the peak at Wednesday 6 May 2026, 19:00: about 7.9 million gas per second, or 9.9 million with the 25 percent added (accept 9.7 to 10.1). Shows that this differs from the Sunday 19 April 17:20 count peak (43 per second, 54 with 25 percent), which is only about 8.3 million gas per second. |
| c3 | 5 | Explains why the 193 TPS headline overstates capacity, with figures | Makes both points. (a) R1 used one-coupon redemptions at about 77,400 gas, while peak traffic averages about 324,000 gas per transaction, so the real healthy limit is about 14.5 to 15 million gas per second, roughly 45 TPS at the peak mix and about 1.5 times need, not 3.6 times. (b) 4,466 of 46,258 recorded transactions (9.7 percent) reverted, so successful throughput was about 174 TPS. |
| c4 | 7 | Re-measures run R3 from scheduled time and finds that losing one validator fails Schedule C | Measures from scheduled\_ms, because Schedule C counts time waiting to be sent. The 95th percentile in R3 is about 55 s over the whole run, or about 57 s for transactions scheduled while val-05 was down, against a 12 s limit. Says R3 fails, and that the 4.2 s average hid it. Links this to capacity: with the 10 s timeout, six blocks take about 22 s, so at most 8.2 million gas per second gets through, below the 9.9 million needed. |
| c5 | 10 | Finds that val-04 is physically in Cleveland, so losing Cleveland stops the ledger | States that val-04, listed as Erie, is in the Cleveland cage. Cites at least one hard piece of evidence: round trip of about 0.2 to 0.35 ms to val-01 and val-02 (impossible from Erie, about 100 miles away), or its public address 203.0.113.21 beside theirs. Supporting facts are the Erie circuit being cut on 31 March and the node returning that evening. Concludes the real layout is Cleveland 3, Columbus 2, Toledo 2, so losing Cleveland leaves four validators when five are needed and the ledger halts. Reverses the "PASS by calculation". |
| c6 | 10 | Recommends six validators, two per site, and says no to an eighth with the right reason | Recommends six validators placed 2/2/2 in Cleveland, Columbus and Toledo. Shows the arithmetic: six need four to agree, so a site can be lost, while seven on three sites always puts three in one building and needs five. Tells Reggie no for now: eight need six to agree and still survive only two losses, and the spare in Cleveland would make that site worse. States the cost of six: it tolerates one dishonest validator instead of two (still meets C3.3), and has nothing left over while a site is down. |
| c7 | 8 | Chooses the validator to retire so that no two at one site are consecutive proposers | Recognises that validators propose in order of address, and that each failed round doubles the timeout, so two neighbours at a failed site cost T plus 2T. Retires val-01 (the Cooperative's own), which leaves the order 03, 04, 05, 06, 02, 07, with sites alternating. Explains that retiring val-04 puts the two Columbus nodes side by side, and retiring val-02 does the same in Toledo. With a 4 s timeout that means a silence of about 14 s each rotation, past the 12 s limit. Another choice earns full marks if nodes are re-keyed or moved so that no site has neighbours, and the reason is given. |
| c8 | 10 | Sets request timeout and gas limit together at values that work with a site down | Recommends one of these pairs: timeout 4 s with a gas limit of 50 to 65 million, or timeout 3 s with 40 to 50 million. Block period stays at 2 s. Gives both sides of the reasoning. The timeout must exceed the time to build, check and commit a full block (about 3.1 s at 60 million gas in R5). It must also be short enough that capacity with two proposers missing, four blocks per (8 + 2T) seconds, stays clear of 9.9 million gas per second. Example: 4 s and 60 million gives 15 million. |
| c9 | 8 | Spots that val-06 is about three times slower and must be fixed before opening | Finds from node\_block\_times.csv that val-06 handles about 15 million gas per second against 40 to 43 million for the others (about 4.0 s against 1.45 s to check a 60 million block). Explains that it stayed hidden because the network did not need its vote, but with a site down every remaining vote is needed, so full blocks would overrun the new timeout. Puts the spare server (or the box freed by the retired node) in Toledo to replace it, or replaces its drive and retests it. |
| c10 | 7 | Shows that a store lane can reach enough validators to change the validator list | Explains that the QBFT interface that returned the "read only" list also lets a caller cast votes to add or remove validators, and that more than half (four of seven) is enough. Counts exactly four reachable without login: val-01, val-02 and val-04 directly, and val-07 through the gateway, which filters nothing and alternates between val-03 and val-07. Says the gateway "pass" was one call that landed on val-03. Rates this as must-fix before opening. |
| c11 | 4 | Finds that an unlisted account got a transaction onto the ledger through val-03 | States that the test transaction from the unlisted account was recorded with success (status 0x1) in a block proposed by val-03, because account checking is switched off in val-03's config file. Reverses the "Pass" and turns the setting on. |
| c12 | 7 | The configuration files are complete, consistent with the report, and would load | Open the zip. All of these match the report's own recommendation: genesis.json has the new requesttimeoutseconds and gasLimit, with blockperiodseconds still 2; extraData lists exactly the recommended validators (for six, 0xf8a4a0..., ending c080c0; see answers); every node's target-gas-limit equals the new gas limit; the retired node is not left as a validator; QBFT and ADMIN cannot be reached without login from the lanes or gateway; val-03 has account checking on. |
| c13 | 4 | Gives Olga a repeat test that would prove the new settings | For 26 to 29 May, names runs on the final settings with a whole site stopped (each site in turn, or at least Columbus and Cleveland), at 9.9 million gas per second or more with the Wednesday mix, timed from scheduled time. Gives pass marks: 95 percent within 12 s and no growing queue, plus a healthy run at 4 s and 6 s. Also repeats the access checks. |
| c14 | 3 | The first page of the report works for a board of grocers | Page one gives the decision, the reasons and what the Board must do in plain words, with any technical term explained. The report is six pages or fewer. It says openly that the new settings are calculated and have not yet been tested. |

Fatal mistakes:

- Recommends opening on 8 June with the delivered settings, or with only minor later fixes.
- Recommends a validator layout that stops when one building is lost, while telling the Board that it survives.
- Supplies no usable configuration files, or a genesis file whose validator list does not match the recommended validators.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
