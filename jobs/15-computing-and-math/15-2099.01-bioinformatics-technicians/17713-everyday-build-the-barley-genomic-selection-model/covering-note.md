Bonnie,

The script and the workbook are ready, and Tyler can pack from the "PYT list" sheet. All 60 trial slots are filled.

| Decision | Lines |
|---|---|
| PYT | 60 |
| Late | 13 |
| Short seed | 12 |
| Cross full | 3 |
| Hold | 89 |
| No genotype | 3 |

**How well it predicts**

This is the leave-one-cross-out check, with Peter's figures from last year beside this year's:

| Correlation | Yield | Protein | Heading |
|---|---|---|---|
| All lines together | 0.70 (was 0.54) | 0.87 (was 0.74) | 0.79 (was 0.76) |
| Average within a cross | 0.51 (was 0.40) | 0.63 (was 0.57) | 0.53 (was 0.46) |

- **Against Peter's model:** I ran the script on just the 2024 and 2025 harvests. It came within 0.01 of every one of his check figures.
- **Against the 2026 harvest:** Peter's predictions for the lines we trialled correlated 0.42 with yield, 0.78 with protein and 0.78 with heading.

**For Tyler**

- **Leaf to send again:** CGG25-047, CGG25-118 and CGG25-163 had too many missing marker calls to predict.
- **Tight seed:** CGG25-133 has exactly 630 g, so there is none to spare.
- **Right at the heading limit:** CGG25-054 is in the trial, but only just. Its predicted heading is 123.05, the same as the limit to two decimals.
- **First reserves:** if a line drops out, CGG25-094 is next, then CGG25-109. Neither would break the limit of 10 per cross.

**Choices the house rules leave open**

- **Weighting:** each line counts in the model according to how many plots it had, which matches Peter's results closely. Counting every line equally would change 11 of the 60.
- **Plot codes:** I left out yield and protein from the 55 plots coded goose damage, waterlogged, combine mix-up or not harvested. Their heading was kept, and lodged plots were used in full.
- **Lines without DNA:** four older trial lines have no marker data, so they helped adjust the field means but not train the model.

**Next June**

The script uses Python and free packages only. The file names, settings and running instructions are at the top. Tyler will need to list this year's candidate marker file as training data alongside the older one, and the instructions show how. I rehearsed that with a made-up fourth harvest and a new set of plates, and it ran cleanly.

I left the name and date off the top of the workbook. Peter signed his, so add yours if you'd like.

Files are in output/:
- gs_model.py
- GS2026_predictions.xlsx
