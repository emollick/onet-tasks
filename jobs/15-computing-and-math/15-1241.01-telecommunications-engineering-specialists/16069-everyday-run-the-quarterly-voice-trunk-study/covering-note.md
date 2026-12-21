Lars,

The Q3 trunk study is done, and the change list on the front sheet has ten lines. Line 6 needs an answer from Jerry before Jin orders on August 21.

| Action | Groups |
|---|---|
| **Add** | TG 101 (185 to 205), TG 103 (40 to 60), TG 104 (45 to 55), TG 105 (105 to 130), TG 202 (100 to 130) |
| **New** | TG 204 for the two DCs, 35 sessions |
| **Reduce** | TG 102 (60 to 45), TG 108 (50 to 40), TG 110 (60 to 25) |
| **Raise** | Omaha voice (EF) class, 25 to 30 Mbps |

Everything else stays as it is. Both SBC licenses hold, and so does the Fort Collins circuit.

**Timing**
- **Most urgent:** TG 103 and TG 105 are short today. TG 105 is still blocking 4.5% of busy-hour calls since the July increase.
- **Omaha EF:** this has to be in before the Cimarron stores join on September 21, not just before the DCs move on October 5.

**Question for Jerry**
- Will holiday delivery calls also raise callbacks on TG 108? His 10% covers only TG 101. If callbacks grow more than about 6%, TG 108 should stay at 50 and line 6 comes off. If he hasn't answered by the 21st, I'd leave the line off, and the sheet says so.

**For Rebecca**
- **Omaha is nearly full:** 30 Mbps is the most VTS-07 allows on that circuit. After this order only one more block of 5 sessions fits. Growth past that needs a bigger circuit or G.729.
- **TG 103 is up sharply:** its measured load is 43% above the Q2 design load, before the fall increase. Nothing in the files explains it.

**Before the DC move**
- **PRIs:** the three PRIs need their own disconnect order after the port. The inventory doesn't name their carrier.
- **911:** the files don't say how DC 911 calls will route afterward. Please have someone confirm that before October 5.

I left out the July 21 fiber cut hours, the July 30 robocall flood and the July 26 test calls. The sale weekend and hail day stayed in as real demand. The "in service by" dates are mine, set to the last working day before each change.

The working sheets use live formulas, so you can follow any size back to the hourly traffic.

The workbook is `output/Q3_2026_trunk_study.xlsx`.
