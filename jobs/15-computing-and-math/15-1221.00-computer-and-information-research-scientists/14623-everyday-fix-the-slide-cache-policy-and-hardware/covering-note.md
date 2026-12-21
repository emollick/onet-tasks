Dear Beverly, Miguel and Gloria,

I have finished the cache policy plugin and the technical report. **I recommend installing the new policy and buying option B: four more 1.92 TB drives for each node, $8,680 for both nodes.** This meets all four targets and costs $22,360 less than option C. The quote expires on 13 November.

| Target | Today | Recommended |
|---|---|---|
| T1: sign-out opens from cache (at least 95%) | 55.2% | 98.0% |
| T2: worst weekday (at least 90%) | 17.1% | 97.1% |
| T3: batch reads from archive over two weeks (at most 20.60 TB) | 19.62 TB | 19.63 TB |
| T4: most worn drive at end of 2030 (at most 100% of rating) | 129% | 88% |

**Cause:** Batch reads fill the cache with archived slides, and the production policy makes room by dropping new scans nobody has opened yet. On Monday morning, 5 October, 98% of the replayed cache held slides brought in by batch.

**Other combinations:**
- **Production policy on option B:** it fails T1 and T2.
- **New policy on the present drives:** it reaches 87% and still wears the drives out before 2030.
- **Option C with the production policy:** it meets every target, but T1 by only 0.7 points.

**Before you decide:**
- **Growth:** option B holds until new-scan volume is about 42% above today's, or roughly 8% a year to 2030. I had no forecast. If you expect more growth than that, option C with the new policy is the better choice.
- **Warranty:** option B keeps the installed drives in use after their warranty ends in April 2028. A spare is $1,085 and is not in the price above.
- **Changeover:** I assumed the cache starts empty after a policy change or a rebuild. Do either on a Friday evening, and expect a slow Monday and Tuesday after the rebuild. Miguel, please confirm this assumption.
- **Start now:** the policy can go onto the present drives while the new ones are on order.

For Computational Pathology, archive reads are effectively unchanged. They should tell Miguel's team before using chunks larger than 128 slides.

All of this rests on one three-week trace, which I also used to design the policy. Please repeat the check on a new trace two full weeks after the drives go in. The policy's settings, how I chose them and the maintenance notes are in sections 4 and 8 of the report.

Files are in output/:
- caseq_policy.py
- slide_cache_report.pdf
