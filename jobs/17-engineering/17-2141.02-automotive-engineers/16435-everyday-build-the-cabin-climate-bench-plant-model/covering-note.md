Hi Heather,

The plant model is done and meets every limit in section 6. On the bench, six of the seven cases pass and **TC-04 fails**. I ran the controller, cases and limits exactly as you sent them.

**For Omar, TC-04 (low pack run into low-voltage disconnect, LVD):** `restarts_after_lvd` is 5, and the limit is 0.
- **First trip:** it is correct, at 62.8 min. The terminals had been under 12.25 V for 30 s, with the pack at 9 % SOC and drawing 60 A.
- **What goes wrong:** with the compressor off, the voltage jumps straight to 12.49 V and settles near 12.56 V. That is above the 12.50 V recovery level, so after 60 s the controller leaves LVD, although the pack is still nearly empty.
- **Result:** once the 180 s off time is up, it restarts and trips again about a minute later. It does this five times, roughly every 4 minutes, which is faster than the CT-9's limit of 10 starts an hour. It only stops when the pack is too low to climb back above 12.50 V.
- **What I tried, in a scratch copy:** a longer recovery time doesn't cure it, even at 30 minutes. A recovery level of 12.65 V stops the restarts in this case, but a different load could move that number. Holding LVD until the pack sees a charge looks safer.

**For Tiffany, before Thursday:** TC-07 (blocked condenser) passes, but it only checks current and LVD trips. The cab is still at 36 °C after two hours because the current limit holds the compressor near 3,800 rpm. I wouldn't present it as "keeps the cab cool".

**How close the model is (RMS error):**

| Signal | Error | Limit |
|---|---|---|
| Cabin air, run A (fitted) | 0.12 °C | 1.0 °C |
| Cabin air, run B (check only) | 0.26 °C | 1.0 °C |
| Controller voltage, both runs | 4 mV | 50 mV |
| Pack bench log, SOC 10 % and up / below 10 % | 1.4 / 2.3 mV | 30 / 80 mV |

- **Less certain areas:** TC-07 is hotter than anything in Raul's log, so the cab is extrapolated there. Below about 39 % SOC, the pack model rests on the bench log alone.
- **Left out of the scoring:** the nine minutes in run A when the TC2 lead was out.
- **For you to fill in:** the prepared, checked and date boxes on the record are blank.

Files are in output/:
- plant_model.py
- correlation_record.pdf
- bench_summary.csv
