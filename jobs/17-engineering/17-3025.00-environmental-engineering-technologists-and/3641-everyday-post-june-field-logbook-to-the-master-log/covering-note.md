June is posted to every tab from logbook p.47-64, the HMI files, the lab report and the PLC listing. The January to May entries are unchanged. On Equipment, the new RW-3 meter row sits under the old one, so the rows below it moved down by one.

| | June | Jan-Jun |
|---|---|---|
| Total extracted, gal | 845,283 | 4,830,086 |
| Effluent discharged, gal | 838,165 | 4,787,120 |
| GWETS uptime, % | 97.4 | 98.9 |
| SVE uptime, % | 93.7 | 97.4 |
| Dissolved GRO + DRO removed, lb | 44.8 | 290.3 |
| Vapor mass removed, lb | 213.2 | 1,406.8 |

- **HMI check:** Apart from Andrew's flipped reading, every reading falls between the HMI midnight totals. On the RW-3 meter swap day the HMI total was reset, so that day's RW-3 figures can't be checked this way.
- **SVE hours:** Clock hours less run hours match logged downtime within 0.02 hr.

The Corrections tab has five new lines:
- **C-26-06, open:** The last AS-1 door gasket on the shelf was used on 4 June and needs reordering.
- **C-26-07, open, for Kathleen before Linda's Friday totals:** The 15 June PID influent of 94.2 was read an hour after restart. I posted it as written, the same way as 6 April. It adds about 21 lb to June's vapor mass.
- **C-26-08, open:** The 20 June call-out page (p.58) is unsigned. Andrew is in Kenai until the 17th.
- **C-26-09, closed:** This is Andrew's flipped reading, RW-2 on 22 June. He wrote 7,864,207; I posted 7,846,207.
- **C-26-10, open, for Randy:** The logbook gives 60 s between P-102 drive reset tries, but the HMI has no setpoint event for it. I did not post it as a parameter change.

Also check these:
- **Short stop:** GWETS stopped for 5 minutes in the 27 June power dip. That is under the 10-minute limit, so it has no Downtime row of its own, only a mention on the SVE row.
- **Posting line:** The Cover shows P. Simpson, 7 July 2026. Change the date there and in the Logged column on Corrections if it was posted on another day. Checked by and Date checked are blank.

The file is `output/TF2_OM_Master_Log_2026-06.xlsx`.
