Jessica,

Both Q1 files are done: the final weighted file and the processing record with all four sheets. After benchmarking, weighted workers equal Nathan's January control in every commodity group.

**Final counts**
- The sample of 398 closes at 226 usable, 83 eligible nonresponse, 68 unknown eligibility and 21 ineligible.
- Robert's file showed 233 forms returned. Four of those said they are out of farming, and five had no usable worker data.
- The two returns keyed March 9 (13701 and 16142) are in.
- Nine duplicate returns were dropped and two mis-keyed IDs were matched by name.

**Weighting**
- Three strata failed the manual's tests and were collapsed, giving classes TN-CD, CI-CD and GR-AB.
- Benchmark factors run from 0.96 to 1.08.
- Two operations, 10110 and 16452, reported far more workers than their frame class. They represent only themselves, at a weight of 1.0000.

**For Janet to look at**
1. **H-2A count on 12727.** The callback took 36 contractor workers off the field line but didn't say whether the 28 H-2A workers were among them. I left the 28. They carry about 81 of the 477 weighted H-2A workers in grapes, so be careful if Nathan tables H-2A by group.
2. **Three field lines imputed in full.** 10561, 13110 and 13307 failed the wage test and no correction in the manual fit. The largest is 10561, with 192 workers, where weekly wages went from $79,822 as reported to $137,962.
3. **$16.50 field wage on 15087.** It is under the state minimum, but the respondent confirmed it, so it stands as the manual requires.

**For Nathan:** on 10110 and 16452 the factor columns won't multiply out to `wt_final`, because the weight is set to 1. He should use `wt_final` as given.

The calls the manual doesn't cover are at the top of the edit log. Routine blank-to-zero fills are at the bottom, so Janet can skip those.

Files are in output/:
- KFWS_2026Q1_final.csv
- KFWS_2026Q1_processing_record.xlsx
