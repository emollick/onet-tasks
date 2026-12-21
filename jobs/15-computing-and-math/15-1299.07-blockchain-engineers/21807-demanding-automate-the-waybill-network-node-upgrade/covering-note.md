George, all four files are ready, but not everything can go the way you asked. Two of the 32 nodes cannot move before Juniper.

**Before you sign**

1. **Juniper arrives on Friday 26 June, not 30 June.** It cannot come before 15:06 UTC (09:06 in Salt Lake City), and I expect it at about 20:00 UTC. Susan's 1 June notice missed the change to 3-second blocks at block 8,640,000, so it needs correcting.
2. **Both Fletes nodes miss it.** Their only window opens 38.9 hours after the earliest Juniper time. They are shut down cleanly on Friday morning and moved on Sunday 28 June. Aisha needs the hours in writing. The other 30 nodes are done by 10:00 UTC on Thursday 25 June.
3. **Scioto Valley's validator was never voted out.** Until it is, no validator outside the Salt Lake City building can be taken out under rule 6.1. The vote is the first change made.
4. **There is no slack at Juniper.** All twelve other validators must be ready, and seven of them have no second booking before it. If one is missing, blocks still come, but losing the Salt Lake City building would stop them.
5. **val-phx-02 is short of disk.** It has 4.6 GB to spare, and I estimate its database grows by 6 GB before its booking. Sonoran must free about 20 GB by 22 June, or the controller will refuse to start that node.

**Signing accepts two departures from the standard**
- **Prairie Link validator:** it needs two bookings, and its first rollback copy cannot be kept until the change closes.
- **Late finishes:** a healthy node running up to 3 minutes late is kept, not backed out. If it then fails, the back-out could end up to 3 minutes after its booking.

**Rehearsals**
- Both runs ended with all 32 nodes on 5.2.1.
- In the drill, val-den-01 and rpc-phx-01 failed, were backed out, and went through on their reserve bookings. I lifted the hold at 09:35 UTC on 19 June.
- I also killed the controller about 490 times across eight runs, and no node job was repeated or lost.
- The rehearsal build does not model Juniper, voting thresholds or windows. I checked those against the plan separately.

**My assumptions**
- The windows agreed by 8 June count as the five days' notice.
- Booking lengths use the 5 June sizes, so Olivia should read them again on 16 June.
- The live `nodectl` waits in real time on `advance`. Please have that confirmed before 17 June.

In a rehearsal the controller stops at a hold. Live, it keeps running, and you give `--release` from a second terminal.

Files are in output/:
- rollout.py
- plan.csv
- rehearsal_clean.log
- rehearsal_drill.log
- change_record.docx
