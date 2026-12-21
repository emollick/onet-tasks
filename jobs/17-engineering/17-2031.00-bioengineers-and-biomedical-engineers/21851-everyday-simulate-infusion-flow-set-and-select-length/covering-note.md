Heather,

**Release 24 in.** It is the only one of the five lengths that meets both DI-07 and DI-08. The flow model script and the results workbook are done, with the answer on the first sheet for Thursday.

The bench check passes. Mean error in 50 mL time is -0.6% (limit ±5%), and the worst of the 12 runs is 3.2% off (limit ±10%).

| Cut length | Peak flow, median / 99th percentile (mL/h) | 50 mL time, median / 95th percentile (min) | Meets DI-07 (need 99%) | Meets DI-08 (need 95%) |
|---|---|---|---|---|
| 16 in | 62.2 / 80.1 | 51.2 / 61.8 | 60.1% | 100.0% |
| 20 in | 53.0 / 68.5 | 60.1 / 72.7 | 95.5% | 100.0% |
| **24 in** | **46.2 / 59.9** | **69.0 / 83.6** | **99.8%** | **98.9%** |
| 28 in | 40.9 / 53.2 | 77.9 / 94.5 | 100.0% | 89.0% |
| 32 in | 36.7 / 47.9 | 86.7 / 105.5 | 100.0% | 62.2% |

**For Lori:** 24 in passes without spending on either springs or tubing. If money is spent, put it on tubing.
- **Tubing:** tube ID causes about 34% of the spread in peak flow, mostly lot to lot. Perfect tubing would cut the 99th percentile peak from 59.9 to 57.0 mL/h.
- **Springs:** they cause about 4%. Perfect springs would only get that peak to 59.5 mL/h.
- **Largest single driver:** drug temperature, at about 38%. Neither purchase changes it.

**Before Patrick orders on Friday:** incoming inspection accepts tubing lots with a mean ID from 0.0190 to 0.0210 in. The population passes, but a single lot at either end would not:
- A lot at 0.0210 in would meet DI-07 in only 96.8% of infusions.
- A lot at 0.0190 in would meet DI-08 in only 85%.
- Lots from 0.0194 to 0.0206 in meet both. All 12 accepted 2025 lots fall in that range, though the lowest and highest only just.

**Question for you:** should the order carry a lot-mean limit of ±0.0006 in? I'd ask the extruder. The fitted lot spread suggests it would turn away about 13% of future lots.

**Limits on the result**
- **Small samples:** we have only 12 tubing lots and 6 drug lots. Allowing for that, 24 in still met both requirements in 93% of reruns; no other length did better than 3%.
- **Single lots:** the pumps, syringes and needle sets each came from one lot or build, so lot-to-lot variation in those parts isn't in the data. 24 in still passes with spring force shifted ±2 N or needle resistance shifted ±10%.
- **Back pressure:** this is the advisor's estimate, not a measurement. If every site were at 110 mmHg, DI-08 would drop to 93%.
- **Bench coverage:** 24 in was not run on the bench. The runs were at 20 and 28 in, and the error was about the same at both.

I left out the two voided test runs, the 40-0240 tubing and rejected lot T25-0497. These and my assumptions are on the Fitted inputs sheet. I also added a Robustness sheet you didn't ask for, which backs up the lot and limits figures above.

Roger can rerun the script with the data files in the same folder; the seed is fixed, and my reruns gave identical numbers.

Files are in output/:
- FS-26D_flow_model.py
- FS-26D_flow_model_results.xlsx
