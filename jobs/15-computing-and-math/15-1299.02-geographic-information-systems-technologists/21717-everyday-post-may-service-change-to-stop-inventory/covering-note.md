Linda,

SC 26-2 is posted to the Sector 2 inventory and logged, and the 2026-05 release is set to READY. The GeoPackage and Ashley's workbook are in `output/` under their original names. All the closeout checks in section 7 of the standard pass.

**Needs a decision before Monday's load**
- **Route 11 timepoints (Ashley):** Her R11 Sequence tab shows no timepoint at 2071 Vine St on 11-E or 2001 Vine St on 11-W. Both are Route 11 timepoints today, and the pattern changes don't mention dropping them. I posted the tab as written. If they should stay, that is two values in `pattern_stop` to change before Floyd loads the file.

**New numbers for the sign shop**

| Item | New ID | Stop |
|---|---|---|
| 13 | **2204** | Magnolia @ Monroe, SB |
| 16 | 2205 | Magnolia @ Gibson, SB |
| 17 | 2206 | Magnolia @ Gibson, NB |
| 22 | 2207 | Blaine @ Iowa, EB |
| 23 | 2208 | Blaine @ Rustin, EB |
| 24 | 2209 | Blaine @ Rustin, WB |
| 25 | 2210 | Blaine @ Iowa, WB |

- **Item 13:** Ashley listed this as a relocation of 2024. The pole moves 774 ft, over the 300 ft limit, so 2024 is retired and 2204 replaces it. Its shelter, bench and can carried over.
- **Other relocated poles:** All six moved less than 300 ft and kept their IDs.
- **Decals:** The GIS Stop ID column is filled for every stop item, including retired and unchanged stops. The shop should cut only the rows marked "NEW NUMBER" in the note column.

**Two stops will not meet ADA as measured**
- **2208, Blaine @ Rustin EB (new):** The landing slope is 3.4%, and the limit is 2.1%.
- **2025, Magnolia @ Jackson SB (relocated):** The landing is 72 in. deep, and 96 in. is needed.

**Release counts**

| Active stops | Temporarily closed | Retired stops | Active patterns | Installed assets |
|---|---|---|---|---|
| 171 | 1 | 38 | 12 | 242 |

Route 11 is now 3.55 miles each way, down from 3.64.

**Choices I made**
- Edits and closeout are dated 3/17/2026 under `zrobertson`.
- For items 14 and 25 I used Marvin's fixed re-shots, not the float shots.
- Stop 2192 is posted as temporarily closed because it will be closed on May 10. It needs to be reopened after August 14.

Zachary
