Dear Ms. West,

The Phase 2 shapefiles, acreage workbook and unit map are ready. **The treated total is 421.44 acres, which is 18.56 acres (4.2%) short of the 440 in the grant agreement.** The area divides into 53 units on 20 parcels.

| | Acres |
|---|---|
| Mastication (MA) | 117.60 |
| Hand cut and pile (HC) | 191.79 |
| Prescribed herbivory (PH) | 112.05 |
| **Treated** | **421.44** |
| No right of entry | 84.73 |
| All other no-treatment ground | 61.62 |
| **Phase 2 total** | **567.79** |

**For the board**
- **Right of entry:** Six parcels have no signed form, so none of their ground is treated. That includes 104-030-035, where the owner said yes by phone.
- **What could close the gap:** The form for 104-030-035 would add only about 7.4 acres. Of the six, only 104-030-007 (no response) or 104-040-009 (declined) would reach 440 alone, at about 24 acres each. The workbook's Summary sheet lists all six, for information only.
- **Roads:** The specification has no rule for roads, so road surface is counted in the units it crosses. At an assumed 20-foot width, that is about 4.3 acres of the treated total. Please check whether the grant allows this, since removing it would widen the shortfall.

**Before the bid package goes out**
- **Protected areas:** This ground appears only as "Protected area", with no site numbers, species or descriptions. I added one text field, `REASON_TXT`, to the NoTreatment shapefile to carry that wording beside the code.
- **Workbook:** Please keep it out of the package. It shows each owner's right-of-entry status and conditions.
- **Owner requests:** Five parcels have notice, gate or working-hours requests that do not change the units and are not on the map. Contractors will need them, and they are listed on the workbook's Notes sheet.
- **Printing:** Print the map at actual size on 11 x 17. "Fit to page" will throw off the 1 inch = 600 feet scale.

**Choices I made**
- **Slope:** Patches under 0.5 acre were absorbed before parcel lines were applied, including those over 60 percent. Other reasonable slope methods I tried moved the treated total by less than 0.1 acre.
- **Rounding:** Each record is rounded to two decimals, so a parcel's total can differ from its measured acres by up to 0.02. The project totals match the boundary exactly.

Files are in output/:
- PilotRidge_Ph2_TreatmentUnits.zip
- PilotRidge_Ph2_Acreage.xlsx
- PilotRidge_Ph2_UnitMap.pdf
