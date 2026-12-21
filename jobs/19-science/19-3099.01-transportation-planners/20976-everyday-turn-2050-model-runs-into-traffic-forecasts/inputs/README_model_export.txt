SBMA SUBAREA MODEL - EXPORT NOTES
Western Ave Bus Lanes, 2050 runs
Exported 9/11/2026, L. Bergstrom

RUNS
  r14  2019 Base         validated base year            flow_2019BASE_r14.csv
  r21  2050 No Build     adopted 2050 land use          flow_2050NB_r21.csv
  r22  2050 Build        r21 plus Western Ave bus lanes flow_2050BD_r22.csv
All three closed to a relative gap of 1E-4. TransCAD, user equilibrium, five time
periods. Western Ave bus lanes run Slauson to Imperial, all day, both directions,
taking one general-purpose lane each way. Vermont Ave BRT lanes are in r21 and r22
but not in r14, so Vermont drops from 3 lanes to 2 each way in both 2050 runs.

EXTENT
Arterials and collectors only, Crenshaw to Vermont, Slauson to El Segundo. Freeway
links (I-105, I-110) were in the runs but are not in this export.

WesternBL_links.geojson     WGS84 lon/lat. One record per link, same links in all runs.
  ID            link ID. Joins to ID1 in the flow tables.
  DIR           0 = two-way. Every link here is two-way.
  A_NODE B_NODE end nodes. The line is drawn from A to B. AB is travel from A to B,
                BA is the other way. Links were digitized both ways, so AB is not
                always northbound.
  NAME          street
  FT FT_DESC    facility type: 4 principal arterial, 5 minor arterial,
                6 major collector, 9 centroid connector (not a real street; its
                lane value of 9 is a placeholder)
  LENGTH_MI     miles
  AB_LN_19  BA_LN_19    general-purpose lanes by direction, 2019
  AB_LN_NB  BA_LN_NB    same, 2050 No Build
  AB_LN_BD  BA_LN_BD    same, 2050 Build
                Bus lanes are coded in the transit network and not counted here.

flow_*.csv
  ID1           link ID
  AB_xx_VEH  BA_xx_VEH  vehicles in the period, all classes. Not PCEs.
                AM 6-9 AM, MD 9 AM-3 PM, PM 3-7 PM, EV 7-9 PM, NT 9 PM-6 AM
  AB_xx_VOC  BA_xx_VOC  volume over capacity as assigned, AM and PM. Raw model
                values, before any adjustment to counts. Blank on connectors.
