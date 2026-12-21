# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CCS\_Platform\_Verification\_Report.docx

[Open the file](output/CCS_Platform_Verification_Report.docx) · Word document, 116 KB

To Joyce Stevens, for the decision meeting of January 16, 2026. From Kwame Franklin. January 15, 2026.

#### The answer

| **Accept the platform on Friday, January 16?** | **No.** Four of our twelve requirements are not met and a fifth is not proven either way. A sixth is not proven for the Wateree accounts. Decide on our cutover on February 6 and on acceptance on February 13. |
|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Move our own accounts on January 31?**       | **No.** The first date we can stand behind is **Saturday, February 7**, on the same conditions as below.                                                                                                        |
| **Move the Wateree accounts on February 14?**  | **Yes, keep February 14**, if the changes are ordered this Friday and the retests pass.                                                                                                                         |

#### Why not now

Harbison reports twelve passes out of twelve. The tests were run, but several did not test what our requirement says. If this platform were live and we lost the Bush River Road building:

- **Greenville would not take over.** It needs agreement from a third location before it may, and its only route to that location runs through Columbia.

- **If it did take over, it could not save a signal.** In Harbison's own test, the first test signal waited 12 minutes to be saved. It cleared only because a Columbia server was switched back on.

- **Signals we had already acknowledged could be lost.** A panel deletes a signal once we acknowledge it, so nobody would know.

- **258 of our commercial fire accounts would not reach Greenville within the limit.** Most would never reach it. With Wateree the number is 385.

- **Operators could not sign in at Greenville.** The only sign-in server is in Columbia.

Three of these failures fall under rules that may not be waived (AR-03, AR-04 and the fire part of AR-06), so a waiver does not rescue January 31.

#### What it takes

Nothing has to be rebuilt. The fix is settings, one private connection, one sign-in server and corrected settings in 5,023 communicators. It costs **\$20,091.50 of the \$21,300.00 contingency and leaves \$1,208.50**. The longest item takes eight business days. Retesting follows.

#### What we need decided on Friday

1.  **Order the changes in section 3.** We have one business day to spare. After that, the dates become February 14 and February 21. That is the last pair that works, because the Wateree lease ends February 28.

2.  **Approve up to \$691.50 above the contingency,** to be spent only if a second retest visit (\$1,900) is needed.

3.  **Reverse one October 21 design decision.** "No write without a second copy" is what stops Greenville working alone. Section 3, item 2 replaces it with something safer while both sites are up.

4.  **Ask Brandon what Harbison will pay for.** Several of these are faults in the design, not new requests. I have priced everything at our cost, because I have not seen the contract terms.

#### 1. Where the twelve requirements stand

Met, Not met and Not shown are used as CCS-ENG-014 section 4.1 defines them. Under section 4.4, whatever a change could affect goes back to Not shown until retested. The last column names the retest (section 4).

| **ID**    | **Requirement in brief**            | **Harbison** | **Cutover 1** | **Cutover 2** | **To be Met after the changes** |
|-----------|-------------------------------------|--------------|---------------|---------------|---------------------------------|
| **AR-01** | Every line keeps up at storm load   | Pass         | Not shown     | Not shown     | RT-4                            |
| **AR-02** | Loss of one server, 60 s            | Pass         | Met           | Met           | RT-2 (reopened by changes)      |
| **AR-03** | No acknowledged signal lost         | Pass         | Not met       | Not met       | RT-1, RT-2                      |
| **AR-04** | Loss of Columbia, 120 s             | Pass         | Not met       | Not met       | RT-1                            |
| **AR-05** | Loss of the circuit, 30 s           | Pass         | Met           | Met           | RT-3 (reopened by changes)      |
| **AR-06** | Accounts reach Greenville, 180 s    | Pass         | Not met       | Not met       | Corrected profiles, RT-1        |
| **AR-07** | Ten operators at Greenville, 15 min | Pass         | Not met       | Not met       | RT-1                            |
| **AR-08** | Every communicator family tested    | Pass         | Met           | Not shown     | Two family tests (CR-09), RT-1  |
| **AR-09** | Encrypted, nothing exposed          | Pass         | Met           | Met           | RT-5 (reopened by changes)      |
| **AR-10** | Replication under half the circuit  | Pass         | Met           | Met           | RT-4 (reopened by changes)      |
| **AR-11** | Rebuild within 4 hours              | Pass         | Met           | Met           | Not affected                    |
| **AR-12** | 72 hours steady                     | Pass         | Met           | Met           | RT-6 (reopened by changes)      |

#### 2. The requirements one at a time

##### AR-01 Every line keeps up in a storm: Not shown

Harbison compared one total (230 signals/s) with another (1,500/s). We agree with their 230. But the requirement is for each line, and a line handles one signal at a time, so spare capacity on one line cannot help another. T-02 spread its load evenly over twelve lines, with all servers in one rack. The real storm is not even: Wateree queue WQ1 becomes line L09 with 69 signals/s over its busiest 15 minutes and 87 in its worst minute.

As delivered, a line can carry 135 signals/s, so on paper every line passes. But that is the arrangement that fails AR-03, and it holds only while col-db2 is up. Once Greenville must confirm each save, the 9.8 ms round trip is paid four times per signal and a line carries only 21.8. L03, L04, L09 and L10 then fail, and L09 falls 53 minutes behind. Halyard's single-transaction mode pays it once and lifts a line to 69.9. All lines then pass except L09, where 33% arrive in time. Moving prefixes 72 and 73 to a new line L13 fixes that. Both changes are needed: L03 is a single prefix, so it cannot be split.

