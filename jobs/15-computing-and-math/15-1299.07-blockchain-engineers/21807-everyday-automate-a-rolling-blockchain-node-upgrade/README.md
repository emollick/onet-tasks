# Automate a rolling blockchain node upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21807

> **O\*NET task:** Automate the deployment of software updates over geographically distributed network nodes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Ansible project and a node-by-node schedule that upgrade 19 blockchain nodes at seven sites, with health checks and automatic rollback. |
|:---|:---|
| Employer (invented) | Bancroft Cold Logistics, Inc., Worcester, MA |
| To hand over | Ansible project (zip) with operator README, and Excel rollout schedule |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 32) |
| Left for a person after the AI | **1 hour 45 minutes**, so 94.5% of a person's time is saved (three judges: 1 hour 40 minutes, 1 hour 45 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 1 hour 48 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-2026-08841**  
> Bancroft Cold Logistics, Inc. | Ledger Platform Operations, Worcester  
> **Opened:** Mon 10 Aug 2026 by Mary Hoffman  
> **Assigned to:** Blockchain Engineering  
> **Due:** Fri 14 Aug 2026, 12:00 ET  
> **Change record:** CHG0048812  
> **Subject:** Automated Besu upgrade, 24.7.0 to 25.9.0, TCL production
>
> The last client upgrade was done by hand from MOP-0147 and took three weeks. This one runs from AWX. Build the automation and the schedule for all 19 in-service nodes.
>
> **Hand over two files**
>
> 1. `tcl-besu-rollout.zip`: the Ansible project, ready to merge into tcl-ansible. It covers staging, upgrade, health gate, automatic rollback, single-node manual rollback and snapshot removal. Include the updated inventory, variables and templates, and a README of no more than two pages for Jorge Carlson's shift operators, with the exact command for each stage and wave.
> 2. `CHG0048812-schedule.xlsx`: one row per node in execution order. Show wave, node, role, site, slot start and end in UTC, slot start in site local time, and window close in UTC. Curtis Dubois attaches it to the change record for CAB on Mon 17 Aug.
>
> **Conditions**
>
> - ENG-STD-031 applies in full. Where RB-2026-19 and MOP-0147 differ, the bulletin governs.
> - The first usable window is Tue 18 Aug. The last node must be done in a window that opens on or before Wed 26 Aug. Thu 27 Aug is held in reserve; schedule nothing in it.
> - Site windows are in the node register.
> - Target version and change number are variables. I want to use the playbooks again for the next release.
> - You will not have access to the nodes. Jorge runs the project on the staging ring, with his own inventory, before CAB. Keep production node names in the inventory and schedule data, not in tasks.
>
> **Attached:** hosts.yml, group_vars_all.yml, config.toml.j2, besu.service.j2 (current repo files, path in each header), TCL_node_register.xlsx, MOP-0147, RB-2026-19, ENG-STD-031.
>
> Mary Hoffman  
> Manager, Ledger Platform Operations

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ENG-STD-031\_Automated\_Changes.pdf](inputs/ENG-STD-031_Automated_Changes.pdf) · PDF, 62 KB
- [MOP-0147\_Besu\_manual\_upgrade.docx](inputs/MOP-0147_Besu_manual_upgrade.docx) · Word document, 38 KB
- [RB-2026-19\_Besu\_25.9.0.pdf](inputs/RB-2026-19_Besu_25.9.0.pdf) · PDF, 62 KB
- [TCL\_node\_register.xlsx](inputs/TCL_node_register.xlsx) · Excel workbook, 10 KB
- [besu.service.j2](inputs/besu.service.j2) · J2 file, 1 KB
- [config.toml.j2](inputs/config.toml.j2) · J2 file, 1 KB
- [group\_vars\_all.yml](inputs/group_vars_all.yml) · YAML, 2 KB
- [hosts.yml](inputs/hosts.yml) · YAML, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0048812-schedule.xlsx](output/CHG0048812-schedule.xlsx) · Excel workbook, 8 KB
- [tcl-besu-rollout.zip](output/tcl-besu-rollout.zip) · ZIP archive, 89 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mary,
>
> Both files are ready: `tcl-besu-rollout.zip` for merging into tcl-ansible, and `CHG0048812-schedule.xlsx` for Curtis. The schedule puts all 19 nodes in 11 waves. The first slot is Tue 18 Aug at 22:00 in Worcester and the last is Wed 26 Aug at 23:00 in Joliet. It meets every ENG-STD-031 ordering rule.
>
> **Testing:** I ran the project on ansible-core 2.16 against a simulated 19-node network.
> - All 11 waves completed in order.
> - I also tested about 20 failure cases, including bad config, failed snapshot, lost connection, killed job and too few validators. Automatic or manual rollback recovered every stopped node.
> - The simulation used stand-ins for Besu, LVM, systemd and HAProxy. Jorge's staging run will be the first on the real ones and should include a rollback. `-e rollout_drill=true` forces one.
>
> **Tell CAB**
> - **There is little slack.** The second 24-hour soak runs into Saturday, so 17 nodes fall between Mon 24 and Wed 26 Aug.
>     - If wave 1 or 2 fails, the retry needs the Thu 27 Aug reserve.
>     - Rotterdam and Joliet have no window on 27 Aug. If one of their validators fails, the work runs to Mon 31 Aug (Rotterdam) or Tue 1 Sep (Joliet). Internal support for 24.7.0 ends on 31 Aug.
> - **The last slot shows as Thu 27 Aug 04:00 in UTC.** It is still the Wednesday window in Joliet. The workbook's Notes sheet explains this.
>
> **Changes to your existing files**
> - **Stockton:** its data path and volume group were set in `hosts.yml`, where `group_vars/all.yml` overrides them. The job would have used the wrong volume there. I moved them to `group_vars/site_stk.yml`.
> - **Java:** version 21 is now the default for every node, so I removed the separate Gdansk and Brisbane settings.
>
> **Before wave 1**
> - AWX needs one job template per playbook, with concurrent jobs off.
> - Until wave 11 is done, nobody should run another playbook that applies the `besu_node` role to production. The inventory already describes 25.9.0.
>
> After any failure, later waves refuse to start until that node passes. If you move a node, change its entry in `ledger_nodes.yml` as well as in the change record, because the job enforces that file. The zip also holds a two-page PDF of the README for printing.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 45 minutes | 3 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The schedule respects every window, waiting period and spacing rule. The automation covers staging, upgrade, health checks, rollback and clean-up. The one confirmed slip is a wording point in the guide, and following it still works.
- **Nothing** (counts). The schedule keeps to every site window, waiting period and spacing rule. The automation covers staging, checks, upgrade, rollback and clean-up as asked. The one wrong remark about where settings go still leads to a working setup.
- **Nothing**. The schedule keeps every window, waiting period and order rule. The automation covers staging, upgrade, health checks, rollback and clean-up. The one confirmed slip is an overbroad line of advice that still leads to a working setup.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The README says settings for a single node written in hosts.yml are overridden by the general settings file. That is true only for site or group settings; a setting on one node wins. Following the advice still gives a working setup. *(fact or figure)*

