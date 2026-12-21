Jean,

The three Stark Ledge metadata records and the updated catalog are done.

**New datasets**

The June pilot and the May drone ortho had already used the earlier 2026 numbers.

| Dataset | Tiles | Size | Our accuracy result, 95% confidence |
|---|---|---|---|
| SLG-2026-LPC-02 (point cloud) | 50 | 3.6 GB | NVA 0.063 m (0.207 ft) |
| SLG-2026-DEM-02 (DEM) | 50 | 0.3 GB | NVA 0.082 m (0.268 ft) |
| SLG-2026-ORT-03 (orthoimagery) | 24 | 10.1 GB | Horizontal 0.130 m (0.427 ft) |

All three are Active, accepted October 14, and Restricted because they cover the dam.

**Older datasets**
- **Retired:** the three pilot rows (LPC-01, DEM-01, ORT-01 of 2026).
- **Superseded:** the 2018 point cloud, DEM and ortho. Each one falls inside the new footprint by the catalog limits and is coarser.
- **Still Active:** the 2021, 2022 and May 2026 drone datasets, because they are finer than this delivery. The 2022 bathymetry and 2024 thermal stay too, as different products.
- **Change Log:** nine new lines.

**Before Friday**
1. **Release:** the standard requires a signed NDA and your approval before Restricted data leaves SRH. I saw neither in what I was sent, so please confirm with Folake.
2. **Accuracy:** Deepa accepted the data before anyone ran the check point statistics. Our errors are larger than Mink Brook's on all three products; for the DEM, NVA is 0.268 ft against their 0.184 ft. I had no contract limits to test against, so please check the results against the PO.
3. **Bridge tiles:** the consultant needs the October 6 versions of 09550_02525, 09575_02500 and 09575_02525. The first versions still had part of the Depot Road bridge deck in the surface.
4. **No bathymetry:** the DEM holds the flat water surface, not the river bed. The record says so.
5. **Files not moved yet:** the records give the archive paths, but the data are still in intake. Deepa can move them now that the IDs exist.

**Please check**
- **Finish date:** I used October 19, the date of your request, with initials SF. My computer's clock shows a later date, December 11. If you want a different finish date, change it in the catalog's Metadata Date, the new Change Log lines, and each XML record (`metd` and the last process step).
- **Supporting files:** the breaklines are listed with the DEM. I listed the tile index, flight lines, control, vendor report and check points with the point cloud, since the standard doesn't say where shared files go. Deepa should file them that way.

Files are in /work/output:
- SLG-2026-LPC-02.xml
- SLG-2026-DEM-02.xml
- SLG-2026-ORT-03.xml
- SRH_RS_Catalog.xlsx
