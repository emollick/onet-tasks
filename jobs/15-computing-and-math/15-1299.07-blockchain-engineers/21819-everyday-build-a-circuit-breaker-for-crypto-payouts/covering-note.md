Glenda, the breaker is built and wired into the payout worker, and everything is in `TP-214.zip`. **An honest busy day did trip it in November.** I left the limits alone.

All 58 tests pass. They cover Alan's six drill recordings and a pause that fails twice. In the stolen-key drill it trips on the $1 test payout, before the other $206,292.05 could leave.

It has not run against the real node, the text gateway or the real keys, because I had no network. Before it goes live, Alan should run it on his fork and do one real pause. The guardian wallet also needs some ETH for gas.

## November
**Mon Nov 23, 1:33 PM (rule 4):** Margaret's approvals went out back to back, and the $14,240.12 payout to F/V Ada Marie would have made $157,298.35 in 60 minutes. The trip would have stopped 7 payouts, $65,730.57, until 8:00 the next morning. All of them matched approvals. With no breaker, that hour really reached $174,248.60.

How close the other days came:

| Limit | Closest | Next |
|---|---|---|
| $150,000 in 60 minutes | Nov 10: $107,313 (72%) | Nov 9: $66,937 (45%), the rest 39% or less |
| $400,000 in 24 hours | Nov 24: $256,070 (64%) | Nov 23: $215,928 (54%) |

The other six lines in the CSV:
- **Nov 4:** a trip for our own operator key change. Nothing was stopped.
- **Nov 12:** a 24-minute hold while the node was down. Nothing was stopped.
- **Nov 6, 10, 13 and 17:** four payouts to new addresses were parked, $39,086.73 in all.

## Before you start it
- **The first start needs a reset with two names.** Otherwise, deleting a file would clear a trip.
- **Check the old worker's log for "timed out".** The old worker left those payouts marked approved, so the new one would send them again.
- **I had to change `vaultlib.py`.** Some failed sends were reported as "nothing went out" when they might have, which could pay a boat twice. The watcher also now catches up on blocks it missed while it was off.
- **I added one text that isn't in the rules.** If the breaker itself is down for 30 minutes, the worker texts the on-call list.

## Questions for the five of you
1. What should the 60-minute limit be for the opener? Anything under about $175,000 would have tripped on Nov 23. After each reset, only another $150,000 can go out before it trips again, so a big batch could need several resets in one day. An estimate of the busiest opener hour would settle it.
2. Who should hear about a payout that timed out? It now waits for a person, as agreed, but the rules don't include a text for it. For now it only shows in `breaker.py status`.
