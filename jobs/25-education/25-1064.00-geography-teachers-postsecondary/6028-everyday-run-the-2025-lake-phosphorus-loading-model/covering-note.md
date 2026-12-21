Doris,

The 2025 results workbook, map sheet and load surface are finished. My 2021 rerun reproduces Ebony's filed results: the largest difference in any sub-basin total is 0.02%, against the 2% tolerance, and it comes from rounding.

Total modeled load rose from 455 to 532 kg/yr (+77, or 17%). The three largest increases are:

| Sub-basin | 2021 (kg/yr) | 2025 (kg/yr) | Change (kg/yr) | Main cause |
|---|---|---|---|---|
| CL-10 Dodd Creek | 36.3 | 67.8 | +31.5 | 68 new septic systems (+15.1) and about 25 ha developed (+14.1) |
| CL-07 Lower Tarbell Creek | 73.6 | 86.0 | +12.4 | About 32 ha developed (+13.9); septic fell by 0.8 |
| CL-06 South Fork Tarbell, Lower | 26.9 | 36.2 | +9.3 | One 20-ha forest block cleared (+7.1) |

**Before this goes to Homer**

1. **CL-06 may be a poor fit for retrofit money.** Most of its increase comes from that one clearing, which looks like a timber harvest. I inferred that from its shape and from what happened elsewhere: outside the Quarry Creek sub-basin, every cell that was bare in 2021 had vegetation again by 2025. The load may fade without a retrofit. The Drivers sheet and the map both say so; please confirm you are comfortable with that wording. CL-01 and CL-03, next in rank, also owe much of their increase to clearing.

2. **Dodd Creek fails the gage check.** The model gives 67.8 kg/yr and the gage 97.0, a difference of −30.1% against the ±25% criterion. The other four stations are within it. The likely reason is construction runoff, which two land cover dates cannot show, but the data do not prove it. Dodd Creek still ranks first, because the gage shows an even larger rise than the model. I adjusted nothing.

**To complete on Run info**
- "Checked by" is blank.
- "Status" reads "For review. Not yet delivered to the District".
- "Run by" reads P. Howell, and the date is given only as December 2026.

**Method note:** 900 cells (9 ha) have centers exactly on a sub-basin boundary, so no sub-basin contains them. I left them out, which is what reproduces Ebony's areas. They would add 0.7 kg/yr, and they appear as small NoData gaps in the load surface.

Totals agree across the sheets, the load surface and the map. The Drivers lines sum to the change for all three sub-basins. The map stays readable in grayscale.

Paul

Files are in output/:
- carver_tp_results_2025.xlsx
- carver_tp_map_2025.pdf
- carver_tp_load_2025.tif
