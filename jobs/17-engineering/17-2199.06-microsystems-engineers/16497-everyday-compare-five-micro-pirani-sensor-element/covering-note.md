Keith,

I've finished the four-page comparison report (PDF) and the model (Excel workbook). **Send candidate B.** It is the only one of the five that meets all seven requirements.

**T7 check:** fitted to the SP-20 sweeps only, the model predicts all 56 T7 points to within 1.15%. TN-014 allows 5%.

**B's least margin:** cost is tightest, at $12.13 against $13.00 (6.7%). Heater power is the tightest technical margin, at 29.4 mW against 32 mW (8.1%).

| Rejected | What it misses |
|---|---|
| A | Lowest pressure: 1.13E-4 Torr against 1.0E-4 (13% over) |
| C | Ppk of vacuum conductance: 1.06 against 1.33 |
| D | Lowest pressure: 1.20E-4 Torr (20% over); Ppk at 760 Torr: 1.17 against 1.33 |
| E | Sensitivity: 0.103 against 0.12; heater power: 34.8 mW; cost: $13.41 |

A is the only one a small change would fix. Tethers drawn 185 µm long instead of 160 µm would just pass, with a 2% margin on lowest pressure.

**Process driver:** tether width drives the vacuum conductance, and the gap drives the conductance at 760 Torr. This holds for all five.

**Before Friday:**
- **PCM data:** I left out lot GM2541E, a nitride thickness split that Genesee marks as not production. B still passes everything with it included.
- **Quote:** GMF-Q-2618 is budgetary and expires on 9 November 2026, before the 2027 lots. I used its prices for all three years. Someone should ask Emma whether Genesee will hold them.
- **Tether length:** B's tethers are 220 µm, and the longest we have swept is 180 µm. Sweep the first B die in vacuum to confirm the low-pressure figures.

**For Virginia:** dimensions, constants, prices and limits are all on the Inputs sheet with units, and everything recalculates from there. The Results sheet keeps the issued values alongside, so any change shows against the report. Die size and gap module are limited to the options Genesee quoted.

Files are in output/:
- WR-7_comparison_report.pdf
- WR-7_compact_model.xlsx
