COUNTY GIS DATA EXTRACT - README
Request no. GIS-2026-0418      Run date 05/01/2026
Requested by: Kendrick Peak Gas Company

FILES
  county_building_footprints.geojson   building outlines
  county_address_points.csv            site address points
  county_permits_2021_2026.xlsx        Community Development permit activity

COORDINATES
  Footprints and address points are geographic, NAD83, decimal degrees.

FOOTPRINTS
  Roof outlines digitized from the 2020 ortho flight. New construction added
  from permit plans in Oct 2023 and Oct 2025. Anything finished after the last
  update is not in the layer. Outlines are removed only when a new building on
  the same lot is drawn; EDIT_DATE is the last edit of that outline.
  IMP_DESC comes from the assessor improvement record at the time of the edit.
  It can be blank and it lags changes in use. +/- 3 ft typical.

ADDRESS POINTS
  One point per assigned address or unit. Points are on the building where
  staff could see one from the ortho; on rural lots some are at the driveway.
  Match to the building on APN. STATUS CURRENT = in use for 911.
  RESERVED = number assigned to a lot, nothing built yet.

  Data are provided as is. The county makes no warranty of accuracy.
