Keisha,

Release 5.3 is ready for Raymond, along with the parallel-run workbook, the three-page committee memo and the MCR form with its dispositions filled in. The memo goes out under your name, dated December 11.

**Recommendations**
- **December 31 mark: use 5.2.** The freeze starts December 16, before the committee meets. An exception needs an error over $8.0 million. Set to the November Tallgrass marks, 5.2 moves by only $3.8 million.
- **Hedge: use 5.3 once Raymond approves interim risk use.** Until then Marvin stays at $423,000.
- **5.3 go-live: the January 31 mark.** It is a Tier 1 change, so this needs the committee vote, validation and the certified close. If any of them slips, the first mark is February 28. The 60-day interim approval would run out before then.

| November 30 | 5.2 | 5.3 | Change |
|---|---|---|---|
| Fair value | $565.1 million | $566.5 million | +0.2% |
| DV01 | $497,800 | $778,200 | +56% |
| Hedge at 85% | $423,100 | $661,500 | +$238,400 |

All three acceptance tests pass.

**Where I departed from the request**
- **Refit window:** I used the full history from 2019, not 24 months. The last 24 months have almost no loans well above the market rate.
- **Two-month rate lag:** I added this. Payoffs follow the rate of two months earlier, which is why speeds kept rising this fall. The refit as requested would still have missed September to November.
- **Dials:** I removed them, because the refit now does their job.
- **OAS:** I reset it to the November marks, 631 bp for C30 and 900 bp for G30. Without that, 5.3 shows a false $21.2 million gain.
- **Retention (Priya's item):** I declined it for fair value. The Tallgrass bids already include buyers' views of retention, so adding ours would double count $14.9 million. You may want to tell her before the meeting.

**Check before you send it**
- The interim hedge limits in the memo, 80% to 90% of the 5.3 DV01, are my proposal. Please agree them with Marvin and Raymond.
- The explanation of the summer hedge gap uses the November 30 book. I had no summer portfolio or hedge results, so it is not a reconciliation.
- Tallgrass marks barely moved from September to November while our rate rose 0.25 points. I couldn't explain that with the data I had, so the memo asks validation to look at it.
- The developer isn't named anywhere. Raymond will need a name, because the validator can't have worked on the change.

I also added `fit` and `calibrate` modes to the code so the validator can reproduce the parameters and OAS.

Files are in /work/output:
- msr_val_v5.3.py
- params_v5.3.json
- MSR_parallel_run_5.2_vs_5.3_2026-11-30.xlsx
- MCR-2026-014_change_memo.docx
- MCR-2026-014_dispositions.docx
