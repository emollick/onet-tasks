Yuki,

I've written PS-009 rev C (six pages, rev B's layout) and the Excel workbook behind it, with live formulas. The first page has five decisions for Christina and Keoni, each with a recommendation. They need to decide by Thursday, February 26, because Brodhead freezes the PLC program on the 27th.

**For Josiah, once approved:** line speed 440 ft/min, reply timer 250 ms.

**Keoni won't like 440.** He asked for 480.
- **Why 480 fails:** Josiah's 235 ms assumes a 24 in. tote. Laurel Summit's cold-chain shipper is 28 in. and can't be repacked, which cuts the time to reply at 480 to 194 ms. About ten times too many replies would miss that.
- **Why 440 works:** the peak night of 15,180 totes finishes at 01:02, against his 01:10 limit.
- **Tunnel 3:** moving it for $31,400 doesn't rescue 480, so I recommend against it.

**Switchback misses two of the seven limits today:**

| | Limit | Today |
|---|---|---|
| Divert replies inside 250 ms | 99.95% | 99.60% on January 5 |
| Recovery | 5 minutes | 9 to 22 minutes, by hand |

- **Divert replies:** the slow spells come from wave planning, not the 23:15 backup. SWB-1182 should fix them in eight working days, but nobody has scheduled it.
- **Recovery:** this needs automatic failover, which has no design or cost yet.

Handheld confirms, wave planning, order acknowledgment and availability meet their limits on today's figures. The May load hasn't been shown yet. The November load test doesn't count as proof; section 6 says why.

**Assumptions that matter most:**
- 90% of belt windows are filled, as Keoni says. At January 5's 89.1%, the spare time on a peak night drops from 8.0 to 5.6 minutes.
- SWB-1182 cures the delays. I inferred that from timing; the stage test by April 3 checks it.
- Nothing longer than 28 in. rides Line 2. At 250 ms, a longer carton could be hit by a pusher.

**Before it goes out:**
- "Written by" and the rev C "By" cell are blank for you to fill in.
- I marked the footer "Internal and Brodhead" because Josiah works from it. It quotes Laurel Summit's service levels, so check you're happy for him to see those.
- The workbook's Checks sheet lists where the files disagree. One for Tyrone and Pedro: the runbook's December 2 outage isn't in the night shift's stop log.

Files are in output/:
- PS-009_revC_Switchback_performance_standard.docx
- PS-009_revC_calculations.xlsx
