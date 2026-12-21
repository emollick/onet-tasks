Jacqueline, the Task 4 workbook is done as a first draft. It has all four tables with live formulas. I haven't independently checked the numbers, so Vikram should do that Thursday before it goes to Edward.

**Result:** 11 of the 16 packages are cost-effective. Together they cost about $2.77M, avoid about $6.71M, and take out about 2.16 MGD of peak flow.

| | Inflow work | Infiltration work |
|---|---|---|
| **Do** | Every sub-basin except Quarry Hill | Creekside, Tannery Branch, Mill Street, Depot |
| **Leave alone** | Quarry Hill | School Street, Westover Farms, Quarry Hill, Carver Heights |

**Closest calls**
- **Depot infiltration (ratio 1.16):** it drops out if its cost rises about 16%, or if the discount rate goes above roughly 9%.
- **Quarry Hill inflow (0.89):** it would need about an 11% cost cut to pass. Most of its cost is 62 sump pumps and 17 area drains.
- **Discount rate:** between 0% and about 9%, changing it alone doesn't move any package across the line.

**What Edward may ask about**
- **Most of the benefit is plant capacity, not operating savings.** The inflow packages especially depend on the WW-14 cost of $2.63 per gpd. The savings are real only if the Town actually builds WW-14 smaller because of this work.
- **Operating cost that moves with flow is $1.24 per 1,000 gallons.** That comes from Selam's costs, Lawrence's shares and 452.7 MG of plant flow.
- **Storm 3 is left out for Creekside and Depot only.** Depot's net flow needs FM-05 too. The other six sub-basins use all nine storms.
- **The eight DONE rows, all cleanouts, are not priced.**

**My readings of the scope**
- The three-day rain check for dry days uses calendar days, which gives 34 dry days. Creekside and Depot have 32 because FM-05 was out March 10–11.
- Peak RDII is the highest single hour in each storm window.
- Heavy cleaning is priced on top of lining where Timothy marked it. The bid's lining price already includes normal cleaning.

**Using the file**
- Edward changes the yellow cells on the Inputs tab. The rankings, the cut-off line and the sentences at the top of Table 4-4 all update. I tested this with a 7% discount rate and 20% higher prices, and Depot infiltration dropped below the line as it should.
- The storm results and dry-day flows are entered as values from the hourly file, so they won't recalculate.
- Table 4-4 prints on one landscape letter page. I checked that in LibreOffice, so do a quick print preview in Excel.

The file is `output/Marlbrook_Task4_Cost_Effectiveness.xlsx`.
