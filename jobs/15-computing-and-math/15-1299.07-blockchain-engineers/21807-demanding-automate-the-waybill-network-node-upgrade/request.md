**CHG-2026-0611. Waybill network: move to Cordage 5.2.1 before Juniper**

Raised by: George King, Director of Network Operations
Assigned to: Network Engineering
Raised: Tuesday 9 June 2026
Due: Monday 15 June 2026, 12:00 Mountain

All 32 nodes of the Waybill network go to Cordage 5.2.1, ready for Juniper at block 8,736,000. Last time Austin did this by hand from a runbook, over nine nights. This time a controller does it.

Hand over four things.

1. `rollout.py`. Python 3, standard library only. It sits next to the `inputs` folder, reads the plan and drives the nodes through `nodectl` and nothing else. It meets section 9 of NCS-014. I will run it like this:
   `python3 rollout.py --plan plan.csv --state run.json --log out.log`
   Adding `--faults inputs/faults_drill.json` runs the drill. Running the same command again after a kill carries on from where it stopped. `--release BOOKING` lifts a hold.

2. `plan.csv`. One row per booking, in start order, with these columns: `booking, node, action, from_release, to_release, image_digest, start_utc, end_utc, start_local, end_local, depends_on, notes`. Steps that need no booking (votes, image pulls, config files, pool moves and so on) go in as rows of their own.

3. `rehearsal_clean.log` and `rehearsal_drill.log`. The whole plan, run from start to finish against the rehearsal build of `nodectl`, without faults and with them. In the drill, lift any hold yourself and let the log show when.

4. `change_record.docx`, three pages at most. I sign this, and Susan writes to the members from it, so it has to make sense to someone who has not seen the plan. It covers:
   - when Juniper arrives
   - the order of work, and why blocks keep coming throughout
   - the state of every member's nodes when Juniper arrives
   - what must be true for us to go through it
   - what we do if a node fails, before and after

If something cannot be done as the standard or the calendar asks, say what, show the figures and tell me what you are doing about it.

Fixed points:
- Nothing on the network is touched before 00:00 UTC on Wednesday 17 June.
- The sites have given the windows they are going to give.
- The Juniper block stays where it is.
- I will not sign a plan with "TBC" in it.

The fleet register, node facts, chain capture, genesis file, release notes and manifest, the standard, the April council minutes and the site replies are in `inputs`. Olivia took the facts and the capture on Friday 5 June, and nothing has been changed on the nodes since.

George