The verdict: The schedule meets every window, soak and spacing rule, and in a simulated run the automation upgraded, rolled back and refused unsafe starts correctly. The only fault found is a harmless misstatement in the README about which settings file takes priority.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It restores failed nodes from a data snapshot as the bulletin requires, and catches the hidden Stockton storage setting that would have broken two nodes. | Automatic and manual rollback restore the data snapshot as the bulletin requires, and the job itself enforces windows, order, soaks and quorum. | The job enforces the approved schedule, soaks, quorum and pool checks itself, and rolls back from the snapshot as the bulletin requires. |
| What holds it back | The two-page operator guide is dense, and its remark about where single-node settings belong is slightly wrong, though harmless. | The two-page operator guide is dense, and it slightly misstates how single-node settings in the inventory file are treated. | The two-page operator README is dense, and one note about which inventory settings win is slightly wrong but harmless. |
| Why this grade | All 19 nodes are scheduled within the rules, and every requested job is built with strong safety checks and real recovery. It also fixes a trap in the supplied files that many engineers would miss. Only a harmless wording slip remains. | All 19 nodes fit the permitted windows and every requested job is there. It also fixes a hidden Stockton storage setting that would have broken the upgrade. The only confirmed slip is harmless; most professionals would miss something bigger. | All 19 nodes are scheduled within the rules. The automation covers every requested stage, avoids the old rollback that no longer works, and catches a hidden Stockton storage fault most engineers would miss. Only a trivial note is wrong. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The schedule is sound and the automation is thorough. But two gaps in the rollback, the safety net for live machines, can leave one switched off, and one of them breaks a rule the request said applies in full.
  - Make the upgrade job wait for a lost node to come back and then roll it back itself, as the company standard requires, and retest that case. (75 minutes)
  - Make the manual rollback check that the snapshot is still usable, and refuse before it stops a healthy node if it is not. (25 minutes)
