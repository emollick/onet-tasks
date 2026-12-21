HASLER BOTTOMS DAILY BASIN MODEL

RUN IT
  python hasler_basin_model.py --inputs <project folder> --out my_results
Needs Python 3.9 or later with numpy and pandas. About 20 seconds. The project folder is the one with
hasler_dem_10ft.asc, hasler_layers.geojson, water_levels_2025-2026.csv and weather_daily_2005-2026.csv.
  --grid C              write the community grid for another crest (A to E, today, or an elevation)
  --also 721.3,721.7    run extra crest elevations
  --sensitivity         what-if table, about 2 minutes
  --uncertainty         150 random draws at the --grid crest, about 3 minutes
  --calibrate           refit the parameters (needs scipy); this OVERWRITES both parameter files

FILES
  model_parameters.csv            final fit, used for every run
  model_parameters_first_fit.csv  fit to 11 Mar 2025 - 10 Feb 2026 only, used for the held-back test
  results/scenario_summary.csv    acres, levels, days over the Olson tile and the EW-2 low point
  results/yearly_levels.csv       each year's h14, d14, d60 (see SCORING) and acres
  results/daily_levels.csv        2005-2026 daily: basin_ = daily mean; peak6h_ = highest level that day with
                                  the rain squeezed into 6 hours; ew2_ = the pool
  results/fit_*.csv, sensitivity.csv, uncertainty_B.csv
The community grid from this run is ../hasler_communities_crest_721.5.asc. A rerun writes its own copy as
communities_B.asc. NODATA is everything outside the bank parcel.

HOW IT WORKS
The three shallow wells stand within about 0.1 ft of one level, so the basin is one bathtub with a flat water table.
  change in storage = rain on the 54.3 ac floor + runoff from 77 ac + EW-2 spill
                      - ET - tile - leakage through the till - overflow
  Storage     ponded depth from the terrain, plus drainable porosity below ground
  Runoff      NRCS curve number, initial abstraction 0.2 S. Fitted 78; 80 from the cover table
  ET          Hargreaves from the station temperatures, times a multiplier, fading with depth to water
  Tile        cfs per foot of head, set by the wells and the two flume readings
  Leakage     head between the basin and the sand at W-3, whose level is also modeled
  Overflow    3.0 x width x h^1.5. Today: 15 ft swale at 720.62 (RTK 120). New: 10 ft at the crest
Eight time steps a day. A separate run with 24 steps and 6-hour rain gives the storm peaks.
EW-2 is its own small pool, spilling at 722.11 (RTK 179) and merging with the basin above that.

SCORING
  h14  highest level held or beaten for 14 days running in the growing season
  d14, d60  level beaten on 14 and on 60 days in total
Medians of 2005-2025 are used (2026 stops in April). A cell meets 7.2 if its ground is no more than 1.0 ft above h14:
water within 12 in. for 14 straight days in at least half the years. That is my reading of the Corps standard 7.2 cites.
Growing season 17 April to 25 October, between the station's median 28F freezes.
Communities follow Exhibit D, top row first. The dugout is always 4.

CHOICES I MADE WITH THE DATA
  Canary grass   LiDAR is 0.78 ft high against 17 shots (0.59 to 0.95). Lowered by that inside the RCG polygon.
                 Elsewhere it agrees within 0.04 ft on average.
  Dugout         The DEM holds its water surface. Bed set 5 ft below the rim, from Rosa's memo.
  W-3            Screened in sand under the till. Not used as a water table.
  Plug           Tile off 9 Dec 10:00 to 11 Feb, 18 Feb 12:00 to 13 Apr 9:00. Running in between.
  1 March 2015   4.60 in. on a 28F/8F day, read as 0.46. Worth asking Carol Vargas to check her book.
  Missing (M)    Rain set to 0 on 19 days; temperatures filled on 14 from the days either side.
  Snow           Not stored. The wells rose on the day even at 20F, and a snow store made the fit far worse.
  kc_pond        ET multiplier for flooded ground is a handbook value (1.05). The wells cannot set it.

NOT IN THE ACRES
  EW-1, EW-2, easement, dugout, non-hydric soil, and the 0.5 ac ring around EW-2, which is wet today.

LIMITS
  The wells never saw the basin above 720.7 ft. Everything higher is the model's reach, not a match to data.
  No well on ground above 721.15 ft. The outer edge assumes the water table stays flat.
  EW-2 seepage is written as slowing when the basin rises. A fit with steady seepage matches the gauge as
  well and shows no change to the pool. No well there to choose between them.
  Leakage through the berm or old laterals beyond what the plug test showed is not in the base case. See sensitivity.csv.
