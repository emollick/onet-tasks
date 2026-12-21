Jean,

Stark Ledge 2026 is in the catalog, and the three metadata records are done.

**Before Friday:** all three datasets are Restricted because their footprints take in the dam. Folake's consultant needs a signed NDA and your approval before the data go out. I saw neither in what you sent.

| Dataset ID | Supersedes | Our accuracy result (95%) |
|---|---|---|
| SLG-2026-LPC-02 | SLG-2018-LPC-01, pilot LPC-01 | NVA 0.063 m (0.207 ft), VVA 0.105 m (0.344 ft) |
| SLG-2026-DEM-02 | SLG-2018-DEM-01, pilot DEM-01 | NVA 0.082 m (0.268 ft), VVA 0.123 m (0.404 ft) |
| SLG-2026-ORT-03 | SLG-2018-ORT-01, pilot ORT-01 | Horizontal 0.130 m (0.427 ft) |

- **Numbering:** the ortho is 03 because the May drone ortho already holds 02.
- **Older datasets:** the three 2018 sets are now Superseded and the three pilots Retired, all dated October 14. The 2021 and May 2026 drone orthos and the 2022 drone lidar and DEM stay Active, because each is finer than the new data.
- **Change Log:** it has nine new lines, one for each row added or changed.
- **Accuracy:** I ran the statistics from Joe's check points after Deepa had accepted the delivery. They use 24 NVA and 14 VVA points for the lidar and DEM, and 15 photo-identifiable points for the ortho. Our errors are somewhat larger than the vendor's, and the records carry ours.

**For the consultant, also in the DEM record:**
- Pool cells hold the water surface (371.5 ft on the flight days), not the river bed.
- Ground returns are thin under softwood in two south-shore tiles, 09500_02450 and 09525_02475.

**Please check:**
- **Finish date:** I used October 19, the date of your email, with initials SF. My computer's clock reads December 11, so I did not rely on it. If you want a different date, change it in the Metadata Date column, the Change Log, and each XML (`metd` and the last process step).
- **Supporting files:** breaklines go with the DEM, as the standard says. It doesn't say where files shared by all three products go, so I put the tile index, flight lines, control and vendor report with the point cloud. The other two records point there.
- **Ortho and the bridge fix:** by the report's dates, the ortho was rectified to the DEM before the Depot Road bridge tiles were rebuilt, and it was not redone. The vendor corrected the bridge deck by hand. The ortho record says so.

Deepa can now move the files from intake. The paths in the records won't work until she does.

Files are in output/:
- SLG-2026-LPC-02.xml
- SLG-2026-DEM-02.xml
- SLG-2026-ORT-03.xml
- SRH_RS_Catalog.xlsx