- **1 hour 45 minutes** (counts). The schedule meets the rules and the automation is careful and nearly complete. But a long connection loss leaves a node down without the required automatic rollback, and a manual rollback can take down a healthy node.
  - Make the upgrade job wait for a lost node to reconnect and then roll it back itself, as the company standard requires, and test that case. (75 minutes)
  - Make the manual rollback check that the saved snapshot is still usable, and refuse before it stops a healthy node if it is not. (20 minutes)
  - Correct the operator guide and its PDF, which can describe a node left down by an earlier attempt as never stopped and still running. (10 minutes)
- **1 hour 50 minutes**. The schedule follows every rule and the automation is thorough. But a long connection loss leaves a server down without the required automatic recovery, the manual recovery can break a healthy server, and one guide entry misleads operators.
  - Make the upgrade job wait for a lost node to reconnect and then roll it back itself, as the company standard requires, and test that case. (75 minutes)
  - Make the manual rollback check that the snapshot is still usable, not just present, and refuse before it stops a healthy node. (25 minutes)
  - Correct the operator guide, including its PDF copy, where it says a failed record with no stop time means the node was never stopped. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the connection to a node is lost for more than about three minutes after Besu is stopped, the job ends with no rollback and the node stays down. The company standard requires automatic rollback; here an operator must launch it by hand. *(does not work)*
2. The manual rollback checks that the snapshot exists, not that it is still usable. If it has filled up, the job stops a healthy node, unmounts its data and then fails, leaving it down. It should refuse before stopping anything. *(does not work)*
3. The operator guide says a failed record with no stop time means the node was never stopped. Relaunching a wave on a node left down by an earlier attempt produces exactly that record, so a stopped node is described as still running. *(fact or figure)*

Slips that would do no harm:

1. In a dry run, if a pre-check itself breaks, such as the load balancer query, the job still ends green and never says whether a real run would start. It should end as failed or say the checks were incomplete. *(does not work)*

