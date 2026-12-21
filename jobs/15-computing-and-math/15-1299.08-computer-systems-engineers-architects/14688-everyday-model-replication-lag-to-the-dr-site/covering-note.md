Isabella,

The Hillsboro replication model is ready: one workbook, live formulas. The front sheet has Austin's table, his two answers and the lag charts, split by priority for each run.

**Run 1 against the December log**
- All 31 days line up. The largest daily gaps are 0.5 min for priority 1, 2.1 min for priority 2 and 4.0 GB for the journal.
- The peak time matches on every day the log shows a minute or more of lag.
- The pass limits (1 min, 5 min, 5 GB) are mine, so change them if you want it tighter.

| Run | P1 worst lag (target 15 min) | P2 worst lag (target 240 min) | Hours over, P1 / P2 | Peak journal | Time to clear |
|---|---|---|---|---|---|
| 1 | 10.1 min, 31 Dec 18:15 | 138.4 min, 11 Dec 04:30 | 0 / 0 | 270 GB, 15% | – |
| 2 | 10.1 min, 31 Dec 18:15 | 120.0 min, 31 Dec 19:00 | 0 / 0 | 128 GB, 7% | – |
| 3 | 213.8 min, 22 Dec 03:00 | 1,163.3 min, 22 Dec 21:45 | 6.5 / 40.75 | 634 GB, 35% | 2 h 00 |
| 4 | 213.8 min, 22 Dec 03:00 | 1,166.3 min, 22 Dec 22:00 | 6.5 / 46.75 | 649 GB, 36% | 4 h 45 |
| 5 | 720.0 min, 19 Dec 18:00 | 825.0 min, 19 Dec 19:45 | 13.5 / 11.25 | 787 GB, 44% | 3 h 45 |

**Austin's two answers**
1. **Rate step:** 500 Mbps, at $7,080 a month with no one-time charge. At 400 Mbps, priority 1 reaches 33.8 min.
2. **Journal fill:** 13 h 29 min, if both circuits drop at 08:30 on 31 December. The median December start gives 32.7 hours.

**Before he signs on 30 January:** 500 Mbps passes on Run 4's dates, but not on every date. If the primary is out on the evening of 2, 16 or 31 December, priority 1 lag goes past 60 minutes at 500 Mbps. 600 Mbps fails on the same evenings. Only 1,000 Mbps ($10,400 a month, $1,200 one-time) holds on every December date. The quote allows a later upgrade for a $750 change fee. I put one line on this under answer 1; the detail is on the Rate steps sheet.

**Assumptions**
- The three array samples missing on 9 December are filled with a straight line.
- Switching between circuits is instant.
- Compression stays at the December average at all hours.
- Gate camera volume is the December hourly average.

**Using the inputs sheet**
- Outage times must fall on a quarter hour.
- Run 1 keeps its own 200 Mbps backup rate, so changing the backup rate doesn't disturb the log comparison. Changing compression or the primary circuit does, and the front sheet flags any input that differs from what we received.

I checked the results, and a set of changed inputs, against a separate calculation, and they agree. I did this in LibreOffice, not Excel, so open it once in Excel before the meeting.

The file is `output/Hillsboro_replication_model.xlsx` (8 MB).
