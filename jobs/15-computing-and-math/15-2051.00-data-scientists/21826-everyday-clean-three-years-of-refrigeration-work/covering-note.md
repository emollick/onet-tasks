Hi Thuy,

The clean table is ready: 4,804 reactive refrigeration work orders across the 42 stores, 3,772 from MaintLog and 1,032 from StoreServe. I rebuilt the row selection, times, hours, costs and refrigerant separately from the raw files, and they matched apart from 0.01-hour rounding differences.

| | MaintLog (rows) | StoreServe (work orders) |
|---|---|---|
| Raw | 7,024 | 1,891 |
| Repeated rows | -46 | 0 |
| Training tickets | -14 | -6 |
| Other trades | -707 | -159 |
| Planned maintenance | -2,209 | -584 |
| Voided, cancelled or duplicate | -217 | -72 |
| Carried-over originals | -32 | 0 |
| Outside 2023–2025 | -27 | -38 |
| **Final** | **3,772** | **1,032** |

**For Aisha**
- 203 work orders have no asset ID.
- 43 of those have a readable tag that isn't in her register. The other 160 have no tag in the tag field or the description.

**For Sergio**
- **Times:** 98 MaintLog tickets have impossible times, mostly a wrong year in January or a completion about 8–11 hours too early. I blanked and flagged them, as his layout asks.
- **Refrigerant:** it is blank on 1,695 of the 3,772 MaintLog tickets and on none from StoreServe. That comes from how each system records it, so a before/after comparison could mislead.
- **December costs:** 47 of the 98 tickets opened in December 2025 have no total cost. A fresh StoreServe export should fill in those invoiced since.

**Please have Sergio confirm**
1. Should "N/A" in the MaintLog refrigerant field count as none added? I assumed yes and entered 0 on 226 tickets. If not, they should be blank.
2. Are zeros right for 14 carried-over tickets where refrigerant was blank in both systems? I followed Tyler's rule that a blank StoreServe visit means none was added. The ticket numbers are on the log's Notes sheet, which I added.

**Other regions:** put the new files in a folder under the same names and run the script.
- It stops if it finds a status or store number it doesn't know.
- New vendor spellings are left blank and listed as NOT MAPPED in the log. You add them to the list at the top of the script.
- Times assume Eastern; that is one setting to change.

Files are in output/:
- refrig_work_orders_clean.csv
- build_refrig_work_orders.py
- cleaning_log.xlsx