The verdict: The schedule meets every rule, and the automation upgraded, skipped finished nodes and rolled back correctly in simulation. But a long connection loss after the stop leaves a node down without automatic rollback, and manual rollback can take down a healthy node if its snapshot is full.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | The schedule obeys every ordering and window rule, and the job itself enforces them, including catching the hidden Stockton wrong-volume setting. | It enforces nearly every company rule in code, catches the hidden Stockton storage fault, and delivers a correct schedule within a tight calendar. | The schedule meets every ordering rule, and the job itself enforces windows, soaks, quorum and order before it stops any node. |
| What holds it back | A long connection loss after Besu stops leaves the node down without automatic rollback, and one operator-guide row can misdescribe that node as running. | A lost connection of over three minutes after Besu stops leaves the node down until an operator launches the rollback. | If contact with a stopped node is lost for over about three minutes, nothing rolls back automatically and an operator must step in. |
| Why this grade | Everything requested is here, the schedule is correct, and traps most engineers would miss were caught. The remaining faults arise only in unusual failures, mostly have a manual way out, and can be fixed before production. | The schedule is right, the automation is complete and simulated, and the operator guide is usable. The confirmed faults arise only in uncommon failures and are quick to fix. Most engineers would leave more serious gaps. | The schedule is right and the automation is complete. It catches traps many engineers would miss, such as Stockton's wrong storage volume. The rollback gaps are real but occur in rare cases, and the guide mostly covers them. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message tells CAB that the second soak runs into Saturday, so 17 nodes must fall on 24 to 26 Aug. That comes from choosing Worcester on Thu 20 Aug for the second node, not from the rules. Joliet also has two validators and a Wednesday window, so the second node could run on Wed 19 Aug. The soak would then end in time to use Thursday's windows, and a failed second node could be retried at Worcester on Thu 20 Aug without touching the reserve. CAB is being told the tight finish is unavoidable.
  - Dropped: The Worcester choice meets every rule, and the message describes that schedule accurately. It never says the tight finish is unavoidable. Joliet is an alternative.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 19 slots from the node register: local/UTC conversion, window open/close, 45+30 min fit, both 24 h soaks, no overlaps, validator and bootnode spacing. All correct; the workbook, ledger\_nodes.yml and the README table agree.
- Diffed inventory, all.yml and both templates against inputs: version, SHA-256, Java 21, host-allowlist, tx-pool-no-local-priority, rpc-gas-cap=0 on RPC nodes only, and the Stockton override move are correct.
- Ran the project on ansible-core 2.16.14 against a simulated 19-node network (stubbed systemd, LVM, HAProxy, Alertmanager and JSON-RPC, shortened timers). Staging and all 11 waves completed in schedule order.
- Re-ran a finished wave: changed=0 and no Besu restart.
- Forced a health-gate failure: automatic rollback ran in the bulletin's order, the node was healthy on 24.7.0, the job ended red and the next wave refused to start.
- Manual rollback of an upgraded RPC node worked and it returned to its pool. Snapshot removal before 48 h was refused.
- Dropped the SSH connection for one task just after Besu stopped: no automatic rollback, validator left down.
- Relaunched the wave on that down validator: the evidence file was rewritten with stop\_time\_utc null, which the README reads as 'never stopped'.
- Made lvconvert --merge fail during a manual rollback of a healthy upgraded node: node left stopped and unmounted.
- Ran --check with the load balancer query failing: job ended green (rc=0).
- README PDF is two pages and matches the markdown. No production node names in the tasks.

Inspector 2:

- Recomputed all 19 schedule rows: local/UTC conversion, slot length, window close and 75-minute fit are all correct; the tightest is rpc-rtm-01 with 15 min spare
- Checked ordering rules 2.1 to 2.6, the two soaks, the bootnode gap (32 h), two-validator sites, the 27 Aug reserve and the last-window rule: all met
- Compared workbook, ledger\_nodes.yml and README wave table and snapshot-removal dates: consistent and correct
- Checked version, SHA-256, mirror path, Java 21, host-allowlist, tx-pool-no-local-priority and rpc-gas-cap=0 (RPC nodes only) against RB-2026-19: correct
- Checked the Stockton variable precedence claim and fix: correct
- Ran the project on ansible-core 2.16.20 against a simulated 19-node network: staging and waves 1 to 7 completed; I did not run waves 8 to 11 to completion
- Re-ran a finished wave: no change and no Besu restart; check mode changed nothing for stage, upgrade, rollback and snapshot removal
- Failure cases (drill, new version will not start, failed snapshot, unstaged package, too few validators, job killed in the gate): correct refusal, automatic rollback or manual recovery each time
- Evidence files carry all the required fields, and later waves refuse after a failure
- Snapshot removal refused before 48 h and worked after it; manual rollback with the snapshot gone refused before touching the node
- Manual rollback with a full (invalidated) snapshot: stopped and unmounted a healthy node, then failed
- README PDF is two pages and readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope is 19 in-service nodes: 10 validators, 7 RPC nodes and 2 bootnodes. Retired val-hou-01 and planned rpc-gdn-01 in the register are excluded.
   - The work **agrees**
