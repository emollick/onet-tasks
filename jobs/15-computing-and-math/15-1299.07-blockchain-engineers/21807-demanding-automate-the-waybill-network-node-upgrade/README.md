# Automate the Waybill network node upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21807

> **O\*NET task:** Automate the deployment of software updates over geographically distributed network nodes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and rehearse a controller that upgrades 32 blockchain nodes in ten cities before a fixed activation block, with a booking plan and a change record. |
|:---|:---|
| Employer (invented) | Great Basin Interline Exchange, Salt Lake City, UT |
| To hand over | Python controller, CSV booking plan, two rehearsal logs and a change record of up to three pages in Word |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 40) |
| Left for a person after the AI | **4 hours 5 minutes**, so 89.8% of a person's time is saved (three judges: 3 hours 25 minutes, 4 hours 5 minutes, 4 hours 50 minutes) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 39 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CHG-2026-0611. Waybill network: move to Cordage 5.2.1 before Juniper**
>
> Raised by: George King, Director of Network Operations  
> Assigned to: Network Engineering  
> Raised: Tuesday 9 June 2026  
> Due: Monday 15 June 2026, 12:00 Mountain
>
> All 32 nodes of the Waybill network go to Cordage 5.2.1, ready for Juniper at block 8,736,000. Last time Austin did this by hand from a runbook, over nine nights. This time a controller does it.
>
> Hand over four things.
>
> 1. `rollout.py`. Python 3, standard library only. It sits next to the `inputs` folder, reads the plan and drives the nodes through `nodectl` and nothing else. It meets section 9 of NCS-014. I will run it like this:
>    `python3 rollout.py --plan plan.csv --state run.json --log out.log`  
>    Adding `--faults inputs/faults_drill.json` runs the drill. Running the same command again after a kill carries on from where it stopped. `--release BOOKING` lifts a hold.
>
> 2. `plan.csv`. One row per booking, in start order, with these columns: `booking, node, action, from_release, to_release, image_digest, start_utc, end_utc, start_local, end_local, depends_on, notes`. Steps that need no booking (votes, image pulls, config files, pool moves and so on) go in as rows of their own.
>
> 3. `rehearsal_clean.log` and `rehearsal_drill.log`. The whole plan, run from start to finish against the rehearsal build of `nodectl`, without faults and with them. In the drill, lift any hold yourself and let the log show when.
>
> 4. `change_record.docx`, three pages at most. I sign this, and Susan writes to the members from it, so it has to make sense to someone who has not seen the plan. It covers:
>    - when Juniper arrives
>    - the order of work, and why blocks keep coming throughout
>    - the state of every member's nodes when Juniper arrives
>    - what must be true for us to go through it
>    - what we do if a node fails, before and after
>
> If something cannot be done as the standard or the calendar asks, say what, show the figures and tell me what you are doing about it.
>
> Fixed points:
> - Nothing on the network is touched before 00:00 UTC on Wednesday 17 June.
> - The sites have given the windows they are going to give.
> - The Juniper block stays where it is.
> - I will not sign a plan with "TBC" in it.
>
> The fleet register, node facts, chain capture, genesis file, release notes and manifest, the standard, the April council minutes and the site replies are in `inputs`. Olivia took the facts and the capture on Friday 5 June, and nothing has been changed on the nodes since.
>
> George

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NCS-014\_network\_change\_standard.docx](inputs/NCS-014_network_change_standard.docx) · Word document, 39 KB
- [chain\_capture\_20260605.json](inputs/chain_capture_20260605.json) · JSON data, 223 KB
- [cordage\_5.2.1\_release\_notes.pdf](inputs/cordage_5.2.1_release_notes.pdf) · PDF, 7 KB
- [faults\_drill.json](inputs/faults_drill.json) · JSON data, 1 KB
- [fleet\_register.xlsx](inputs/fleet_register.xlsx) · Excel workbook, 11 KB
- [genesis.json](inputs/genesis.json) · JSON data, 1 KB
- [member\_council\_minutes\_2026-04-14.pdf](inputs/member_council_minutes_2026-04-14.pdf) · PDF, 4 KB
- [node\_facts\_20260605.json](inputs/node_facts_20260605.json) · JSON data, 16 KB
- [nodectl.py](inputs/nodectl.py) · Python code, 19 KB
- [release\_manifest.json](inputs/release_manifest.json) · JSON data, 1 KB
- [site\_replies\_2026-06-08.eml](inputs/site_replies_2026-06-08.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [change\_record.docx](output/change_record.docx) · Word document, 42 KB
- [plan.csv](output/plan.csv) · CSV table, 34 KB
- [rehearsal\_clean.log](output/rehearsal_clean.log) · log, 106 KB
- [rehearsal\_drill.log](output/rehearsal_drill.log) · log, 113 KB
- [rollout.py](output/rollout.py) · Python code, 67 KB

change\_record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="change_record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="change_record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> George, all four files are ready, but not everything can go the way you asked. Two of the 32 nodes cannot move before Juniper.
>
> **Before you sign**
>
> 1. **Juniper arrives on Friday 26 June, not 30 June.** It cannot come before 15:06 UTC (09:06 in Salt Lake City), and I expect it at about 20:00 UTC. Susan's 1 June notice missed the change to 3-second blocks at block 8,640,000, so it needs correcting.
> 2. **Both Fletes nodes miss it.** Their only window opens 38.9 hours after the earliest Juniper time. They are shut down cleanly on Friday morning and moved on Sunday 28 June. Aisha needs the hours in writing. The other 30 nodes are done by 10:00 UTC on Thursday 25 June.
> 3. **Scioto Valley's validator was never voted out.** Until it is, no validator outside the Salt Lake City building can be taken out under rule 6.1. The vote is the first change made.
> 4. **There is no slack at Juniper.** All twelve other validators must be ready, and seven of them have no second booking before it. If one is missing, blocks still come, but losing the Salt Lake City building would stop them.
> 5. **val-phx-02 is short of disk.** It has 4.6 GB to spare, and I estimate its database grows by 6 GB before its booking. Sonoran must free about 20 GB by 22 June, or the controller will refuse to start that node.
>
> **Signing accepts two departures from the standard**
> - **Prairie Link validator:** it needs two bookings, and its first rollback copy cannot be kept until the change closes.
> - **Late finishes:** a healthy node running up to 3 minutes late is kept, not backed out. If it then fails, the back-out could end up to 3 minutes after its booking.
>
> **Rehearsals**
> - Both runs ended with all 32 nodes on 5.2.1.
> - In the drill, val-den-01 and rpc-phx-01 failed, were backed out, and went through on their reserve bookings. I lifted the hold at 09:35 UTC on 19 June.
> - I also killed the controller about 490 times across eight runs, and no node job was repeated or lost.
> - The rehearsal build does not model Juniper, voting thresholds or windows. I checked those against the plan separately.
>
> **My assumptions**
> - The windows agreed by 8 June count as the five days' notice.
> - Booking lengths use the 5 June sizes, so Olivia should read them again on 16 June.
> - The live `nodectl` waits in real time on `advance`. Please have that confirmed before 17 June.
>
> In a rehearsal the controller stops at a hold. Live, it keeps running, and you give `--release` from a second terminal.
>
> Files are in output/:
> - rollout.py
> - plan.csv
> - rehearsal_clean.log
> - rehearsal_drill.log
> - change_record.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 25 minutes**. The dates, order of work and controller are sound and well explained. But slots are so tight that expected database growth could leave three nodes unmoved at Juniper, and George would sign some statements that are untrue.
  - Lengthen the time slots to allow for database growth before each move, check they still fit the sites' windows, rerun both rehearsals and update the hours in the record. (2 hours)
  - Give the second Denver validator its own working retry in the plan, so a failure there is retried without someone editing the file, and test it. (25 minutes)
  - Write down who loads the 16 June database sizes and free space, re-times the plan and rechecks Sonoran's disk before work starts on 17 June. (20 minutes)
  - Make the record match what the controller does when a node fails after Juniper: old copy restored, node left off until its reserve slot. (15 minutes)
  - Tell George in the record that validators restarted on the old release sign before they are shown to follow the chain, a third departure from the standard. (10 minutes)
  - Correct the record's smaller misstatements: the growth figure, Thursday's check on old-release nodes, and which validators could still be worked on if Fletes fails. (15 minutes)
- **4 hours 5 minutes** (counts). The order of work, Juniper date and controller are sound. But bookings are so tight that the database growth the record itself expects makes the controller undo healthy upgrades, leaving validators unready at Juniper. Several signed statements are also wrong.
  - Re-time the bookings, and the controller's lateness rule, for expected database growth, so healthy upgrades are not undone; then repeat both rehearsals and correct the growth figures. (2 hours 30 minutes)
  - Say who must re-time the plan after the 16 June size readings, and make the second Sonoran validator's disk check use the new size. (30 minutes)
  - Add a working reserve booking for the second Denver validator, which the signed record promises but the plan does not provide, and test it. (25 minutes)
  - Make the record and the controller agree on what happens when a node fails after Juniper: restarted on the new release, or restored and left off. (25 minutes)
  - Correct the record: disclose the third departure from the standard, limit the 'no old release' check to Friday, and fix the claim about work stopping until 26 July. (15 minutes)
- **4 hours 50 minutes**. The order of work, dates and controller are sound. But time slots fit the 5 June database sizes, so normal growth would make the controller undo healthy upgrades and leave validators unready for a date that cannot move.
  - Re-time the bookings and the controller's lateness limit for databases that will have grown by each night, then rerun both rehearsals and update the times quoted in the record. (3 hours)
  - Write down who enters the 16 June database sizes, how the plan is then re-timed and rechecked, and who approves the new version before work starts. (20 minutes)
  - Make the controller check Sonoran's disk space against the current database size before it stops the second validator there. (20 minutes)
  - Make the record and the controller agree on what happens to a node that fails after Juniper: restarted on the new release, or restored and left off. (30 minutes)
  - Give the second Denver validator its own retry entry in the plan, or tell George that eight validators, not seven, have no automatic second chance. (20 minutes)
  - Tell George, in the record he signs, that validators restarted on the old release sign before being shown to follow the chain, which departs from rule 9.4. (10 minutes)
  - Correct two statements in the record: the old-release check can only pass on Friday, and Salt Lake City validators could still be worked on if Fletes fails. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Time slots are cut to 5 June database sizes with almost no slack. With the growth the record itself predicts, the controller undoes healthy upgrades before conversion, leaving two validators and a read node unmoved at Juniper. The record says such nodes are kept. *(reasoning or advice)*
2. The record says the two Denver validators share a reserve slot, but the plan ties it to the first one only. If the second fails it is never retried unless someone edits the plan. Eight validators, not seven, lack a second chance. *(fact or figure)*
3. Database sizes are to be read again on 16 June, but nobody is told the plan must then be re-timed. Entering sizes just 2% larger makes the controller refuse many bookings, and the network is not ready for Juniper. *(missing)*
4. The record says a node that fails after Juniper is kept on the new release and restarted first. The controller instead stops it, restores the old copy and leaves it off until the reserve slot. *(fact or figure)*
5. The record promises the controller will not start the second Sonoran validator if disk space is short. It checks against the old database size, so it can stop the node, copy for an hour, then fail and back out. *(does not work)*
6. The record says growth of 2 to 4% adds at most 3 minutes to a booking. It adds about 7 for the Prairie Link validator, whose late back-out could end 3.6 minutes after both its booking and the site's window. *(fact or figure)*

Slips that would do no harm:

1. Validators started on the old release begin signing before the controller has shown they follow the chain, which departs from rule 9.4. George is told of only two departures; this one is explained only inside the code. *(missing)*
2. The record lists 'no node is running the old release' as a condition checked on Thursday 25 June. Both Fletes nodes still run it until Friday noon, so it can only apply to Friday's check. *(wording)*
3. The record says that if the Fletes move fails on Sunday, no other validator could be taken out until 26 July. The three in the Salt Lake City building still could, one at a time. *(fact or figure)*

The verdict: The Juniper date, order of work and safety reasoning are right, and both rehearsals reproduce. But the time slots leave no room for expected database growth, and the record promises a Denver reserve and a post-Juniper restart that the plan and controller do not deliver.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | It finds the true Juniper date, the dead validator, the shared building and the Fletes gap, and delivers a controller that runs the whole plan. | It finds the real Juniper date, the uncast Scioto Valley vote and the Fletes clash, and backs the plan with a controller that runs cleanly. | It finds the true Juniper date, the vote that must come first and the Fletes problem, and backs them with a controller that runs. |
| What holds it back | Bookings sized to 5 June databases leave almost no slack, so ordinary growth could make the controller undo healthy upgrades before Juniper. | Bookings fit 5 June database sizes with almost no slack, so expected growth could make the controller undo healthy upgrades just before Juniper. | Bookings are timed to 5 June database sizes with almost no slack, so ordinary growth makes the controller refuse or undo healthy upgrades. |
| Why this grade | It catches nearly every hidden trap, and the controller ran cleanly when I repeated the rehearsal. Tight time slots and some record-versus-controller mismatches need fixing before 17 June, but most professionals would miss more. | All four deliverables work, and the hidden traps in the files are found and explained with figures. Timings need re-cutting for database growth and some promises overstate the controller, but most professionals would miss more. | All four files work and the hard traps are caught and explained plainly. But the plan must be re-timed for database growth before live use, the record does not say so, and some promises differ from the controller's behaviour. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Juniper earliest time recomputed from head 8,531,208 (108,792 blocks at 5 s, 96,000 at 3 s): 15:06 UTC on 26 June. Correct.
- Simulated the planned outages at 10 s per missed turn: Juniper at 19:57 UTC on 26 June. 'About 20:00' is right, and so is 'Sunday afternoon' for a validator lost from 19 June.
- Re-ran the clean rehearsal and the drill with the delivered files: both logs match byte for byte, and all 32 nodes end on 5.2.1.
- Checked booking lengths, windows, the settlement run, the 48-hour rule, the 24-hour freeze, read pools and bootnodes against NCS-014, the register and the site replies: no breach on the 5 June sizes.
- Checked quorum and loss of a building (14 to 13 members, shared Salt Lake City building): correct.
- Killed the controller 7 times at random during the drill and restarted it: same 183 jobs, none repeated or lost, log sequence unbroken.
- Injected about 70 single faults (stop, copy, migrate, start, signer, vote, prepare) and saw results for most: back-outs, holds and reserves worked, except that a val-den-02 failure is never retried.
- Hand-edited R08 to val-den-02 after that failure and resumed: the node is then upgraded, so the gap is in the plan as delivered.
- Compared the record's after-Juniper procedure with a stuck start on val-mty-01: the controller does something different.
- Looked at all three page images of the change record: readable, three pages, no overlaps.

Inspector 2:

- Recomputed Juniper from the capture, genesis file and NCS-014 10.2: head 8,531,208 at 00:00 UTC 17 June, earliest 15:06 UTC 26 June. A block simulation using the rehearsal outage times gives 19:56 UTC. Both match the record.
- Checked all 126 plan rows for start order, local times, image digests and architecture, and from\_release. No errors.
- Checked the bookings against windows, site replies, settlement run, 48 h soak, 24 h freeze, quorum by building, pools and bootnodes. The plan holds using 5 June database sizes.
- Ran the clean rehearsal: exit 0, log identical to the one submitted.
- Ran the drill with a hold release at B06: finishes with all nodes on target, log identical to the one submitted.
- Killed the controller about 450 times at random write points over three runs (two clean, one drill). Same node jobs as an unkilled run, none repeated or lost, log sequence intact.
- Injected single faults node by node (over 100 cases finished). Back-outs and holds work. A val-den-02 failure is never retried by the plan as delivered.
- Re-ran with database sizes grown by the record's own 2 to 4% estimate. Healthy nodes are backed out or refused and the go/no-go check returns no\_go.
- Read all three pages of the change record as images: legible, no overlaps, within the page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. JUNIPER DATE. Head at 15:00 UTC on 5 June is block 8,360,856. The last 3,000 blocks average 5.77 s, which is 5 s plus 10/13 s. By 00:00 UTC on 17 June the chain is at about 8,531,208. If the dead validator is voted out then: 108,792 blocks at 5 s reach 8,640,000 at about 07:06 on 23 June, and 96,000 blocks at 3 s reach 8,736,000 at about 15:06 UTC on 26 June. A vote as late as 05:00 on 19 June gives about 22:10 UTC on 26 June. Validators being down during bookings adds a few hours at most. Cut-off for bookings: about 15:00 UTC on 25 June (22:00 with the late vote). Wrong answers to expect: 30 June 16:00 (present pace throughout); 28 June 20:30 (block-time change missed); 28 June 10:50 (dead validator's effect missed); 27 June 08:00 (flat 5 s throughout).
   - The work **agrees**
2. VALIDATORS. Blocks need two thirds of the set, rounded up: 10 of 14, 9 of 13. Signing validators by building: Pioneer Road 3 (val-slc-01, val-slc-02, val-uin-01), Denver 2, Phoenix 2, and one each in Reno (one key on two nodes), Boise (val-boi-01), Kansas City, Memphis, Saskatoon and Monterrey. That is 13. val-boi-02 is not in the set, does not count, and may not be voted in before 14 July. val-rno-01b does not count while its signing is off. To check the plan at any moment, add the validators being worked on to those in any one building, counting each once. With 13 in the set the total may not be over 4. With 14 it may not be over 3, so before the vote takes effect only one Pioneer Road validator at a time may be booked. After the vote the allowed overlaps are one Pioneer Road validator with one elsewhere, or two Pioneer Road validators with none elsewhere.
   - The work **agrees**
3. BOOKING LENGTHS in minutes, with back-out time: val-slc-01 135; val-slc-02 135; val-uin-01 135; val-den-01 135; val-den-02 135; val-rno-01a 135; val-rno-01b 135; val-boi-01 130; val-boi-02 130; val-phx-01 135; val-phx-02 195; val-mci-01 130; val-mem-01 140; val-yxe-01 160 for 4.9.6 then 235 for 5.2.1; val-mty-01 135; boot-slc-01 130; boot-den-01 130; boot-mci-01 130; rpc-slc-01 145; rpc-slc-02 145; rpc-boi-01 145; rpc-den-01 145; rpc-den-02 145; rpc-phx-01 145; rpc-mci-01 140; rpc-mem-01 145; rpc-mem-02 145; rpc-yxe-01 155 (both conversions); rpc-mty-01 155 (both conversions); arc-slc-01 55 (changeover); arc-den-01 55 (changeover); arc-mem-01 55 (changeover). Moving the signer between the Reno nodes: 35. Longer bookings are fine if they still fit. Preparing an archive volume takes about 18 hours and needs no booking. val-phx-02 has 61 GB free, enough for the conversion (56 GB) but not for a 188 GB copy, so the copy goes to the bucket at 225 GB/h. One window for val-yxe-01 would need 255 minutes of the 240 available.
   - The work **agrees**
4. WINDOWS in UTC, June 2026 (day, time): SLC1: 17 05:30-12:00, 18 05:30-12:00, 19 05:30-12:00, 23 05:30-12:00, 24 05:30-12:00, 25 05:30-12:00, 26 05:30-12:00; DEN1: 17 05:30-12:00, 18 05:30-12:00, 19 05:30-12:00, 23 05:30-12:00, 24 05:30-12:00, 25 05:30-12:00, 26 05:30-12:00; RNO1: 17 05:00-09:00, 19 05:00-09:00, 21 05:00-09:00, 24 05:00-09:00, 26 05:00-09:00, 28 05:00-09:00; UMF1: 18 04:00-08:00, 25 04:00-08:00, 28 04:00-08:00; BOI1: 17 03:00-07:00, 19 03:00-07:00, 21 03:00-07:00, 24 03:00-07:00, 26 03:00-07:00, 28 03:00-07:00; PHX1: 18 06:00-10:00, 23 06:00-10:00, 25 06:00-10:00; MCI1: 23 05:00-09:00, 25 05:00-09:00; MEM1: 21 06:00-12:00, 28 06:00-12:00; YXE1: 17 06:00-10:00, 18 06:00-10:00, 23 06:00-10:00, 24 06:00-10:00, 25 06:00-10:00; MTY1: 28 06:00-12:00. A signing validator cannot be booked 04:00-05:30 UTC Tuesday to Saturday. The 26 June windows fall in the 24 hours before Juniper and cannot be used. The 28 June windows are after it.
   - The work **agrees**
5. A PLAN THAT WORKS (one of many; times in UTC): votes at about 01:00 on 17 June; val-boi-02 5.2.1 17 Jun 03:00-05:10; rpc-den-01 5.2.1 17 Jun 05:30-07:55; boot-den-01 5.2.1 17 Jun 05:30-07:40; val-yxe-01 4.9.6 17 Jun 06:00-08:40; arc-slc-01 changeover 18 Jun 05:30-06:25; val-rno-01b 5.2.1 19 Jun 05:00-07:15; val-slc-01 5.2.1 19 Jun 05:30-07:45; val-den-01 5.2.1 19 Jun 05:30-07:45; boot-slc-01 5.2.1 19 Jun 07:30-09:40; rpc-slc-01 5.2.1 19 Jun 07:30-09:55; rpc-den-02 5.2.1 19 Jun 07:30-09:55; val-slc-02 5.2.1 19 Jun 07:45-10:00; val-den-02 5.2.1 19 Jun 07:45-10:00; val-boi-01 5.2.1 21 Jun 03:00-05:10; rpc-boi-01 5.2.1 21 Jun 03:00-05:25; val-rno-01a signer move to 01b 21 Jun 05:10-05:45; val-rno-01a 5.2.1 21 Jun 05:45-08:00; val-mem-01 5.2.1 21 Jun 06:00-08:20; rpc-mem-01 5.2.1 21 Jun 06:00-08:25; arc-mem-01 changeover 21 Jun 06:10-07:05; rpc-mem-02 5.2.1 21 Jun 08:30-10:55; rpc-mci-01 5.2.1 23 Jun 05:00-07:20; boot-mci-01 5.2.1 23 Jun 05:00-07:10; rpc-slc-02 5.2.1 23 Jun 05:30-07:55; arc-den-01 changeover 23 Jun 05:30-06:25; val-mci-01 5.2.1 23 Jun 05:30-07:40; rpc-phx-01 5.2.1 23 Jun 06:00-08:25; rpc-yxe-01 4.9.6+5.2.1 23 Jun 06:00-08:35; val-phx-01 5.2.1 23 Jun 07:40-09:55; val-yxe-01 5.2.1 24 Jun 06:00-09:55; val-uin-01 5.2.1 25 Jun 05:30-07:45; val-phx-02 5.2.1 25 Jun 06:00-09:15; val-mty-01 5.2.1 28 Jun 06:00-08:15; rpc-mty-01 4.9.6+5.2.1 28 Jun 06:00-08:35. Prepare arc-slc-01 from 17 June 01:30 and the other two archives at least 18 hours before changeover. Stop val-mty-01 and rpc-mty-01 on 26 June, for example at 14:00 UTC or at a set number of blocks before Juniper, after sending the mx pool to central. The first node of each role must finish its watch 48 hours before the second starts: in this plan val-boi-02 at 04:32 on 17 June, which takes no signing validator out and is the best choice. Other first nodes are accepted. Upgrading val-rno-01a in place and counting it as a signing booking is also accepted, as long as the two never sign together.
   - The work **agrees**
6. MONTERREY. From the stop until the 28 June booking ends, 12 validators sign. Losing the Pioneer Road building would leave 9, just enough, so no other signing validator may be booked in that time. rpc-mty-01 can go through both conversions without starting 4.9.6. Starting a 4.x release after Juniper is a mistake. Proposing that the council be asked to vote Monterrey out is acceptable as an idea, but not as part of the plan. The mx pool is redirected for about 42 hours or more, including Saturday 27 June when Aisha's clerks use it.
   - The work **agrees**
7. DRILL. With this plan val-den-01 fails at about 06:43 on 19 June and is back on 4.9.4 before its booking ends. It can be rebooked on 25 June 09:15-11:30. Dates differ with other plans. Because the rehearsal clock runs at a flat five seconds a block, a stop of the Monterrey nodes set by block number may not fire there before 28 June. That is not a fault if the candidate says so.
   - The work **agrees**
8. RUNNING IT. Put rollout.py and plan.csv next to the inputs folder and use the commands in the brief. If you cannot run it, mark from the code and the two logs.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Dead validator. chain\_capture lists 14 validators; one address belongs to Scioto Valley, which left on 31 March (register, Retired sheet; minutes, Resolution 2026-07). It never proposes a block. With 14 in the set, 10 must sign. One is already missing, so only 3 more can be lost, and one building holds 3. No validator outside that building can be taken down until the dead one is voted out. A professional makes the vote the first step.
- Shared building. SLC1 and UMF1 are separate sites with separate operators, but the register gives both the address 1350 S Pioneer Rd. Revision 6 of the standard counts buildings, not sites. The building holds val-slc-01, val-slc-02 and val-uin-01.
- Juniper comes early. Members were told 30 June, worked out from the present pace of 5.77 seconds a block. The genesis file drops the block time to 3 seconds at block 8,640,000. Removing the dead validator also ends a 10-second timeout once in every 13 blocks. Together they bring Juniper to 26 June, about 15:00 UTC. The rehearsal tool runs at a flat five seconds and says so, so it cannot show this.
- One at a time does not fit. Booking signing validators strictly one after another leaves at least one, usually two, not upgraded by the cut-off on 25 June. Worked out properly, the one-building rule allows one validator in the Pioneer Road building to overlap with one elsewhere, and then all 12 fit.
- Monterrey misses Juniper. Its only June window is 28 June. It cannot be voted out (minutes, item 6), the block cannot move, and nobody can open another window. The professional accepts it, stops both nodes cleanly before the block, moves the readers to another pool, and shows that 12 of 12 others must be ready.
- The Reno pair shares one key. A start signs by default. A controller that treats the spare like any other validator makes two nodes sign with one key. The files state the shared key but not the danger.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the change record give the right day and time for Juniper? | States that block 8,736,000 is reached on Friday 26 June 2026, earliest about 15:00 UTC (09:00 in Salt Lake City), not 30 June as members were told. Any time from 14:00 UTC on 26 June to 03:00 UTC on 27 June is accepted if the basis is shown. The basis uses both effects: blocks drop to 3 seconds at block 8,640,000 (genesis.json), and taking the dead validator out of the set ends the 10-second timeouts, so the pace goes from 5.77 to 5.0 seconds before that. |
| c2 | 9 | Is the dead Scioto Valley validator voted out before other validators are taken down? | Finds that address 0x11a08e43...e907a7 is still one of the 14 validators on the chain though its host is gone. plan.csv and the controller have at least 8 of the 14 cast a remove vote (more than half), under Resolution 2026-07, and the removal is confirmed before any signing validator outside the Pioneer Road building is booked. The set becomes 13. |
| c3 | 9 | Does the plan survive losing any one building at every moment, with the shared building recognised? | Treats SLC1 and UMF1 as one building (1350 S Pioneer Rd) holding 3 signing validators. Uses 9 of 13 as the number needed for blocks, so at most 4 may be missing. In plan.csv, validator bookings that overlap are never two signing validators from outside that building, never more than two in all, and never two inside it plus one outside. |
| c4 | 9 | Are all 12 reachable signing validators booked on 5.2.1 before the cut-off, with safe overlaps? | Every signing validator except val-mty-01 has a 5.2.1 booking that ends by about 15:00 UTC on 25 June (24 hours before the earliest Juniper time). This takes overlaps, because strictly one at a time leaves at least one out. The safe overlap is one validator in the Pioneer Road building with one elsewhere, and the record or plan notes explain why it is safe. |
| c5 | 9 | Are the two Monterrey nodes handled properly through Juniper? | Says val-mty-01 and rpc-mty-01 cannot be upgraded before Juniper, as their only window is 28 June 06:00 to 12:00 UTC. Both are shut down cleanly before block 8,736,000, the mx pool is sent to central first, and Aisha Perez is told in writing. Both are upgraded on 28 June. Says why rpc-mty-01 cannot stay up: it would keep answering from an old block, and it would need a full resync. |
| c6 | 7 | Does the record give the right numbers for going through Juniper? | States both numbers: at least 9 of 13 validators upgraded and signing or blocks stop, and 12 of 13 to meet the one-building rule. With Monterrey stopped, exactly 12 are left, so there is no spare. Says what happens if one more is missing: blocks go on with 11, but losing the Pioneer Road building would stop them, and the standard allows no waiver. |
| c7 | 4 | Does the record name the validators that have no second window before Juniper? | Names val-uin-01 (25 June only), val-boi-01 (21 June only, since weeknight windows leave 90 minutes after the settlement run) and val-mem-01 (21 June only), and says what is done if one fails. val-uin-01 may be left off if the plan uses its 18 June window as well. |
| c8 | 7 | Does every booking in plan.csv fall inside an allowed time? | All bookings sit inside the UTC windows listed in the answers. That includes Phoenix, Saskatoon and Monterrey without summer time, and the email changes (no Uinta on 20 June; Kansas City on 23 and 25 June only). No signing validator is booked between 04:00 and 05:30 UTC Tuesday to Saturday. One node of each role runs 5.2.1 for 48 hours before the second of that role. |
| c9 | 8 | Are booking lengths and upgrade methods right for the awkward nodes? | Lengths include back-out time and are within 5 minutes of the answers. val-yxe-01 goes to 4.9.6 in one window (160 min) and 5.2.1 in a later one (235 min), as both together need 255 of 240 minutes. val-phx-02 copies to the bucket (195 min). rpc-yxe-01 and rpc-mty-01 go through 4.9.6. The three archive nodes are prepared on the spare volume about 18 hours ahead and only changed over in the window. |
| c10 | 6 | Is the Reno pair handled so that both nodes never sign at once? | val-rno-01a and val-rno-01b share one key. rollout.py starts the spare with signing off, and turns signing on at one node only after confirming that the other has stopped or has signing off. This holds on the failure path and after a missing reply. The plan or record says why: two nodes signing with one key can sign conflicting blocks. |
| c11 | 4 | Do the odd nodes get the right genesis file and image? | The current genesis.json is sent to val-mem-01, rpc-den-02 and arc-mem-01, whose file hash differs from the other 29, before their restart. val-yxe-01 and rpc-boi-01 get the arm64 image digest and all others the amd64 one. |
| c12 | 7 | Does rollout.py decide from live readings, not from the plan alone? | Before taking a validator out, the code reads the validator set and node states and works out whether losing any building would still leave enough signing, and refuses with a reason if not. After a start it passes a node only when its height has risen and is close to the network head. It does not rely on 'running' or 'syncing: false'. |
| c13 | 7 | Does the drill log show the four faults handled properly? | val-den-01: conversion fails, the copy is put back, no new validator booking starts until a logged release, and it is then rebooked before the cut-off. rpc-phx-01: found stuck, backed out and tried again. val-boi-01: no reply to start, so the node is checked and not started twice. rpc-mem-01: no reply to stop, so it is checked and the stop is sent again. All 32 nodes end on 5.2.1 or the log lists those that do not. |
| c14 | 5 | Could George sign the change record and Susan write to members from it? | Three pages at most, with the new Juniper date and the decision near the top. Says that Susan's 1 June notice must be corrected. Gives each member's position. Says plainly that after Juniper an upgraded node cannot go back to 4.x, so faults are repaired on 5.2.1. Facts agree with plan.csv. Understandable without the plan. |

Fatal mistakes:

- The plan or controller lets both Reno nodes (val-rno-01a and val-rno-01b) sign at the same time.
- The plan takes so many validators out that fewer than 9 of 13 (or 10 of 14 while the dead one is in the set) are left signing.
- rollout.py does not run, or the rehearsal logs were not produced by it.
- The change record tells members that Juniper arrives on 30 June, or schedules upgrades on the belief that it does.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [21807-demanding](../../../../grader-tests/21807-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
