GIS constraints export - Wrenfield zoning/wetlands study
Ngozi Petrov, GIS Analyst, Mishawaket River Watershed Association
Run 4 Feb 2026. MassGIS layers plus Town parcels (FY26) and the Conservation Agent's field-checked wetland lines.

All areas are square feet. One row per project, in pipeline order.

gross_sf                  total parcel area (for Larkin, Quail Run: the original tract incl. road and open space)
town_sewer                Y = sewer main in the street and capacity confirmed by DPW
zone_ii                   Y = wholly inside the Zone II for Town Wells 1-4 (MassDEP approval 2019)
wrpod_1994                Y = wholly inside the Town's present Water Resource Protection Overlay District map (1994)
wetland_sf                all wetlands on the parcel, bordering and isolated
sfha_sf                   FEMA Special Flood Hazard Area (Zone A/AE)
slope25_sf                slopes over 25 percent
excl_overlap_sf           land that falls in more than one of the three layers above. Each such area is counted
                          once here and twice across the columns.
buildable_50_sf           land inside the required yards, outside wetlands, and more than 50 ft from wetlands
                          regulated under the PRESENT Chapter 210
buildable_100_sf          same, but more than 100 ft from wetlands regulated under the PROPOSED Chapter 210
                          (so it includes isolated wetlands and vernal pools)
riverfront_sf             land on the parcel within 200 ft of the mean annual high-water line of a perennial stream
bld50_in_riverfront_sf    part of buildable_50_sf that lies in riverfront_sf
bld100_in_riverfront_sf   part of buildable_100_sf that lies in riverfront_sf

Blank = not measured (platted lots and undivided single-family tracts).
No parcel lies partly in and partly out of the Zone II. The Article 24 overlay map follows the Zone II line exactly.

District-level figure the Board asked for: the MFOD is 51.3 acres gross, of which 29.8 acres are inside the Zone II.
