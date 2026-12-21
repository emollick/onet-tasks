Emily, I've finished the memo to Jeffrey (three pages), the results workbook and the model code. The model matches every inverter within 0.5% in every month of 2025, and the meter within 0.1% for the year.

**Why 2,016 became 1,818**

| Cause | MWh |
|---|---|
| Rows built closer than designed and stepping downhill, with trackers still set for wide, level rows | −133 |
| Panel aging | −45 |
| Dust beyond the 2% the 2019 report allowed | −33 |
| Utility cap on each inverter (118.75 kW) | −30 |
| INV-2 outage, plus a dead string on INV-4 since June 17 | −11 |
| Not explained | −2 |
| Cooler panels, a sunnier year and small method differences | +56 |

**The plan costs $8,550 and returns about $26,300 in a typical year:**
- **Tracker settings:** new settings in all three zones, free.
- **Purchases:** the terrain option for Zones B and C, and the INV-4 string repair.
- **Wash:** one wash on Tuesday, August 18, booked by July 21. That is just after the hydrant closure ends.

**For Joseph:** the budget figure is **1,913 MWh and $288,900**.

**Palomar's suggestions:**
- **Backtracking off:** no. It would lose 34 MWh a year.
- **Unity power factor:** no. It would breach the interconnection agreement.
- **Drop the wash:** no.
- **Terrain option:** yes for Zones B and C, no for Zone A.

**Before March 2**
- **Licenses:** the B and C settings only work once those licenses are live. If they aren't, Adam should use Table 2 on the settings tab.
- **INV-4:** please ask Adam whether he disconnected a string on June 17. The log says the unit was off from 8:20 to 10:15. The inverter data shows it running, then losing one string at 10:15. The fault needs finding before anyone reconnects it.

**For Jeffrey to decide by June 5:** a second wash needs $1,650 beyond the budget and nets about $960. I recommend it, but the plan works without it.

**Main assumptions**
- Rain of 0.20 inches or more in a day cleans the panels.
- Dust keeps building at the 2025 rate in longer dry spells. If it levels off after 120 days, the wash still earns $5,400.
- The tracker gain is modeled, not yet measured. The settings tab lists the angles Adam should see on March 3.
- The budget figure assumes the full plan runs all year, with panels in today's condition.

The rest are on the Assumptions tab. The memo says "From: Hiroshi", so please add a surname and title. The README explains what to change for next year's rerun.

Files are in output/:
- Cobb_Canyon_memo_to_J_Williams.docx
- Cobb_Canyon_results.xlsx
- model_code/