2. Validator check before stopping: with 10 validators, quorum is ceil(2\*10/3) = 7, so quorum plus one is 8 after the target is removed. At least 9 must have proposed within the last 20 blocks (two rotations) before one is stopped. The job computes this live from qbft\_getSignerMetrics by comparing lastProposedBlockNumber with the head block.
   - The work **agrees**
3. First node is rpc-wor-01 or rpc-wor-02 in the Tue 18 Aug Worcester window (02:00Z-06:00Z on 19 Aug), alone, then a 24 h soak. Second is a validator at WOR (Thu 20 Aug, from 02:00Z on 21 Aug) or JOL (Wed 19 Aug, at 04:00Z on 20 Aug), alone, then a 24 h soak. RTM cannot be second, because both Worcester validators would then fall in the Tue 25 Aug window. If JOL is second, one Worcester validator must start at exactly 04:45Z on 21 Aug.
   - The work **agrees**
4. Windows in UTC: WOR 02:00-06:00, SAV 02:00-05:00, JOL 04:00-08:00, STK 04:00-07:00, all on the UTC day after the listed local day; RTM and GDN 18:00-21:00, BNE 10:00-13:00, same UTC day. A 45 min slot plus 30 min rollback reserve puts the latest start 75 min before close: WOR 04:45Z, SAV 03:45Z, JOL 06:45Z, STK 05:45Z, RTM and GDN 19:45Z, BNE 11:45Z.
   - The work **agrees**
5. One valid schedule, checked by code against the sequencing and window rules (others are valid), slot starts in UTC: rpc-wor-01 19 Aug 02:00; val-wor-01 21 Aug 02:00; rpc-bne-01 24 Aug 10:00; val-rtm-01 24 Aug 18:00; boot-rtm-01 24 Aug 18:45; val-sav-01 25 Aug 02:00; rpc-stk-01 25 Aug 04:00; val-stk-01 25 Aug 04:45; val-bne-01 25 Aug 10:00; val-gdn-01 25 Aug 18:00; val-wor-02 26 Aug 02:00; rpc-wor-02 26 Aug 02:45; boot-wor-01 26 Aug 03:30; val-jol-01 26 Aug 04:15; val-rtm-02 26 Aug 18:00; rpc-rtm-01 26 Aug 18:45; rpc-sav-01 27 Aug 02:00; val-jol-02 27 Aug 04:00; rpc-jol-01 27 Aug 04:45. The last three are in windows that open Wed 26 Aug local time.
   - The work **differs, and the work is right**: Different order, but every slot fits its window and all sequencing rules; the answer itself allows other schedules.
6. Configuration changes: host-whitelist becomes host-allowlist, tx-pool-disable-locals becomes tx-pool-no-local-priority, and rpc-gas-cap=0 is set on RPC nodes only. JAVA\_HOME moves to Temurin 21; GDN and BNE already use it.
   - The work **agrees**
7. Rollback stops Besu, unmounts the data volume, merges the pre-upgrade snapshot with lvconvert --merge, remounts, restores config, unit file and symlink, reloads systemd, starts 24.7.0 and checks health. RB-2026-19 rules out symlink-only rollback and disabling version protection. The job then ends as failed and starts no further node. Stockton uses vg\_data and /data/besu.
   - The work **agrees**
8. Package SHA-256 e3160103fc1e4cc3ae775322fe9b6029cfde7cf102993f2c176d502516a09662 is verified on the node, from its site mirror, before any stop. A rerun on a completed node makes no change and no restart. Snapshot removal is a separate job that enforces 48 hours minimum and 7 days maximum after the gate pass.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
