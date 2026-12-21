Stephanie,

The comparison report and the script are ready. **Under DS-07, the linear model (tt-linq-1.0) should replace the lookup table in release 26.1.** It is the only challenger that passes all three parts of the rule.

| | Lookup (today) | Linear | Boosted trees | Waymark |
|---|---|---|---|---|
| Mean pinball loss, minutes | 1.697 | **1.606** | 1.459 | 1.631 |
| P90 coverage | 95.3% | **90.2%** | 89.7% | 90.4% |
| Stretcher loss vs. lookup | – | **−3.0%** | +9.9% | +10.4% |
| DS-07 result | – | **Pass** | Fail | Fail |

**What Theresa and Harold are agreeing to**
- **Van time:** vans are held about 3.5 minutes less per trip, or about 6 van-hours a day. That is hold time released, not proven savings.
- **Pickups:** about 10 trips in 100 will run past their hold, up from about 5. Each one can make the next pickup late. Ten in 100 is the level DS-07 aims for; today's table is more cautious than that.
- **Arrival estimates:** these stay about the same, so we shouldn't promise riders an improvement.

**Questions you may get**
- **Why not boosted trees?** It is the most accurate overall, but about one stretcher trip in four would run past its hold, against one in 20 today. Version 1.1 groups stretcher with wheelchair, which is the likely cause. It is the one to fix next, and it will need a new holdout quarter.
- **Where is the linear model weakest?** Pickups between 4 and 6 PM: 21 trips in 100 run past the hold, against 17 today. DS-07 doesn't test time of day, so this doesn't change the result. Page 1 asks Harold to have schedulers watch that window.

**Trips used:** 8,220 of the 8,612. I dropped 308 that were not flagged OK and 84 more with no Waymark prediction.

**For Svetlana:** put Chidi's two CSV files and the registry file in one folder, then run `python ds07_trip_time_comparison.py --inputs <folder> --out <folder>`. It writes every result in the report to `report_numbers.txt` and redraws the chart. The seed is fixed at 20260112, and repeat runs gave identical output. The notes also suggest two additions to DS-07 for her to consider.

The report doesn't name a preparer, so add one if you want it.

Files are in output/:
- Trip-Time_Model_Comparison_Release_26.1.docx
- ds07_trip_time_comparison.py
