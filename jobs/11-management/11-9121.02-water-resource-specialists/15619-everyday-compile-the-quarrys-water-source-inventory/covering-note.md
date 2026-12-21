Vernon,

The 2026 inventory for Blackwell Ridge Quarry is done, and the three files are ready for Latoya. It lists 76 sources within one mile of the permit boundary: 71 wells and 5 springs. No owner or occupant names appear in any of them.

| Status | Wells | Springs |
|---|---|---|
| Active | 41 | 3 |
| Inactive | 4 | 1 |
| Plugged | 3 | – |
| Unverified | 15 | 1 |
| Presumed | 8 | – |

All 72 state records, 10 USGS sites and 84 canvass lines are accounted for on the "Record disposition" sheet. I checked the GeoPackage against the workbook and the permit boundary, but I had no GIS program here. Please open it once in yours before it goes out.

**Points Latoya should know**
- **Wells that could be inside the line but are left out.** The standard places these outside, but the location error is larger than the margin:
  - Three have state records: 3701 Bell Mill, 4487 Bell Mill and 7159 Sugar Hollow. Their parcels cross the line but the centroids fall outside.
  - State record 65000241 (RT 2 BOX 131) plots at 5,798 ft, with a 1,000 ft tolerance.
  - 4519 Bell Mill, 6992 Sugar Hollow and 7819 Sugar Hollow had no contact and have no well on record. Their centroids are also outside, so no presumed well was entered.
- **Two old state records have rural-route addresses** that match no parcel. I carried them at the driller's map plot as BRQ-W-03 and BRQ-W-30. BRQ-W-30 may be the same well as BRQ-W-37, the presumed well at 7434 Sugar Hollow.
- **Older water levels.** Canvass readings cover 39 wells. Another 20 rely on state or USGS levels dated 1962 to 2017, three of them for wells since plugged. I would not contour these with the October readings. Where the well was not located, the remarks give the range of ground elevation.
- **Homes on district water were mostly not visited.** There are 26 such improved parcels inside the mile. Six canvassed properties with district accounts turned out to have a well, five of them still unplugged, so there may be others.

**My choices**
- The plugged wells keep their last recorded water level, with a remark.
- Where a point was shot twice, GNSS_PT shows only the one used.
- The map is dated November 2026. Please tell me if it should carry a different issue date.

Files are in /work/output:
- BRQ_water_sources_2026.gpkg
- BRQ_water_sources_2026.xlsx
- BRQ_water_sources_2026_map.pdf
