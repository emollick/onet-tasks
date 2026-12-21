Virginia, the volume routine, the charts for Harold's 8 tanks and the method note (3 pages) are done. The routine meets every limit in ENG-118 and passes both field checks:

| Check | Limit | Worst found |
|---|---|---|
| Yadkin chart | 1 gal | 0.5 gal; all 72 entries match once rounded |
| Harold's water fill | 0.5% of capacity | 0.19% (13 gal); 3.4 reads 71 to 359 gal low on the same readings |
| Volume accuracy, full range of tanks | 0.02% of capacity | 0.0016% |
| Gallons back to level | 0.01 in | 0.00014 in |
| sqrt and trig calls per volume | 300 | 197 |
| Volume evaluations per height | 15 | 15 |

**For Judith** (the full table is in section 2 of the note):

| Tank | Biggest change from 3.4 | At height |
|---|---|---|
| 2611-01 | 78 gal lower | 96 in |
| 2611-02 | 343 gal higher | 47 in |
| 2611-03A | 193 gal lower | 89 in |
| 2611-03B | 83 gal higher | 80 in |
| 2614-01 | 22 gal higher | 37 in |
| 2615-01 | 14 gal lower | 19 in |
| 2617-01 | 231 gal lower | 29 in |
| 2618-01 (Derita) | 354 gal higher | 63 in |

2611-02 also reads up to 122 gal lower near the top, so that site may call about both directions.

**Please act on this one: alarm and shutoff heights change too.** If the consoles still use the setpoints 3.4 worked out at setup, six of the eight tanks trip late. Derita's 95% shutoff would sit at 75.8 in, which is 96.6% of true capacity; the chart says 73.8 in. Harold should enter the new 90% and 95% heights along with the charts, starting with Derita and 2611-02.

**Derita:** re-keying the full volume alone won't fix it. The keyed 6,500 gal should be 6,717, but even with that corrected 3.4 would still read up to 194 gal low.

**Question for Ronald, before Friday:** is "Slope = fall / l" on D-0412 the sine of the pitch? I assumed so, because the drawing measures length along the shell. If he meant the tangent, it is a one-line change. It makes no practical difference on these eight tanks (0.04 gal at most), but on a very long, steep tank it would exceed the 0.02% limit. The note also has a table of test values for checking his C port.

The charts are only as good as the surveyed fall and probe position. An extra 1/8 in of fall moves 2611-02 by up to 12 gal, so any tank that settles or is re-shot needs a new chart.

Files are in /work/output:
- tankvol.py
- strapping_charts.xlsx
- VT-2_method_note.docx
