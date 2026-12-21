Darnell,

The winter residential results workbook and the five-page chart pack are done. The Design day tab has exactly the same layout as last season's, so Kimberly's load should work unchanged. The run follows LR-07 as written. As a check, I ran last season's coefficients through my design-day step and got last season's numbers back.

| | This season | Last season |
|---|---|---|
| Season peak | 4,588 MW, Jan 22, HE8, 13°F | 4,273 MW, Jan 21, HE7, 13°F |
| 1-in-2 design peak | 3,931 MW, HE8 | 3,745 MW, HE8 |
| 1-in-10 design peak | 4,934 MW, HE8 | 4,692 MW, HE8 |
| Base temperature | 60°F | 59°F |
| Pooled RMSE (kW per customer) | 0.083 | 0.080 |

**Before Thursday**

- **The 5% rise in design peaks is not firm growth.** Customer count explains about 1.5 points of it. The rest is higher use per customer. I estimate sampling error at roughly ±200 MW on the 1-in-2 peak and ±280 MW on the 1-in-10 (one standard error), about the size of the increase.
- **The 1-in-10 peak leans on two mornings, January 21 and 22.** The coldest hour this season was about 13°F, and the 1-in-10 day goes down to 8°F. Without those two days, the 1-in-10 peak would be about 4,750 MW.

**For Kimberly: use care with the off-peak hours**

The HE8 peaks are not affected by either of these. Both come from the strip-heat (AUX) rule, which needs 5 days below 32°F in an hour.

- **Late evening is probably low.** HE12, HE13, HE23 and HE24 had the AUX term last season but fell short of 5 days this time. On the night of January 20, actual load ran up to 423 MW above the model. Keeping the term would raise the 1-in-10 by about 360 MW in HE23 and 480 MW in HE24. It also explains part of the sharp drop after HE11 on chart 5.
- **HE1 may be high.** It has exactly 5 days, so the term stays in. The 1-in-10 value is 3,104 MW, up 26% from last season. With one fewer cold day it would be about 2,610 MW.

**Question for you and Kimberly**

- Should the AUX rule stand for this forecast? I applied it as written. If you change it, only the off-peak hours move.

**Data notes**

- All 140 sample points are in, with 135 to 140 reporting in any hour.
- I joined the two meter exchanges (RS1023 and RS1098) into continuous points. Two points closed during the season (RS1059 and RS1122).
- Macon had one 9-hour weather gap on January 6–7, so I reweighted Atlanta and Athens for those hours.
- The charts are in MW at the meter, before losses.

Files are in output/:
- RS_winter_response_W2526.xlsx
- RS_winter_charts_W2526.pdf
