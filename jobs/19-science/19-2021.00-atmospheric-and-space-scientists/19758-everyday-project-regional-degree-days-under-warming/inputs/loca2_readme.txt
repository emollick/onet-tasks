loca2_monthly_temp_degC_1991-2060.csv
Pulled by Gabriel Garrett, 6 April 2026, for the 2026 Resource Plan

WHAT IT IS
Downscaled CMIP6 temperature (LOCA2, about 6 km grid), averaged to calendar
months. Each region is the mean of the 3 x 3 block of grid cells centred on
that region's station, so the levels don't match the station exactly. The
cells average over the terrain around it.

COLUMNS
model       CMIP6 model (10)
member      ensemble member, one per model
experiment  historical = 1991-2014
            ssp245, ssp370 = 2015-2060
            Both SSP runs continue from the same historical run.
region      Coast, Valley, Central (Central Oregon), Plateau (Columbia Plateau)
variable    tasmax = monthly mean of daily maximum temperature
            tasmin = monthly mean of daily minimum temperature
year
jan..dec    degrees C, two decimals

MODELS
ACCESS-CM2      CNRM-ESM2-1     EC-Earth3       GFDL-ESM4     INM-CM5-0
IPSL-CM6A-LR    MIROC6          MPI-ESM1-2-HR   MRI-ESM2-0    NorESM2-MM

These are the ten we settled on at the March technical call. Equal weight.

CHECKS
9,280 rows, no gaps. Row count = 10 models x 4 regions x 2 variables x
(24 historical years + 46 ssp245 years + 46 ssp370 years).


station_daily_1991-2020.csv
Daily maximum and minimum temperature, degrees F, one column pair per region
station. Same file that went into the 2022 plan normals. Blank = missing.
Column names use the same short region names in capitals.
