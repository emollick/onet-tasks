The blend workbook is ready: one .xlsx, no macros, with a how-to tab for Tunde. I checked it in LibreOffice, not in Excel itself, so please open it once on a lab PC before Elizabeth relies on it.

**Can you trust the cloud point?** Yes, for lots like the ones you've already blended. All 48 usable hand blends come out within 1 °C of measured, with a typical miss of 0.5 and a worst of 0.94. They still do when each B100 lot is predicted without its own data. The textbook index gets 27 of 48 and runs 1 °C warm on average, as Marcus said. I left out HB-26-013, which is void.

**Highest biodiesel % for today's tanks, with the 1 °C cushion** (R-26-041 / R-26-044):

| B100 lot | Harbor 20 | Harbor Trial | Fleet 50 | Sierra Winter |
|---|---|---|---|---|
| B-26-118 used cooking oil (UCO) | 20 / 20 | 50 / 50 | 13 / 13 | **6** / 10 |
| B-26-121 corn oil | 20 / 20 | 50 / 50 | 13 / 13 | 10 / 10 |
| B-26-124 tallow/UCO | 20 / 20 | **42** / 50 | **12** / 13 | **5** / 10 |
| B-26-125 canola | 20 / 20 | 50 / 50 | 13 / 13 | 10 / 10 |
| B-26-127 tallow | 20 / 20 | **33** / **41** | **9** / 13 | **4** / 10 |

Cloud point stops the bold ones. The NOx rule stops Fleet 50 at 13%, so its 20% maximum can't be reached. Everything else stops at the product maximum.

**For Elizabeth's picks**
- **Blends to confirm first:** R-26-044 is colder than any R99 you've hand-blended, and B-26-127 with R-26-041 is also a wider cloud point gap than you've tested. The workbook marks these with a star.
- **Where that matters most:**
  - B-26-127 in Harbor Trial with either R99, in Fleet 50 with either R99, and in Sierra Winter with R-26-041.
  - B-26-124 at 50% in Harbor Trial with R-26-044.
- **Why to check them:** the nearest past case, UCO with the winter-grade R-25-031, measured 0.3 to 0.9 °C warmer than predicted.
- **Near misses:** two blends fail the cushioned limit by about 0.02 °C or less, so they're worth a bottle. They are 7% B-26-118 in Sierra Winter and 43% B-26-124 in Harbor Trial, both with R-26-041.

**How it behaves**
- You type biodiesel % and ULSD %, and R99 fills the balance.
- A sulfur result of "<1.0" counts as 1.0, so predicted sulfur reads slightly high.
- New lots go at the bottom of the Lots tab and appear in the drop-downs. To see one on the Max biodiesel tab, pick it there.
- A lot with a missing result is flagged, not guessed.
- Btu/gal is calculated from the lot results. The old hand blends never measured it, so I couldn't check it.
- Limits are PS-014 Rev 7, winter. Type in the new ones when the next revision comes out.

Files are in output/:
- PS-014_blend_calculator.xlsx
