Martha,

LV09_results.xlsx and LV09_plots.pdf are ready for Janice, named and laid out as Attachment B asks. Every candidate has a row and a plot.

| Code | Stars | Which |
|---|---|---|
| PER | 17 | See the next table |
| VAR | 3 | LV09-1133 and LV09-2248 (slow red giants), LV09-2111 (flare star) |
| BLD | 1 | LV09-1450, which picks up light from LV09-1447 |
| NON | 6 | LV09-0205, -0471, -0948, -1718, -1754, -1949 |

| Kind of periodic star | Stars (LV09-) |
|---|---|
| Eclipsing binaries | 1005, 2345 |
| Contact binaries | 0576 (type uncertain), 0819, 1073 |
| RR Lyrae | 0598, 1447 |
| Delta Scuti | 0448 (two periods), 0953, 2320 |
| Spotted rotating stars | 0313, 0315, 0832, 0869, 1137, 1976 |
| Semiregular red giant | 1533 |

**What Janice should know when choosing targets**
- **Periods:** All 17 have a false-alarm probability below 0.0001. The binaries, RR Lyrae and Delta Scuti periods are precise. The spotted stars' periods are sound, but their spots change, so predicted phases will drift by January. LV09-1533's 37.1 d is an average over about three cycles.
- **Types:** They come from the light curves and Gaia data only. A colon marks the uncertain ones, including all six spotted stars.
- **LV09-0869:** It could instead be a binary at twice the listed period. Velocities would settle that.

**What to check before you send it**
- **LV09-0205:** I coded it NON because its only change is a 31 mmag drop exactly at the September camera break. The constant stars shifted by 5 mmag or less. Mary may want to check that star's flat-fielding.
- **Corrections I added:** The delivered photometry has no colour term, which gave LV09-0948 and LV09-1754 false one-day periods. I corrected for that, for small nightly zero-point shifts and for a moonlight effect on faint stars, all measured from the eight constant stars. LV07 and LV08 may need the same if they were reduced the same way.
- **Her students' script:** Where the `fap` column shows "<0.0001", the cell holds the number 0.0001, so it still reads as numeric. LV09-1133 and LV09-2248 also show a tiny `fap` but have no reliable period, so the script should select on `code`, not on `fap` alone.
