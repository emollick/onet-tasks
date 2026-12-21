Rachel,

GS-220 passes and GS-225 fails. The workbook, the two plots and the script are done.

| Candidate minus GS-110 | Difference | Upper 95% bound | Limit | Result |
|---|---|---|---|---|
| GS-220 irreversible decay (µV/h) | 0.89 | 2.08 | 5.0 | Pass |
| GS-220 HFR growth (mΩ·cm² per 1,000 h) | 0.61 | 1.15 | 4.0 | Pass |
| GS-225 irreversible decay (µV/h) | 4.67 | 5.86 | 5.0 | **Fail** |
| GS-225 HFR growth (mΩ·cm² per 1,000 h) | 3.02 | 3.55 | 4.0 | Pass |

For Dennis's two questions:

| Coating | Load hours to 10% loss (95% range) | Share of loss from resistance growth | Share from everything else |
|---|---|---|---|
| GS-110 | 4,905 (4,563 to 5,304) | 30% | 70% |
| GS-220 | 4,613 (4,309 to 4,963) | 32% | 68% |
| GS-225 | 3,651 (3,458 to 3,867) | 39% | 61% |

**Before Thursday**
- **The GS-220 pass depends on one cell.** SS-42 cell 9 is a GS-220 cell, and its hydrogen crossover went over the limit at 800 h. TP-0187 treats that as a membrane failure, so I used its data only through 700 h. With its data kept to 1,000 h, GS-220 would fail at 5.86 against 5.0. It was the only test cell to fail this way, and its MEA is tagged for teardown. I'd want the teardown to rule out the coating as the cause before we offer GS-220.
- **GS-225 may be questioned.** Its measured difference, 4.67, is under the limit, but the protocol judges the upper bound. It also clearly decays faster than GS-110. The verdict holds with any one cell or any one stack left out.
- **The hours to 10% are probably optimistic.** They extend a 1,000 h test about 4 to 5 times. Decay was faster in the second half of the test on all three stacks. If that curve continued, the hours would be roughly 2,900 to 3,300. The figures also assume a voltage recovery about every 100 h.
- **There is only one coating lot per coating**, so lot-to-lot variation isn't covered.

**One protocol reading to confirm:** section 6 drops readings from the first 6 h after "a restart". I applied that after recoveries as well as after stops, because voltage reads high after both. It affects only in-run decay, which has no limit. The Checks sheet shows the result both ways.

To rerun the script, put the new stack files in the input folder. Then add any instrument fault from Randy's log to the list at the top of the script. A trial run with a made-up fourth stack worked.

Files are in output/:
- TP-0187_results.xlsx
- TP-0187_reference_voltage.png
- TP-0187_difference_vs_limit.png
- tp0187_analysis.py
