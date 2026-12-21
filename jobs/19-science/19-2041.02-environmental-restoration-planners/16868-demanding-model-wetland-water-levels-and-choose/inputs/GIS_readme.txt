HASLER BOTTOMS GIS FOLDER
L. Thompson, last touched 4 May 2026

Everything is NAD83 / Indiana East, US survey feet (EPSG:2965). Vertical is NAVD88 feet.

hasler_dem_10ft.asc
  ESRI ASCII grid, 240 columns x 200 rows, 10 ft cells. Resampled from the 2017 state LiDAR
  bare-earth product (flown late March 2017, leaf off). Vendor report gives 0.3 ft RMSEz on open
  ground. Open water was flattened by the vendor, so the dugout is a flat 718.94. Clipped to the
  site plus a margin. It does not cover the whole catchment.

hasler_layers.geojson
  One file, all vectors. Filter on the "layer" property:
    parcel                 bank site boundary, 76.8 ac
    adjacent_parcel        Olson Farms, north
    easement               Crossroads Gas pipeline, 50 ft
    delineated_wetland     EW-1 and EW-2, from the September 2024 delineation
    cover_2025             STB stubble, RCG reed canary grass, WDS woods, EM sparse emergent
    soils                  county survey map units, with the hydric rating and hydrologic group
    catchment              main basin to the berm outlet (includes the basin floor), and EW-2 pool
    tile                   main and laterals, from probing and the 1978 farm plan
    dugout, proposed_outlet, monitoring_point

Catchment cover, main basin, outside the basin floor (about 77 ac, all C or C/D ground):
    row crop, conservation tillage   54 ac
    pasture and lawn                 13 ac
    woods                             7 ac
    farmstead and lane                3 ac

rtk_survey_2025-11.csv
  Ground and structure shots, November 2025. GS = ground shot, with the cover code in DESC.
  FL = flowline. Vertical precision about 0.05 ft.