Rests on: T-02 Timing sheet, T-01, storm counts for both bases (Wateree's are in UTC), line plan, Halyard guide 3.2, 4.2 and 5. Workbook: AR-01 lines, Queue A to D.

(picture)

*Worst minute on each line at AR-01 load, against what a line can carry. L05 goes over for a moment but its signals still arrive within 10 s.*

##### AR-02 Loss of one server: Met

Longest time to resume was 46 s against 60. The T-07 log also shows a whole Columbia host going down, with the second copy restored after 48 s. T-03 skipped the idle standbys. RT-2 covers them by cutting whole hosts.

Rests on: T-03, T-07 log.

##### AR-03 No acknowledged signal is lost: Not met

There are two gaps. First, the receiver acknowledges as soon as a signal is in the memory of one application server (ack = receipt). If that server fails, everything waiting in it is gone. T-04 never tested this: the application servers stayed up. Second, the copy that must exist before a save counts is on col-db2, in the same building. Greenville's copy follows without being waited for, so losing Columbia can lose the last signals saved.

Rests on: halyard.conf, patronictl list, Halyard guide 3.3, 3.5 and 6.2, T-04 record.

##### AR-04 Greenville takes over when Columbia is lost: Not met

Three separate faults, any one of which is enough. T-07 hid the first two and recorded the third.

- **No vote.** Greenville's route to the witness is 10.60.0.0/24 through tunnel wg10 to Columbia's firewall. T-07 left that firewall running, though revision 2 counts the network edge as part of the site.

- **Not eligible.** Patroni only promotes a standby that was confirming saves. Normally that is col-db2. T-07 switched the two Columbia hosts off 5 min 20 s apart, which gave Greenville time to inherit the role. A real loss takes both at once.

- **Cannot save.** Strict mode blocks every save when there is no second copy. Greenville took the lead 41 s after the second host went off, but no signal could reach the queue until col-db1 was back, **14 min 46 s** after. The "20 of 20 present" check was made two minutes after that.

Rests on: both configuration exports, T-07 log 22:04 to 22:26. Workbook: AR-02 04 05 timing.

##### AR-05 Loss of the circuit: Met

The longest gap was 0.2 s, and Greenville stayed a replica. The fix for AR-03 will change this: Columbia will pause until it drops Greenville, which takes up to 70 s at today's timers. The change set therefore shortens them, to about 15 s.

Rests on: T-05, patronictl show-config.

##### AR-06 Communicators find Greenville: Not met

We pass 93.0% of our own base and 89.3% of the combined base, against 98%. Commercial fire must be 100%: 258 of 4,054 fail in ours and 385 of 4,872 combined. Of the 5,467 accounts failing, 1,358 have Columbia's other carrier as their alternate, 2,390 have the Wateree receiver that is switched off on February 28, 1,227 have none, and 492 have timers of 240 or 300 s. T-06 used six correctly set bench units, not the real settings.

We correct 4,965 over the air and visit the 58 fire accounts that need it. That gives 99.8% and 99.1%, with every commercial fire account passing. The other 444 stay inside the 2% allowance, but 198 of them would never reach Greenville. Their dealers should be told.

Rests on: communicator file, all 473 profiles; Halyard guide B.1, which matches all six T-06 times. Workbook: AR-06 sheets, with the action list for Maria.

##### AR-07 Ten operators at Greenville: Not met

Every sign-in goes to col-dc1 in Columbia, and Halyard keeps no local passwords. In T-08 three operators had signed in at 21:40, before the test, and col-dc1 was still running. Separately, the 15 minutes only works if the operators are already in Greenville. Judy should confirm who would be.

Rests on: halyard.conf \[identity\], Halyard guide 7.1 and 7.2, T-08 record.

##### AR-08 Every communicator family tested: Met for cutover 1, Not shown for cutover 2

All nine families in our base passed. Wateree brings two that were never tested: **Quillon Q7 1.x (3,717 accounts) and Corvane CL-500 2.x (383)**.

Rests on: T-09 against the communicator file. Workbook: AR-08 families.

##### AR-09 Encrypted, and nothing exposed: Met

Tunnels have keys and preshared keys at both ends, and the outside scan found only port 10500. The exports show no outbound path for backups or time, yet both work. Otis should confirm what path they use.

Rests on: T-10, firewall export.

##### AR-10 Replication within half the circuit: Met

The combined worst minute, 230 signals/s at 18.4 KB each, is 33.8 Mb/s. That is 36% of the 94 Mb/s the tunnel carries (18% for our base alone).

Rests on: storm counts, T-02 WAL sheet, T-01.

##### AR-11 Rebuild within four hours: Met

T-11 took 2 h 10 min for 180 GB. Scaled by size, that is 2 h 14 min at 186 GB and 3 h 35 min at 298 GB with the Wateree history. The second leaves only 25 minutes, on an estimated size. Keep the borrowed server (Harbison open item 2) until one full-size restore has been timed.

Rests on: T-11, migration plan Storage sheet.

##### AR-12 72 hours steady: Met

There was no change of primary or cluster leader in 72 hours. Our January 8 export fits: the database is still on the timeline it was left on after T-07.

Rests on: T-12, cluster export.

#### 3. What has to change, in what order, at what cost

Items 1 to 9 start Tuesday, January 20 and can run side by side. The order matters in two places. Items 1 to 6 must all be in before the retest, and item 2 must never go live without item 6, or storm capacity falls to 21.8 signals/s a line. Exact settings, before and after, are on the workbook's Settings sheet.

|     | **Change**                                                                                                                                                                                                                    | **Plan item** | **Closes**    | **In by**      | **Cost**        |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|---------------|----------------|-----------------|
| 1   | Private tunnel from Greenville to the witness over the internet, not through Columbia. Same order: let Greenville manage its own firewall                                                                                     | CR-01         | AR-04         | Jan 21         | \$640.00        |
| 2   | One cluster change set: both col-db2 and gvl-db1 confirm every save (synchronous_node_count: 2); strict mode off; wal_sender_timeout and wal_receiver_timeout 10s, loop_wait 5; Columbia preferred when only one server fails | CR-02         | AR-03, 04, 05 | Jan 20         | \$480.00        |
| 3   | Second directory and DNS server at Greenville, on the host there. Otis adds the firewall rules                                                                                                                                | CR-11         | AR-07         | Jan 23         | \$1,850.00      |
| 4   | ack = commit on all application servers; both directory servers listed, nearest first. We do this ourselves                                                                                                                   | CR-12         | AR-03, 07     | Jan 23         | \$0.00          |
| 5   | New line L13 with prefixes 72 and 73                                                                                                                                                                                          | CR-05         | AR-01         | Jan 22         | \$1,150.00      |
| 6   | Halyard rule regression, then single-transaction mode                                                                                                                                                                         | CR-04         | AR-01         | **Jan 29**     | \$2,400.00      |
| 7   | Over-the-air correction: 2,096 of our units now, and 2,869 Wateree units from February 9, once Greenville is live                                                                                                             | CR-07         | AR-06         | Jan 26, Feb 13 | \$5,461.50      |
| 8   | Dealer visits to commercial fire units that cannot be updated over the air: 27 ours (Newberry), 31 Wateree (Shaw Area)                                                                                                        | CR-08         | AR-06         | Feb 2          | \$5,510.00      |
| 9   | Message tests for Quillon Q7 1.x and Corvane CL-500 2.x. Early, in case one fails                                                                                                                                             | CR-09         | AR-08         | Jan 22         | \$700.00        |
| 10  | One retest visit, RT-1 to RT-6                                                                                                                                                                                                | CR-10         | All reopened  | Feb 3          | \$1,900.00      |
|     | **Total. Cutover 1 needs \$12,140.60 of it, cutover 2 the other \$7,950.90**                                                                                                                                                  |               |               |                | **\$20,091.50** |

##### Dates this gives us

| **Date**                         | **What happens**                                                               |
|----------------------------------|--------------------------------------------------------------------------------|
| Fri Jan 16                       | Orders signed. Monday is a holiday, so lead times start Tuesday, January 20    |
| Thu Jan 29                       | Item 6 is in. It is the last server, network or Halyard change                 |
| Fri Jan 30, Mon Feb 2, Tue Feb 3 | Retest visit. The last of our commercial fire visits is done February 2        |
| Thu Feb 5, 18:00                 | 72-hour run ends                                                               |
| Fri Feb 6                        | Decision on cutover 1                                                          |
| **Sat Feb 7**                    | **Cutover 1:** our 31,400 accounts                                             |
| Fri Feb 13, end of day           | Wateree corrections done. Decision on cutover 2 and on full acceptance         |
| **Sat Feb 14**                   | **Cutover 2:** 19,600 Wateree accounts                                         |
| Sat Feb 14 and Sat Feb 21        | The fallback pair, if a retest fails or the orders are signed after January 20 |

January 31 fails twice over: the retest cannot end before February 3, nor the fire account visits before February 2. Our own accounts can wait, since the present platform runs until June 30 at no added cost. Wateree cannot, because its receivers go off on February 28. The contract ties Harbison's final payment to written acceptance, so I would approve only cutover 1 on February 6 and hold written acceptance until the cutover 2 items are Met.

**Item 2 and the October 21 decision.** With strict mode off, every save is still confirmed in both buildings while both are up. If one is lost, the other carries on alone and has one copy until a second server is back. The way to keep strict mode is a second Greenville database server (CR-03, \$9,850). It takes 25 business days, so Wateree would move on March 7, after the lease ends. I recommend it later. It must copy from gvl-db1, not from Columbia, or replication doubles to 72% of what the circuit carries and fails AR-10.

**Not proposed.** The faster circuit (CR-06) takes 60 business days. Leaving the second copy in Columbia keeps the speed but fails AR-03.

**One risk outside the twelve.** Pinegrove carries our main receiver address, the Greenville circuit and Columbia's link to the witness. If Pinegrove fails as a whole today, both sites stop. After items 1 and 2, Greenville takes over. If only our Pinegrove internet line fails, most communicators move to Greenville while Columbia is still in charge, and no document says what happens to those signals. RT-3 step 4 finds out.

#### 4. Retests for Lucas to run as written

Friday, January 30: RT-0, RT-1 twice, RT-2. Monday, February 2: RT-3, RT-4, RT-5, and RT-6 starts at 18:00. Nothing is changed on the platform after RT-0. If something has to be, the tests it could affect start again. "Numbered signals" means SignalGen with a sequence number in every signal and a log of which numbers were acknowledged, and when. Send us the raw logs with the results.

##### RT-0 Settings check, before anything else

Export both configurations as Otis did on January 8 and compare them with the Settings sheet. Then check: patronictl list shows col-db2 **and** gvl-db1 as Sync Standby; on gvl-fw1, show ip route 10.60.0.11 points to the new tunnel, not wg10; etcdctl endpoint health --cluster is healthy from gvl-etcd1. **Pass:** every line matches. Do not start RT-1 otherwise.

##### RT-1 Loss of Columbia (AR-03, AR-04, AR-06, AR-07, AR-08)

The live floor is not touched. Columbia's firewall, switches and colhv3 stay on, and we cut Greenville and the witness off from them instead. Management access goes through Columbia, so have one person at the gvl-fw1 console, one at the wit-fw1 provider console and one at the colhv1 and colhv2 power controls.

1.  Set up one bench unit of each of the 11 families, on an internet line that uses neither site. Primary 198.51.100.20, alternate 203.0.113.20, with the slowest timers that family has in the corrected file. Poll every 30 s.

2.  Seat ten operators at Greenville, all signed out. Restart Halyard on gvl-app1 so that no old session is valid.

3.  Start generator A in Columbia: 25 numbered signals/s to 10.10.20.10, across L01 to L10 and L13. Let it run five minutes.

4.  Agree a clock time T0. At T0, all within 5 seconds: on gvl-fw1 sudo ip link set eth2 down; on wit-fw1 sudo ip link set wg60 down; cut power to colhv1 and colhv2 together, with no shutdown. If it takes longer than 5 seconds the run is void, because a gap is what hid the fault in T-07.

5.  At T0 + 30 s start generator B on a Greenville seat: 5 numbered signals/s to 10.20.20.11, same lines, repeating each until acknowledged.

6.  At T0 + 2 min the ten operators start to sign in, then work signals from the queue.

7.  Keep Columbia off for 30 minutes. Nobody switches anything on.

8.  **With Columbia still off,** export the signal log, the operator queue and the Halyard log from Greenville, and photograph a seat showing the queue and the clock.

9.  Restore: set wg60 and eth2 up, power the hosts on, wait until both standbys show Sync Standby, then patronictl switchover to col-db1. Run the whole test once more.

**Pass, in both runs:**

- The first generator B signal is in the operator queue by T0 + 120 s.

- No "commit outstanding" line appears after that, and every B signal acknowledged is in the queue export from step 8.

- Every number Columbia acknowledged is in Greenville's signal log. None missing.

- Ten of ten operators have signed in and handled a signal by T0 + 15 min.

- Each bench unit is acknowledged by Greenville within 180 s of its first unanswered frame. It then sends alarm, restore, supervision and encrypted frames, and each arrives as the right event. The CL-500 2.x is exempt from the 180 s only.

- Nobody touches a server or a setting between T0 and T0 + 30 min.

##### RT-2 Loss of one server (AR-02, AR-03)

1.  Run 20 numbered signals/s at Columbia. Cut power to one at a time, and return to normal before the next: col-db1, col-db2, gvl-db1, col-app1, col-rcv1, col-etcd1, gvl-etcd1, wit-etcd1, then whole hosts colhv1, colhv2 and gvlhv1.

2.  For col-app1, first send 200 signals/s to L01 until the log shows its line depth above 200, then cut the power with those signals waiting.

3.  After each, compare the generator's list of acknowledged numbers with the signal log.

**Pass:**

- The next signal is in the queue within 60 s, each time, with no manual action.

- Every acknowledged number is in the signal log exactly once.

- When col-db1, col-app1 or colhv1 goes, col-db2 and col-app2 take over, not Greenville.

##### RT-3 Loss of the circuit (AR-05)

1.  Run 20 numbered signals/s at Columbia. On col-db1, col-db2 and gvl-db1 log SELECT now(), pg_is_in_recovery(); every second.

2.  On col-fw1 sudo ip link set eth2 down. Leave it 30 minutes. Set it up again.

3.  Find the longest gap between signals reaching the queue, and how long gvl-db1 takes to show Sync Standby again.

4.  Separately, with everything normal, block 198.51.100.20 for one bench unit, as in T-06, and send an alarm. **Record only, no pass mark:** does Greenville acknowledge it, and does it reach the operator queue? Tell us the same day.

**Pass (steps 1 to 3):**

- Longest gap is 30 s or less. We expect about 15.

- gvl-db1 is in recovery in every sample, and col-db1 in none.

- No acknowledged number is missing.

- gvl-db1 is a Sync Standby again within 10 minutes.

##### RT-4 Storm replay (AR-01, AR-10)

1.  Servers in their final places, Columbia primary, normal circuit. Load the 90-minute trace from the workbook sheet RT-4 replay trace: 635,034 signals on 11 lines. Spread each minute's count at random, not evenly. Keep T-02's mix.

2.  Replay it at real speed. Record for every signal: line, received, committed, in queue. Every 10 s read /sys/class/net/eth2/statistics/tx_bytes on col-fw1.

3.  For each line take the 15 minutes named in row 4 of the sheet and work out the share in the queue within 10 s of receipt.

**Pass:**

- 99% or more on each of the 11 lines. No averaging across lines.

- No acknowledged signal is missing, and no line has a backlog at the end.

- Circuit use in the busiest minute is 50 Mb/s or less. We expect under 40.

Report the time per signal for each line. We expect about 14.3 ms. Above 20 ms, call us even if it passes.

##### RT-5 Security (AR-09)

After item 1, scan every public address at COL, GVL and WIT from outside, all TCP ports and the common UDP ports (included in CR-01). Capture 15 minutes each on the circuit and on the internet side of all three firewalls. From outside, and from an operator seat, try ports 2379, 2380, 5432 and 8008 with no certificate or password. **Pass:** only port 10500 answers, at the three receiver addresses; nothing answers at the witness; the captures show only WireGuard and encrypted DC-09 between sites and communicators; every attempt is refused.

##### RT-6 72 hours steady (AR-12)

Monday, February 2, 18:00 to Thursday, February 5, 18:00, on a copy of live signals, with no tests or changes. Save patronictl history, patronictl list and etcdctl endpoint status --cluster at the start and end, with the Patroni logs. **Pass:** same primary, same timeline, same etcd leader and term, and gvl-db1 never dropped as Sync Standby.

**Before each cutover.** Maria exports the communicator file again (February 6 for our accounts, February 13 for the combined base) and pastes it into the workbook. Pass is 98% or more of accounts and no commercial fire account failing. Cutover 2 also needs both family tests passed.

#### 5. What I assumed

- New accounts behave in a storm like the ones counted in 2024, and the WQ1 load divides by account count. Wateree can check the second with counts by prefix.

- Making Greenville confirm adds the round trip to each save and nothing else. RT-4 proves it or does not.

- Patroni's promotion rule and timer behavior are from its published documentation. They are not in the folder.

- One CR-10 visit covers RT-1 to RT-4 and the start of RT-6, with logs collected after it ends. Lucas should confirm on Friday.

- Moving the Wateree units' primary address to Columbia is already paid for. I priced only the corrections.

- The six state gateways on L12 are not in the communicator file. Maria should confirm that they can reach Greenville.

## CCS\_Platform\_Verification\_Workbook.xlsx

[Open the file](output/CCS_Platform_Verification_Workbook.xlsx) · Excel workbook, 1.5 MB

**Sheet: Read me**

| Two-site platform verification: calculations behind the report |   |
|---|---|
| Goes with | Two-Site Platform: Verification Against CCS-ENG-014, January 15, 2026 |
| How to read it | Start at Summary. Each figure there links to the sheet that works it out. All calculations are live: change a yellow cell and everything follows, dates and cost included. |
| Yellow cells, blue text | Inputs, with the source named next to them |
| Red / amber / green | Not met or over the limit / not shown or left as is / met or within the limit |
| Summary | The twelve requirements, the decision figures and the data checks |
| Inputs | Every constant, with its source |
| AR-01 lines | Load and capacity of each line in four arrangements, with chart and line plan |
| Queue A to Queue D | Minute-by-minute backlog on each line in each arrangement |
| Scaled load | Storm counts scaled to accounts after migration plus 25% |
| Raw CCS, Raw Wateree | Source counts, unchanged. Wateree times are UTC and are converted |
| AR-02 04 05 timing | Stoppage times, timer arithmetic, and the T-07 timeline from the log |
| AR-06 summary, profiles, action list | Every communicator profile tested against the rule; what to correct and what it costs |
| AR-08 families | Families in the base against families tested |
| AR-10 AR-11 | Circuit use and rebuild time |
| Changes and cost | Order, cost against contingency, and options not taken |
| Schedule | Dates from the signing date and lead times |
| Settings | Exact settings before and after. RT-0 reads these back |
| RT-4 replay trace | The load file for the storm replay |
| Other points | Smaller things found on the way |
| Main assumptions | 1. New accounts behave in a storm like the accounts counted in 2024. 2. Making Greenville confirm adds the round trip to each commit wait and nothing else. 3. Storm load inside queue WQ1 divides by account count. 4. Repeat frames from communicators that time out are not modelled, so a line that … |

**Sheet: Summary**

| Twelve requirements: measured or calculated value against the limit |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Values in column D and E are live links. Status is our judgment under CCS-ENG-014 section 4.1. "Today" means as delivered, before any change. |   |   |   |   |   |   |   |   |
| ID | Requirement | Measure | Cutover 1 base | Combined base | Limit | Status today, cutover 1 | Status today, cutover 2 | What it rests on |
| AR-01 | 99% on time on every line at storm load | Lowest line, on time: as delivered | 1 | 1 | 0.99 | Not shown | Not shown | T-02 spread load evenly in one rack. Passes by calculation only in the arrangement that fails AR-03 |
|   |   | once Greenville confirms commits, no other change | 0.2281 | 0 | 0.99 |   |   | Queue B |
|   |   | with single mode and L13 (the plan) | 1 | 1 | 0.99 |   |   | Queue D. To be proved by RT-4 |
| AR-02 | Loss of one server | Longest time to resume (s) | 47.9 | 47.9 | 60 | Met | Met | T-03, and T-07 log for a whole host |
| AR-03 | No acknowledged signal lost |   | Config | Config | none lost | Not met | Not met | ack = receipt; queue in memory of one server; second copy in the same building |
| AR-04 | Loss of Columbia | Time until a signal could be saved at Greenville, T-07 (s) | 886 | 886 | 120 | Not met | Not met | T-07 log; firewall and cluster export |
| AR-05 | Loss of the circuit | Longest gap, T-05 (s) | 0.2 | 0.2 | 30 | Met | Met | T-05. Reopens with the changes |
| AR-06 | 98% of accounts to Greenville in 180 s | Share passing | 0.9304 | 0.8928 | 0.98 | Not met | Not met | Communicator file |
|   | Every commercial fire account | Commercial fire failing | 258 | 385 | 0 | Not met | Not met | Communicator file |
| AR-07 | Ten operators sign in within 15 min |   | Config | Config | 10 in 15 min | Not met | Not met | Only directory server is col-dc1, in Columbia. T-08 operators were already signed in |
| AR-08 | Every communicator family tested | Families in base not tested | 0 | 2 | 0 | Met | Not shown | T-09 against the communicator file |
| AR-09 | Encrypted, nothing exposed |   | T-10 | T-10 | none exposed | Met | Met | T-10 and firewall export. Reopens with CR-01 |
| AR-10 | Replication share of the circuit | Share of 94 Mb/s usable | 0.1806 | 0.3598 | 0.5 | Met | Met | Storm counts x log volume from T-02, T-01 throughput |
| AR-11 | Rebuild in 4 h | Hours | 2.2389 | 3.587 | 4 | Met | Met | T-11 scaled to size after migration |
| AR-12 | 72 hours with no change of leader | Changes | 0 | 0 | 0 | Met | Met | T-12. Cluster export January 8 agrees: timeline 10, as left on December 11 |
|   | Decision figures |   | Value |   |   |   |   |   |
|   | Cost of the plan (USD) |   | 20091.5 |   |   |   |   |   |
|   | Contingency left after it (USD) |   | 1208.5 |   |   |   |   |   |
|   | Cutover 1 |   | 2026-02-07 |   |   |   |   |   |
|   | Cutover 2 |   | 2026-02-14 |   |   |   |   |   |
|   | Checks on the data |   | Result |   |   |   |   |   |
|   | Communicator file totals 31,400 + 19,600 = 51,000 |   | OK |   |   |   |   |   |
|   | Communicator file agrees with line plan, line by line |   | OK |   |   |   |   |   |
|   | CCS raw total equals file total (627,293 signals) |   | OK |   |   |   |   |   |
|   | All 480 minutes present for both bases |   | OK |   |   |   |   |   |
|   | Every failing profile is in exactly one failure group |   | OK |   |   |   |   |   |
|   | Action list total equals failing accounts |   | OK |   |   |   |   |   |
|   | Families add up to the base |   | OK |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are inputs taken from the source named. Everything else in the workbook calculates from these. |   |   |   |
| Input | Value | Unit | Source |
| Limits (CCS-ENG-014 rev 2) |   |   |   |
| Headroom on storm load | 0.25 |   | AR-01 |
| Time allowed from receipt to operator queue | 10 | s | AR-01 |
| Share that must make it, per line, busiest 15 min | 0.99 |   | AR-01 |
| Loss of one server: resume within | 60 | s | AR-02 |
| Loss of Columbia: Greenville working within | 120 | s | AR-04 |
| Loss of circuit: longest stoppage | 30 | s | AR-05 |
| Communicator reporting to Greenville within | 180 | s | AR-06 |
| Share of all accounts that must make it | 0.98 |   | AR-06 |
| Replication share of the circuit | 0.5 |   | AR-10 |
| Rebuild from backup within | 4 | h | AR-11 |
| Time per signal (Load Test Results, Timing sheet, mean of 12 lines) |   |   |   |
| Query work per signal | 3.8 | ms | T-02 Timing B16 |
| Wait per commit, measured | 0.9 | ms | T-02 Timing D16. Synchronous standby was col-db2, same rack |
| Commits per signal, txn\_mode = step | 4 |   | Halyard guide 5.1. Current setting |
| Commits per signal, txn\_mode = single | 1 |   | Halyard guide 5.2 |
| Round trip during T-02, col-db1 to either standby | 0.2 | ms | T-02 Environment B5 |
| Round trip Columbia to Greenville, average | 9.8 | ms | Acceptance report T-01 |
| Round trip Columbia to Greenville, 99th percentile | 10.6 | ms | Acceptance report T-01 |
| Round trip the carrier guarantees | 12 | ms | Acceptance report T-01 |
| Wait per commit when Greenville must confirm | 10.5 | ms | Calculated: measured wait, with the 0.2 ms rack round trip replaced by the real one |
| Replication and circuit |   |   |   |
| Write-ahead log per signal | 18.4 | KB (10^3) | T-02 WAL sheet, highest of three runs |
| Circuit size | 100 | Mb/s | Design section 8 |
| Measured throughput through the tunnel | 94 | Mb/s | Acceptance report T-01 |
| Database size and rebuild |   |   |   |
| CCS database | 186 | GB | Migration plan, Storage B4 |
| Wateree history to import | 112 | GB | Migration plan, Storage B5 (estimate from trial import) |
| Size restored in T-11 | 180 | GB | Acceptance report T-11 |
| Time taken in T-11 | 130 | min | Acceptance report T-11 (2 h 10 min) |
| Cluster timers, as exported January 8 |   |   |   |
| ttl (leader and member lease) | 30 | s | patronictl show-config |
| loop\_wait, now | 10 | s | patronictl show-config |
| retry\_timeout | 10 | s | patronictl show-config |
| wal\_sender\_timeout, now | 60 | s | patronictl show-config |
| loop\_wait, proposed | 5 | s | Our proposal, report section 3 |
| wal\_sender\_timeout, proposed | 10 | s | Our proposal, report section 3 |
| Money |   |   |   |
| Project contingency left, 2026-01-09 | 21300 | USD | Migration plan, Change rates A18 |
| Addresses |   |   |   |
| Greenville receiver | 203.0.113.20 |   | Design section 4 |
| Columbia receiver on carrier B | 198.51.100.212 |   | Design section 4 |
| Wateree backup receiver, off after February 28 | 192.0.2.44 |   | Design section 4; plan Dates row 8 |

**Sheet: AR-01 lines**

| AR-01: load and capacity of each line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Load = September 27, 2024 count x account growth x (1 + headroom). Capacity = 1,000 / time per signal. One processor per line, one signal at a time (Halyard guide 4.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | What it is | Commits per signal | Wait per commit (ms) | Time per signal (ms) | Capacity per line (signals/s) |   |   |   |   |   |   |   |   |   |   |
| A | As delivered: second copy in Columbia, step mode | 4 | 0.9 | 7.4 | 135.135 |   |   |   |   |   |   |   |   |   |   |
| B | Greenville confirms every commit, step mode | 4 | 10.5 | 45.8 | 21.8341 |   |   |   |   |   |   |   |   |   |   |
| C | Greenville confirms, single-transaction mode | 1 | 10.5 | 14.3 | 69.9301 |   |   |   |   |   |   |   |   |   |   |
| D | As C, with prefixes 72 and 73 moved from L09 to new line L13 | 1 | 10.5 | 14.3 | 69.9301 |   |   |   |   |   |   |   |   |   |   |
| D12 | As D, with the circuit at the 12 ms the carrier guarantees | 1 | 12.7 | 16.5 | 60.6061 |   |   |   |   |   |   |   |   |   |   |
| Line | Description | Accounts 2024-09-27 | Accounts after migration | Growth | Busiest 15 min starts | Busiest 15 min, scaled (signals/s) | Worst minute, scaled (signals/s) | On time, A | On time, B | On time, C | On time, D | Worst minute as share of D12 capacity | Line | Worst minute | Capacity A |
| L01 | Residential A | 3610 | 3820 | 1.0582 | 2024-09-27 07:16 | 15.0569 | 18.496 | 1 | 1 | 1 | 1 | 0.3052 | L01 | 18.496 | 135.135 |
| L02 | Residential B | 3480 | 3790 | 1.0891 | 2024-09-27 07:06 | 16.855 | 20.874 | 1 | 1 | 1 | 1 | 0.3444 | L02 | 20.874 | 135.135 |
| L03 | Residential C | 3900 | 4060 | 1.041 | 2024-09-27 07:10 | 22.249 | 28.2595 | 1 | 0.2722 | 1 | 1 | 0.4663 | L03 | 28.2595 | 135.135 |
| L04 | Northeast dealers | 3120 | 4510 | 1.4455 | 2024-09-27 07:21 | 24.1561 | 30.3558 | 1 | 0.2281 | 1 | 1 | 0.5009 | L04 | 30.3558 | 135.135 |
| L05 | Lexington / Irmo dealers | 3540 | 3960 | 1.1186 | 2024-09-27 07:01 | 18.8383 | 22.9788 | 1 | 1 | 1 | 1 | 0.3792 | L05 | 22.9788 | 135.135 |
| L06 | Commercial burglary | 3820 | 4120 | 1.0785 | 2024-09-27 07:12 | 13.6659 | 17.1217 | 1 | 1 | 1 | 1 | 0.2825 | L06 | 17.1217 | 135.135 |
| L07 | Commercial fire | 2950 | 3240 | 1.0983 | 2024-09-27 07:17 | 7.5997 | 9.3814 | 1 | 1 | 1 | 1 | 0.1548 | L07 | 9.3814 | 135.135 |
| L08 | Mixed, small dealers | 3480 | 3900 | 1.1207 | 2024-09-27 07:08 | 15.7784 | 18.8883 | 1 | 1 | 1 | 1 | 0.3117 | L08 | 18.8883 | 135.135 |
| L09 | Wateree WQ1 (prefixes 71, 72, 73) | 13000 | 14000 | 1.0769 | 2024-09-27 07:13 | 68.8378 | 86.9615 | 1 | 0 | 0.3317 | see below | n/a (split) | L09 unsplit | 86.9615 | 135.135 |
| L10 | Wateree WQ2 (prefixes 74, 75) | 5200 | 5600 | 1.0769 | 2024-09-27 07:07 | 32.3077 | 40.2051 | 1 | 0.0967 | 1 | 1 | 0.6634 | L09 (71) | 42.8596 | 135.135 |
| L09 (71) | L09 after the split: prefix 71 only |   | 6900 |   | 2024-09-27 07:13 | 33.9272 | 42.8596 | - | - | - | 1 | 0.7072 | L13 | 44.1019 | 135.135 |
| L13 | New line: prefixes 72 and 73 |   | 7100 |   | 2024-09-27 07:13 | 34.9106 | 44.1019 | - | - | - | 1 | 0.7277 | L10 | 40.2051 | 135.135 |
| All lines | Same minute and same 15 minutes for every line |   | 51000 |   | 2024-09-27 07:11 | 200.789 | 229.735 |   |   |   |   |   |   |   |   |
| Columns I to L: share of signals in the line's busiest 15 minutes that reach the operator queue within 10 s. Red is below 99%. From sheets Queue A to Queue D. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L11 (test) and L12 (six gateways, under 50 signals a day each) carry no storm load and are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L09 split: the Wateree export counts by queue, not by prefix, so the storm load is divided by account count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L03 is one prefix (13), so it cannot be split. That is why more lines alone cannot fix arrangement B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line plan, from Migration and Change Plan rev E |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Description | Prefix | Accounts 2024-09-27 | Accounts after migration | Origin | Cutover |   |   |   |   |   |   |   |   |   |
| L01 | Residential A | 10 | 3610 | 3820 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L02 | Residential B | 11 | 1940 | 2110 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L02 | Residential B | 12 | 1540 | 1680 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L03 | Residential C | 13 | 3900 | 4060 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L04 | Northeast dealers | 20 | 1830 | 2620 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L04 | Northeast dealers | 21 | 1290 | 1890 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L05 | Lexington / Irmo dealers | 22 | 2000 | 2240 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L05 | Lexington / Irmo dealers | 23 | 1540 | 1720 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L06 | Commercial burglary | 30 | 2180 | 2350 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L06 | Commercial burglary | 31 | 1640 | 1770 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L07 | Commercial fire | 40 | 2950 | 3240 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 50 | 545 | 610 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 51 | 480 | 540 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 52 | 420 | 470 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 53 | 405 | 455 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 54 | 385 | 430 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 55 | 365 | 410 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 56 | 345 | 385 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 57 | 295 | 330 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L08 | Mixed, small dealers | 58 | 240 | 270 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L09 | Wateree queue WQ1 | 71 | 6400 | 6900 | Wateree | 2 |   |   |   |   |   |   |   |   |   |
| L09 | Wateree queue WQ1 | 72 | 4020 | 4300 | Wateree | 2 |   |   |   |   |   |   |   |   |   |
| L09 | Wateree queue WQ1 | 73 | 2580 | 2800 | Wateree | 2 |   |   |   |   |   |   |   |   |   |
| L10 | Wateree queue WQ2 | 74 | 3060 | 3300 | Wateree | 2 |   |   |   |   |   |   |   |   |   |
| L10 | Wateree queue WQ2 | 75 | 2140 | 2300 | Wateree | 2 |   |   |   |   |   |   |   |   |   |
| L11 | Test and dealer diagnostics | 99 | 0 | 0 | CCS | 1 |   |   |   |   |   |   |   |   |   |
| L12 | State agency gateway (daily check-ins only) | 98 | 6 | 6 | CCS | 1 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: AR-02 04 05 timing**

| AR-02, AR-04, AR-05: how long processing stops |   |   |   |   |
|---|---|---|---|---|
| Left to right: what was measured, and what the settings allow once Columbia has to wait for Greenville. |   |   |   |   |
| Loss of one server (T-03, as delivered) | Measured (s) | Limit (s) | Within? | Note |
| col-db1 (primary) | 46 | 60 | Yes |   |
| col-db2 (synchronous standby) | 37 | 60 | Yes | Writes stopped until gvl-db1 took the role |
| gvl-db1 | 0 | 60 | Yes | Will no longer be 0 once Greenville confirms commits |
| col-app1 (active) | 13 | 60 | Yes | Signals waiting in its memory are lost: see AR-03 |
| col-rcv1 | 3 | 60 | Yes |   |
| col-etcd1, gvl-etcd1, wit-etcd1 | 0 | 60 | Yes |   |
| Whole host colhv1 (from T-07 log: 22:04:10.0 off, 22:04:57.9 second copy restored) | 47.9 | 60 | Yes | No signals were running then, so this is indicative |
| Longest | 47.9 | 60 | Yes |   |
| Loss of the circuit, after Greenville is made to confirm commits | Stoppage (s) | Limit (s) | Within? | Basis |
| Present timers, worst case: wal\_sender\_timeout + loop\_wait | 70 | 30 | No | With the new Greenville to witness tunnel, gvl-db1 keeps its member lease, so only the 60 s timeout drops it |
| Present timers, if the member lease also runs out: ttl + loop\_wait | 40 | 30 | No | T-03 measured 37 s for the loss of col-db2, which fits this |
| Proposed timers: wal\_sender\_timeout + loop\_wait | 15 | 30 | Yes | To be confirmed by RT-3 |
| Check: ttl must be at least loop\_wait + 2 x retry\_timeout | 25 | 30 | Yes | Patroni rule for safe timers |
| T-07 site loss: events from the merged log, December 11, 2025 | Clock (EST) | s after 22:09:30 |   | What it shows |
| colhv1 off (col-db1, col-app1, col-rcv1, col-etcd1) | 22:04 | -320 |   | Columbia was taken down in two steps, 5 min 20 s apart |
| gvl-db1 becomes the synchronous standby | 22:04 | -272.1 |   | Only possible because colhv2 was still up. In a real site loss col-db2 holds this role and goes down too |
| colhv2 off. Tester starts the clock | 22:09 | 0 |   | Columbia firewall stays on, so Greenville keeps its route to the witness |
| gvl-db1 promoted | 22:10 | 40.8 |   |   |
| gvl-db1 accepts connections | 22:10 | 41.4 |   | The report stops here: "41 s" |
| gvl-app1 starts lines L01 to L12 | 22:10 | 47.6 |   |   |
| "No standbys available!" | 22:10 | 50.9 |   | Strict mode now blocks every commit |
| First test signal received, ACK sent in 2 ms | 22:12 | 155.7 |   | Acknowledged but not saved |
| colhv1 powered on | 22:20 | 680 |   | Restoration begins |
| L01: first commit outstanding 600 s | 22:22 | 755.2 |   |   |
| col-db1 streaming as synchronous standby | 22:24 | 885.9 |   | Greenville has a second copy again, in Columbia |
| Lines report caught up | 22:24 | 886 |   | First moment any signal could reach the queue |
| Queue checked: 20 of 20 present | 22:26 | 1000 |   | Two minutes after Columbia came back |
| Greenville able to put a signal in the queue, after loss of colhv2 (s) | 886 | 120 | No | Took the return of a Columbia server. With Columbia still down it would not have happened |
| Longest time an acknowledged signal sat unsaved (s) | 730.3 |   |   |   |

**Sheet: AR-06 summary**

| AR-06: accounts that reach Greenville in time after loss of Columbia |   |   |   |
|---|---|---|---|
| First cutover = existing CCS base (L01 to L08). Second = both bases. Six state gateways on L12 are not in the communicator file and are not counted. |   |   |   |
|   | CCS base (cutover 1) | Wateree base | Combined (cutover 2) |
| All accounts | 31400 | 19600 | 51000 |
| Pass today | 29216 | 16317 | 45533 |
| Fail: alternate is Columbia carrier B (198.51.100.212) | 1358 | 0 | 1358 |
| Fail: alternate is Wateree backup (192.0.2.44), off after February 28 | 0 | 2390 | 2390 |
| Fail: no alternate programmed | 580 | 647 | 1227 |
| Fail: alternate is Greenville but slower than 180 s | 246 | 246 | 492 |
| Total failing today | 2184 | 3283 | 5467 |
| Share passing today (limit 98%) | 0.9304 | 0.8325 | 0.8928 |
| Commercial fire accounts (all lines) | 4054 | 818 | 4872 |
| Commercial fire failing today (limit 0) | 258 | 127 | 385 |
| Correction | CCS base (cutover 1) | Wateree base | Combined (cutover 2) |
| Units corrected over the air (CR-07) | 2096 | 2869 | 4965 |
| of which commercial fire | 231 | 96 | 327 |
| Units corrected by dealer visit (CR-08), all commercial fire | 27 | 31 | 58 |
| Left as they are: not OTA, not commercial fire | 61 | 383 | 444 |
| Cost over the air (USD) | 2305.6 | 3155.9 | 5461.5 |
| Cost of visits (USD) | 2565 | 2945 | 5510 |
| Share passing after correction (limit 98%) | 0.9981 | 0.9805 | 0.9913 |
| Commercial fire failing after correction | 0 | 0 | 0 |
| Accounts the 2% allowance permits to fail | 628 | 392 | 1020 |
| Cheapest course still inside 98%: OTA units that could be left out |   |   | 576 |
| which would save (USD) |   |   | 633.6 |
| Left as they are, that never reach Greenville (no usable alternate) | 61 | 137 | 198 |
| Left as they are, that reach Greenville late (300 s) | 0 | 246 | 246 |
| Cost to visit all of them as well (USD, not in the plan) | 5795 | 36385 | 42180 |
| T-06 check: does attempts x timeout predict the measured time? | Attempts x timeout (s) | Measured (s) | Match? |
| Tessel TG-4 5.2.4 | 60 | 60 | Yes |
| Tessel TG-4 4.8.0 | 80 | 80 | Yes |
| Corvane CL-500 3.2.1 | 120 | 120 | Yes |
| Linemark LX2 7.1.0 | 120 | 120 | Yes |
| Arrowpoint AP-LTE 1.9.4 | 160 | 160 | Yes |
| Beacon FC-90 4.1.1 | 60 | 60 | Yes |

**Sheet: AR-06 action list**

| AR-06: the profiles to correct, for Maria |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All profiles that fail today. Detail is looked up from AR-06 profiles. |   |   |   |   |   |   |   |   |   |   |   |
| Profile | Line | Dealer | Account type | Model | Firmware | Alternate now | Time (s) | Accounts | What we do | Cost (USD) | Setting to load |
| CP-1739 | L07 | Newberry Protective | Commercial fire | Beacon FC-90 | 3.7.5 | 198.51.100.212 | 80 | 27 | Dealer visit | 2565 | Alternate 203.0.113.20. Timers unchanged |
| CP-1064 | L01 | Olympia Security | Residential | Tessel TG-4 | 4.8.0 | none | 80 | 131 | OTA push | 144.1 | Alternate 203.0.113.20. Timers unchanged |
| CP-1085 | L01 | Shandon Security | Residential | Tessel TG-4 | 4.8.0 | none | 80 | 81 | OTA push | 89.1 | Alternate 203.0.113.20. Timers unchanged |
| CP-1175 | L02 | Blythewood Fire &amp; Security | Residential | Linemark LX2 | 7.1.0 | 203.0.113.20 | 240 | 158 | OTA push | 173.8 | Alternate stays 203.0.113.20. Timer 20 s x 6 attempts = 120 s |
| CP-1331 | L03 | West Columbia Security | Residential | Linemark LX2 | 7.1.0 | none | 120 | 188 | OTA push | 206.8 | Alternate 203.0.113.20. Timers unchanged |
| CP-1337 | L04 | Batesburg Alarm Co. | Residential | Arrowpoint AP-LTE | 2.0.1 | 198.51.100.212 | 60 | 102 | OTA push | 112.2 | Alternate 203.0.113.20. Timers unchanged |
| CP-1394 | L04 | Sandhills Alarm | Residential | Arrowpoint AP-LTE | 2.1.0 | 198.51.100.212 | 60 | 164 | OTA push | 180.4 | Alternate 203.0.113.20. Timers unchanged |
| CP-1430 | L04 | Kershaw Fire Equipment | Residential | Tessel TG-4 | 5.2.4 | 198.51.100.212 | 60 | 215 | OTA push | 236.5 | Alternate 203.0.113.20. Timers unchanged |
| CP-1448 | L04 | Shandon Security | Residential | Tessel TG-4 | 5.1.2 | 198.51.100.212 | 60 | 132 | OTA push | 145.2 | Alternate 203.0.113.20. Timers unchanged |
| CP-1466 | L05 | Cayce Lock &amp; Alarm | Residential | Corvane CL-500 | 3.2.1 | 198.51.100.212 | 120 | 186 | OTA push | 204.6 | Alternate 203.0.113.20. Timers unchanged |
| CP-1487 | L05 | Gills Creek Protective | Residential | Corvane CL-500 | 3.2.1 | 198.51.100.212 | 120 | 115 | OTA push | 126.5 | Alternate 203.0.113.20. Timers unchanged |
| CP-1580 | L06 | Blythewood Fire &amp; Security | Commercial burglary | Tessel TG-4 | 4.6.1 | 198.51.100.212 | 80 | 169 | OTA push | 185.9 | Alternate 203.0.113.20. Timers unchanged |
| CP-1601 | L06 | Lake Murray Security | Commercial burglary | Tessel TG-4 | 4.8.0 | 198.51.100.212 | 80 | 105 | OTA push | 115.5 | Alternate 203.0.113.20. Timers unchanged |
| CP-1655 | L06 | Fairfield Sound &amp; Security | Commercial burglary | Corvane CL-500 | 3.0.9 | none | 120 | 119 | OTA push | 130.9 | Alternate 203.0.113.20. Timers unchanged |
| CP-1700 | L07 | Cayce Lock &amp; Alarm | Commercial fire | Beacon FC-90 | 4.0.2 | 203.0.113.20 | 240 | 88 | OTA push | 96.8 | Alternate stays 203.0.113.20. Timer 20 s x 4 attempts = 80 s |
| CP-1745 | L07 | Newberry Protective | Commercial fire | Beacon FC-90 | 4.1.1 | 198.51.100.212 | 60 | 143 | OTA push | 157.3 | Alternate 203.0.113.20. Timers unchanged |
| CP-1814 | L08 | Gills Creek Protective | Residential | Linemark LX1 | 2.2 | none | 150 | 61 | Leave (inside 2%) | 0 | No change. Does not reach Greenville at all |
| CP-2396 | L10 | Shaw Area Security | Commercial fire | Beacon FC-90 | 3.7.5 | 192.0.2.44 | 80 | 31 | Dealer visit | 2945 | Alternate 203.0.113.20. Timers unchanged |
| CP-1895 | L09 | Bishopville Security | Residential | Tessel TG-4 | 4.8.0 | 192.0.2.44 | 80 | 579 | OTA push | 636.9 | Alternate 203.0.113.20. Timers unchanged |
| CP-2015 | L09 | Sumter Burglar Alarm | Residential | Quillon Q7 | 1.3.0 | 192.0.2.44 | 90 | 379 | OTA push | 416.9 | Alternate 203.0.113.20. Timers unchanged |
| CP-2045 | L09 | Wedgefield Alarm | Residential | Quillon Q7 | 1.4.2 | 192.0.2.44 | 90 | 233 | OTA push | 256.3 | Alternate 203.0.113.20. Timers unchanged |
| CP-2048 | L09 | Wedgefield Alarm | Residential | Tessel TG-4 | 4.6.1 | 192.0.2.44 | 80 | 355 | OTA push | 390.5 | Alternate 203.0.113.20. Timers unchanged |
| CP-2108 | L09 | Mayesville Systems | Residential | Tessel TG-4 | 5.2.0 | none | 60 | 159 | OTA push | 174.9 | Alternate 203.0.113.20. Timers unchanged |
| CP-2129 | L09 | Santee Alarm | Residential | Tessel TG-4 | 5.1.2 | none | 60 | 259 | OTA push | 284.9 | Alternate 203.0.113.20. Timers unchanged |
| CP-2219 | L09 | Palmetto Pines Security | Commercial burglary | Quillon Q7 | 1.4.2 | 192.0.2.44 | 90 | 125 | OTA push | 137.5 | Alternate 203.0.113.20. Timers unchanged |
| CP-2228 | L09 | Santee Alarm | Commercial burglary | Quillon Q7 | 1.4.2 | 192.0.2.44 | 90 | 78 | OTA push | 85.8 | Alternate 203.0.113.20. Timers unchanged |
| CP-2255 | L10 | Bishopville Security | Commercial fire | Beacon FC-90 | 4.0.2 | 192.0.2.44 | 60 | 96 | OTA push | 105.6 | Alternate 203.0.113.20. Timers unchanged |
| CP-2303 | L10 | Manning Fire &amp; Alarm | Residential | Linemark LX2 | 7.1.0 | 192.0.2.44 | 120 | 144 | OTA push | 158.4 | Alternate 203.0.113.20. Timers unchanged |
| CP-2345 | L10 | Wedgefield Alarm | Residential | Linemark LX2 | 7.0.3 | 192.0.2.44 | 120 | 233 | OTA push | 256.3 | Alternate 203.0.113.20. Timers unchanged |
| CP-2372 | L10 | Lugoff Alarm Service | Commercial burglary | Tessel TG-4 | 4.8.0 | none | 80 | 141 | OTA push | 155.1 | Alternate 203.0.113.20. Timers unchanged |
| CP-2393 | L10 | Santee Alarm | Commercial burglary | Tessel TG-4 | 4.8.0 | none | 80 | 88 | OTA push | 96.8 | Alternate 203.0.113.20. Timers unchanged |
| CP-2069 | L09 | Elgin Home Security | Residential | Corvane CL-500 | 2.4.0 | 203.0.113.20 | 300 | 152 | Leave (inside 2%) | 0 | No change. Reaches Greenville after 300 s |
| CP-2120 | L09 | Santee Alarm | Residential | Corvane CL-500 | 2.4.0 | 203.0.113.20 | 300 | 94 | Leave (inside 2%) | 0 | No change. Reaches Greenville after 300 s |
| CP-2246 | L09 | Wedgefield Alarm | Residential | Corvane CL-500 | 2.4.0 | 192.0.2.44 | 300 | 137 | Leave (inside 2%) | 0 | No change. Does not reach Greenville at all |
| Total |   |   |   |   |   |   |   | 5467 |   | 10971.5 |   |

**Sheet: AR-08 families**

| AR-08: communicator families in the base against T-09 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Family = model and major firmware version (CCS-ENG-014, AR-08). |   |   |   |   |   |   |
| Family | CCS accounts | Wateree accounts | Combined | Tested in T-09? | T-09 sample | Note |
| Tessel TG-4 4.x | 5487 | 2823 | 8310 | Yes | 4.8.0 |   |
| Tessel TG-4 5.x | 7496 | 3444 | 10940 | Yes | 5.2.4 |   |
| Corvane CL-500 2.x | 0 | 383 | 383 | No |   | AES-128 in this version; the 3.x tested uses AES-256. Test under CR-09 |
| Corvane CL-500 3.x | 4071 | 2293 | 6364 | Yes | 3.2.1 |   |
| Linemark LX1 2.x | 2224 | 1175 | 3399 | Yes | 2.2 |   |
| Linemark LX2 7.x | 4193 | 2372 | 6565 | Yes | 7.1.0 |   |
| Arrowpoint AP-LTE 1.x | 950 | 0 | 950 | Yes | 1.9.4 |   |
| Arrowpoint AP-LTE 2.x | 2925 | 2575 | 5500 | Yes | 2.1.0 |   |
| Beacon FC-90 3.x | 1228 | 399 | 1627 | Yes | 3.7.5 |   |
| Beacon FC-90 4.x | 2826 | 419 | 3245 | Yes | 4.1.1 |   |
| Quillon Q7 1.x | 0 | 3717 | 3717 | No |   | Model does not appear anywhere in the acceptance report. Test under CR-09 |
| Total | 31400 | 19600 | 51000 |   |   | Must equal 31,400 / 19,600 / 51,000 |
| Accounts in untested families | 0 | 4100 | 4100 |   |   |   |
| Families in the base | 9 | 10 | 11 | 2 | untested |   |

**Sheet: AR-10 AR-11**

| AR-10 circuit use and AR-11 rebuild time |   |   |   |
|---|---|---|---|
| AR-10: replication to Greenville at the AR-01 load | CCS only (cutover 1) | Combined (cutover 2) | Basis |
| Worst minute, all lines together (signals/s) | 115.357 | 229.735 | Clocks aligned: Wateree export is in UTC. Agrees with Harbison's 230 |
| Replication (Mb/s) | 16.9806 | 33.8171 | Signals/s x KB x 8 / 1,000 |
| Share of the 100 Mb circuit | 0.1698 | 0.3382 | Limit 50% |
| Share of the 94 Mb/s measured through the tunnel | 0.1806 | 0.3598 | Stricter reading: counts tunnel overhead |
| Stricter load: every line at its own busiest 15 min at once (signals/s) | 134.199 | 235.345 | Cannot happen in the 2024 data, shown as an upper bound |
| share of the 94 Mb/s | 0.2102 | 0.3685 |   |
| If a second Greenville database (CR-03) also copied straight from Columbia: share of 94 Mb/s | 0.3613 | 0.7195 | Breaks AR-10. It would have to copy from gvl-db1 instead |
| AR-11: rebuild from backup | CCS only (cutover 1) | Combined (cutover 2) | Basis |
| Database size (GB) | 186 | 298 | Migration plan, Storage |
| Rebuild time (h) | 2.2389 | 3.587 | T-11 scaled by size. Harbison: "restore time is governed by data volume" |
| Margin to 4 h (min) | 105.667 | 24.7778 |   |
| Size at which 4 h is reached (GB) | 332.308 | 332.308 |   |
| Wateree history could be this large before the limit is reached (GB) |   | 146.308 | Estimate is 112 |

**Sheet: Changes and cost**

| Changes, cost against contingency, and order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rates from Migration and Change Plan rev E, Change rates sheet. |   |   |   |   |   |   |   |   |   |
| Order | Item | Change | Quantity | Rate (USD) | Cost (USD) | Cutover 1 | Cutover 2 | Closes | Note |
| 1 | CR-01 | Tunnel Greenville to witness over the internet, with routes and rules | 1 | 640 | 640 | 640 | 0 | AR-04 | Includes port scan. Same order: let Greenville manage its own firewall |
| 2 | CR-02 | One cluster change set: Greenville confirms every commit, strict mode off, shorter timers, Columbia preferred | 1 | 480 | 480 | 480 | 0 | AR-03, 04, 05 | See Settings sheet |
| 3 | CR-11 | Second directory server at Greenville, on gvlhv1 | 1 | 1850 | 1850 | 1850 | 0 | AR-07 | Free on gvlhv1: 10 vCPU, 48 GB |
| 4 | CR-12 | Halyard settings: ack = commit; Greenville directory first in the list | 1 | 0 | 0 | 0 | 0 | AR-03, 07 | CCS does this |
| 5 | CR-05 | New line L13 with prefixes 72 and 73 | 1 | 1150 | 1150 | 0 | 1150 | AR-01 | Must be in before the storm replay |
| 6 | CR-04 | Halyard rule regression and single-transaction mode | 1 | 2400 | 2400 | 2400 | 0 | AR-01 | Longest lead time. Sets the retest date |
| 7 | CR-07 | Over-the-air profile push, CCS units | 2096 | 1.1 | 2305.6 | 2305.6 | 0 | AR-06 |   |
| 7 | CR-07 | Over-the-air profile push, Wateree units | 2869 | 1.1 | 3155.9 | 0 | 3155.9 | AR-06 |   |
| 8 | CR-08 | Dealer visits, CCS commercial fire (CP-1739) | 27 | 95 | 2565 | 2565 | 0 | AR-06 | Newberry Protective |
| 8 | CR-08 | Dealer visits, Wateree commercial fire (CP-2396) | 31 | 95 | 2945 | 0 | 2945 | AR-06 | Shaw Area Security |
| 9 | CR-09 | Message test: Quillon Q7 1.x and Corvane CL-500 2.x | 2 | 350 | 700 | 0 | 700 | AR-08 |   |
| 10 | CR-10 | One retest visit: RT-1 to RT-6 | 1 | 1900 | 1900 | 1900 | 0 | All reopened | Starts the business day after CR-04 is in |
|   |   | Total |   |   | 20091.5 | 12140.6 | 7950.9 |   |   |
|   |   | Contingency |   |   | 21300 |   |   |   |   |
|   |   | Left after this plan |   |   | 1208.5 |   |   |   |   |
|   |   | One more retest visit, if RT-1 to RT-6 do not all pass |   |   | 1900 |   |   |   |   |
|   |   | Over contingency if that visit is needed |   |   | 691.5 |   |   |   |   |
|   | Item | Considered and not proposed |   |   | Cost (USD) |   |   |   | Why not |
|   | CR-03 | Second database server at Greenville, and keep strict mode |   |   | 9850 |   |   |   | 25 business days: ready after both cutover dates and the Wateree lease (see Schedule). Over contingency. Recommended later |
|   | CR-06 | Wavelength circuit at 4.6 ms |   |   | 83900 |   |   |   | 60 business days. 36-month term. In step mode a line would still carry only the figure below |
|   |   | capacity per line at 4.6 ms, step mode (signals/s) |   |   | 40 |   |   |   | Below L09's load, split or not at its worst minute |
|   | CR-05 | Add lines and stay in step mode |   |   | 1150 |   |   |   | L03 is a single prefix at 22.3 signals/s against 21.8 capacity. It cannot be split |
|   |   | Leave the second copy in Columbia |   |   | 0 |   |   |   | Fails AR-03, which may not be waived |

**Sheet: Schedule**

| Dates |   |   |   |   |   |
|---|---|---|---|---|---|
| Business days, starting the first business day after the order is signed. Holiday from the plan: January 19. Dates calculate from the signing date. |   |   |   |   |   |
| Input | Date |   |   |   |   |
| Orders signed | 2026-01-16 |   |   |   |   |
| Holiday | 2026-01-19 |   |   |   |   |
| Cutover 1 as planned | 2026-01-31 |   |   |   |   |
| Cutover 2 as planned | 2026-02-14 |   |   |   |   |
| Wateree lease ends | 2026-02-28 |   |   |   |   |
| Change | Lead time (business days) | First day | In by end of | Needed by | Note |
| CR-01 Tunnel Greenville to witness | 2 | 2026-01-20 | 2026-01-21 | 2026-01-29 | Server or network change |
| CR-02 Cluster change set | 1 | 2026-01-20 | 2026-01-20 | 2026-01-29 | Server or network change |
| CR-11 Directory server at Greenville | 4 | 2026-01-20 | 2026-01-23 | 2026-01-29 | Server or network change |
| CR-12 Halyard settings | 0 | 2026-01-20 | 2026-01-23 | 2026-01-29 | ack on day 1; directory list when CR-11 is in |
| CR-05 New line L13 | 3 | 2026-01-20 | 2026-01-22 | 2026-01-29 | Halyard change |
| CR-04 Single-transaction mode | 8 | 2026-01-20 | 2026-01-29 | 2026-01-29 | Halyard change. Critical path |
| CR-09 Message tests, two families | 3 | 2026-01-20 | 2026-01-22 | 2026-02-13 | Early, to leave time if one fails |
| CR-07 Over-the-air push | 5 | 2026-01-20 | 2026-01-26 | 2026-02-06 | CCS units first. Wateree units from February 9 to 13, once Greenville is live |
| CR-08 Dealer visits | 10 | 2026-01-20 | 2026-02-02 | 2026-02-06 | CCS units needed for cutover 1. Up to 100 visits fit the lead time; we need 58 |
| Last server, network or Halyard change in | 2026-01-29 |   |   |   |   |
| Retest visit starts | 2026-01-30 |   |   |   |   |
| Retest visit, day 2 (72-hour run starts 18:00) | 2026-02-02 |   |   |   |   |
| Retest visit ends | 2026-02-03 |   |   |   |   |
| 72-hour run ends, 18:00 | 2026-02-05 |   |   |   |   |
| Everything for cutover 1 in hand | 2026-02-05 |   |   |   |   |
| Decision, next business day | 2026-02-06 |   |   |   |   |
| Cutover 1: first Saturday after the decision | 2026-02-07 | January 31 does not hold |   |   |   |
| Cutover 2: planned date, or a week after cutover 1 if later | 2026-02-14 | February 14 holds |   |   |   |
| If cutover 1 slips a week: cutover 1 | 2026-02-14 |   |   |   |   |
| If cutover 1 slips a week: cutover 2 | 2026-02-21 | Before the lease ends |   |   |   |
| Latest retest start that still makes February 7 (72-hour run ends Friday 18:00) | 2026-02-02 | 1 | business days to spare |   |   |
| Why January 31 cannot be kept | Date |   |   |   |   |
| Retest after single-transaction mode ends | 2026-02-03 | After January 31 |   |   |   |
| Dealer visits to 27 CCS commercial fire accounts done | 2026-02-02 | After January 31 |   |   |   |
| If we waited for a second Greenville database (CR-03, 25 business days) | Date |   |   |   |   |
| Server in | 2026-02-23 |   |   |   |   |
| Retest ends | 2026-02-26 |   |   |   |   |
| Cutover 1, first Saturday | 2026-02-28 |   |   |   |   |
| Cutover 2 | 2026-03-07 | After the Wateree lease ends |   |   |   |

**Sheet: Settings**

| Settings to change, and what RT-0 reads back |   |   |   |   |
|---|---|---|---|---|
| Now = export of January 8, 2026. Everything not listed stays as exported. |   |   |   |   |
| Item | Where | Now | After | Why |
| CR-01 | gvl-fw1 and wit-fw1 | No tunnel. 10.60.0.0/24 routed by wg10 through Columbia | New WireGuard interface between 203.0.113.2 and 203.0.113.180, preshared key. gvl-fw1: 10.60.0.0/24 by the new tunnel. wit-fw1: 10.20.0.0/16 by the new tunnel, and removed from the Columbia peer | Greenville keeps its vote when Columbia is gone |
| CR-01 | gvl-fw1 and wit-fw1 firewall | Witness traffic allowed only on wg10 and wg60 | Allow 10.20.30.0/24 to 10.60.0.11 and back, TCP 2379 and 2380, on the new tunnel. Input: the other end only, on the WireGuard port | etcd and Patroni use the new path |
| CR-01 | gvl-fw1 and wit-fw1 input rule 20 | SSH only from 10.10.10.0/24, through Columbia | Add 10.20.10.0/24 | Today nobody can manage the Greenville firewall once Columbia is down, except at its console |
| CR-02 | synchronous\_node\_count | 1 | 2 | Every commit confirmed by col-db2 and gvl-db1. Second copy is always in the other building |
| CR-02 | synchronous\_mode\_strict | true | false | Greenville can save signals on its own after Columbia is lost. Reverses the October 21 design decision |
| CR-02 | wal\_sender\_timeout / wal\_receiver\_timeout | 60s / 60s | 10s / 10s | Drops a lost Greenville in time for the 30 s limit of AR-05 |
| CR-02 | loop\_wait | 10 | 5 | Same. ttl 30 and retry\_timeout 10 stay |
| CR-02 | tags.failover\_priority (patroni.yml) | not set | col-db1 2, col-db2 2, gvl-db1 1 | If only col-db1 fails, col-db2 takes over and the primary stays next to the line processors |
| CR-12 | halyard.conf \[receiver\] ack, all app servers | receipt | commit | Communicator is told "received" only when the signal is saved in both buildings |
| CR-11 | gvlhv1 | col-dc1 is the only directory, DNS and license host | New gvl-dc1 at 10.20.10.5: directory, DNS, certificate from the CCS authority. Seats use it for DNS. Add to /etc/hosts on all hosts | Sign-in works without Columbia |
| CR-11 | col-fw1 and gvl-fw1, by O. Day | Rule 60 allows 53, 88, 389, 636, 27011 one way | Allow gvl-dc1 and col-dc1 to replicate both ways on wg10 (also 135, 445, 464, 3268 and the RPC range). On gvl-fw1 allow 10.20.40.0/24 and 10.20.50.0/24 to gvl-dc1 on 53, 88, 389, 636 | Present rules would block the new server |
| CR-12 | halyard.conf \[identity\] url, gvl-app1 | ldaps://col-dc1.ccs.internal:636 | ldaps://gvl-dc1.ccs.internal:636 ldaps://col-dc1.ccs.internal:636 | Tried in order (guide 7.1) |
| CR-12 | halyard.conf \[identity\] url, col-app1 and col-app2 | ldaps://col-dc1.ccs.internal:636 | ldaps://col-dc1.ccs.internal:636 ldaps://gvl-dc1.ccs.internal:636 | Same protection for the Columbia floor |
| CR-04 | halyard.conf \[processor\] txn\_mode | step | single | One wait for Greenville per signal instead of four |
| CR-05 | halyard.conf \[processor\] lines; prefix table | 12; L09 = 71, 72, 73 | 13; L09 = 71, L13 = 72, 73 | Splits the largest Wateree queue |

… (10 more sheets in the original file: RT-4 replay trace, Other points, AR-06 profiles, Queue A, Queue B, Queue C, Queue D, Scaled load, Raw CCS, Raw Wateree)
