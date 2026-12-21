Olga,

I've built the Lake Tolliver model as one Excel workbook and run all five cases. It opens on the Results sheet, where Mr. Wells will see the schedule first.

**For the 2028–2032 CIP:** build 300 kg/yr of removal capacity each year, 1,500 kg/yr over the cycle, for $2.27 million in capital. The 11 sites are listed with capital by year. All four optimized runs give this same first cycle.

| Present value ($ million) | A Reference | B Least cost | C Low rate | D High rate | E Ratepayer only |
|---|---|---|---|---|---|
| Total | 246.6 | 194.1 | 287.4 | 117.7 | 118.5 |
| No construction, same basis | 246.6 | 246.6 | 387.3 | 137.3 | 122.7 |
| Saving | – | 52.6 | 99.9 | 19.5 | 4.3 |

**Points to know before using it**
- **The 300 kg/yr limit sets the first cycle.** At 350 kg/yr, Run B would save a further $1.9 million, if unit costs hold. Ms. Hayes may want to confirm the limit.
- **Visitors get the gain.** In Run B, recreation loss falls $55.0 million, while the Authority's own cost rises $2.4 million. On the ratepayer-only basis, a 50% site cost overrun cuts the first cycle to about 164 kg/yr.
- **The no-construction case goes beyond lake experience.** Phosphorus reaches 53.8 µg/L by 2057; the highest observed annual mean is 40.8. The size of the saving is less certain than the first-cycle schedule, which held in every Run B test at the 300 limit.
- **Capital is in constant 2025 dollars.** It needs escalating before CIP entry.
- **TW-121 (Barringer Tract)** fills only the last 2 kg/yr of 2032. It can reasonably start in 2033.

**My judgment calls**
- I left July 2021 out of the treatment cost regression because a carbon feeder was out of service. Keeping it changes the saving by $0.2 million.
- I used a linear treatment cost equation because it fits better than log-log.
- The land-use file's 2025 load is 5% above the 2025 budget. I used it as given; an 8% lower load leaves the first cycle unchanged.

**Reruns:** Mr. Wells's staff can change the rate, recreation switch, limit and schedule in the "Working case" column on the Runs sheet, and present value updates. The schedule does not re-optimize itself. The Documentation sheet gives Solver steps and a manual method.

A separate program matched all five totals and my trial changes to the settings. I recalculated the workbook in LibreOffice, not Excel, and have not run the Solver steps, so please have someone try them once.

The "Prepared by" and "Reviewed by" lines are blank for you to fill in.

The file is `output/Lake_Tolliver_phosphorus_cost_model.xlsx`.
