Luis, the climate cost workbook is ready. Flood and wind cost us about **$9.5M a year today**. By 2050 that rises to **$15.1M** in the plan base and **$16.8M** in the downside.

| $ thousands a year (2026 dollars) | Today | 2035 base | 2050 base | 2035 downside | 2050 downside |
|---|---|---|---|---|---|
| Repairs, uninsured | 1,659 | 1,806 | 2,167 | 1,844 | 2,342 |
| Lost margin, uninsured | 236 | 268 | 355 | 275 | 389 |
| Flood and wind premium | 7,591 | 8,856 | 12,581 | 9,167 | 14,057 |
| **Total** | **9,486** | **10,930** | **15,103** | **11,286** | **16,787** |

**For the CFO:** premium is 89% of the 2050 downside increase. That rests on the method note's assumption that insurers keep today's ratio of premium to expected loss.

**For the Audit Committee:** in total the model is close to reality. It expects $4.1M of damage a year before insurance, and we averaged $3.7M over 2016 to 2025.
- **Two misses offset each other:** modeled flood is 72% of actual, and modeled wind is about twice actual.
- **Ten years is a thin test:** 2017 alone is half of the actual losses.

**Grace, your five site visits**, ranked by dollar increase to 2050 in the high scenario:
1. **Miami Brickell, +$1.9M.** Floodwater reaches the basement plant in a 1-in-10-year flood by 2050; today that flood stays out.
2. **Capitol Riverfront, +$0.9M.** It has basement plant and a low first floor. The 1-in-25-year flood starts getting in.
3. **Inner Harbor, +$0.7M.** It also has basement plant, and about 70% of the increase arrives by 2035.
4. **Old Town Waterfront, +$0.5M.** It is a low masonry building, and water reaches the first floor far more often.
5. **Charleston Harbor, +$0.4M.** The increase is three quarters flood and one quarter wind.

None of the five has a flood barrier. Two results could change the list:
- **Inner Harbor:** today's 1-in-25-year flood stops 3 cm below the assumed door sill. If the real sill is 12 cm instead of 15 cm, the hotel drops to eighth and New York's Financial District moves up to fifth. Have them measure it.
- **New York Financial District:** it ranks sixth, only about $50,000 behind Charleston. The model assumes its barrier always goes up, but it wasn't deployed for Ida in 2021. With no barrier it would rank first, so I'd confirm the deployment plan even without a visit.

**Joyce:** your template is the "LRP load" tab, with rows and columns unmoved. The cells are formulas rounded to whole thousands. If the upload only takes values, paste them as values first. Account 7415 carries the full flood and wind premium, so check it isn't also budgeted elsewhere. To trace any number, start with the example on the "Notes and checks" tab.

**Alexis:** the run follows method note v2.1 and curves v4 throughout, with no departures. I rebuilt the cost model separately outside Excel, and every hotel's figures matched.

The hotel driver notes, and the what-if figures on the Ranking and Notes tabs, are typed text. Reread them if inputs change.

Files are in output/:
- Flood_and_wind_cost_LRP_2026.xlsx
