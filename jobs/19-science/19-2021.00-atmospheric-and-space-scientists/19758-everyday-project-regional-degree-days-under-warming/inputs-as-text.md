# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PP-04\_weather\_normals\_method.docx

[Open the file](inputs/PP-04_weather_normals_method.docx) · Word document, 38 KB

#### PP-04 Weather normals and degree days

Tamarack Power Cooperative, Power Planning  
Revision 5, 24 March 2026. Owner: Logan Daniels

##### 1. Use

This note sets out how we calculate the temperature normals used in the load forecast and the Resource Plan. Anyone in Power Planning should be able to reproduce the numbers from it.

##### 2. Regions and stations

| Planning region  | Station                 | Elevation, ft | Latitude | Longitude |
|------------------|-------------------------|---------------|----------|-----------|
| Coast            | Drift Creek Substation  | 62            | 44.92 N  | 123.98 W  |
| Valley           | Row River Shop          | 655           | 43.80 N  | 122.98 W  |
| Central Oregon   | Juniper Flat Substation | 3,045         | 44.26 N  | 121.15 W  |
| Columbia Plateau | Butter Creek Substation | 640           | 45.76 N  | 119.33 W  |

##### 3. Degree days

The daily mean is the average of the daily maximum and minimum, in °F. Do not round it. Heating degree days (HDD65) are 65 minus the daily mean when the mean is below 65, otherwise zero. Cooling degree days (CDD65) are the daily mean minus 65 when the mean is above 65, otherwise zero.

A day with either the maximum or the minimum missing counts as missing. The degree days for a month are the average over the days present, multiplied by the number of days in the month. A month with more than five missing days is left out.

The normal for a month is the average of that month over the years of the record. The annual normal is the sum of the twelve monthly normals.

##### 4. Peak-day temperatures

For each winter (July through June, named by the year it ends) take the lowest daily mean. For each calendar year take the highest. The 1-in-2 value is the median. The 1-in-10 value is the 10th percentile for cold and the 90th percentile for heat, interpolated linearly. Use only complete winters, so a 1991–2020 record gives 29 winters and 30 summers. Skip missing days. These are reported by region only, since the regions do not peak on the same day.

##### 5. System values

System degree days are the regional values weighted by residential meters at the latest year-end. Where a member serves two regions, each district counts in its own region.

##### 6. Climate model data

Added after the March 2026 technical call.

- The base period is 1991–2020. Each planning year is represented by a 30-year window: 2016–2045 for 2030, 2021–2050 for 2035, 2026–2055 for 2040 and 2031–2060 for 2045.

- Carry each model through the full calculation on its own, then combine. Use the mean across models as the central value, so that months add to the year and regions add to the system.

- Show the spread as the 10th and 90th percentiles across models, interpolated linearly, for annual degree days. Monthly tables and peak-day temperatures carry the central value only.

##### 7. Reporting

Give degree days as whole numbers and temperatures to a tenth of a degree F. State changes against the 1991–2020 base.

##### Revisions

| Rev. | Date        | Change                                     |
|------|-------------|--------------------------------------------|
| 1    | Oct 2009    | First issue, 1971–2000 normals             |
| 2    | Aug 2011    | Moved to 1981–2010                         |
| 3    | May 2017    | Columbia Plateau split from Central Oregon |
| 4    | Jan 2022    | Moved to 1991–2020; peak-day section added |
| 5    | 24 Mar 2026 | Section 6 added                            |

## loca2\_monthly\_temp\_degC\_1991-2060.csv

[Open the file](inputs/loca2_monthly_temp_degC_1991-2060.csv) · CSV table, 1.0 MB

| model | member | experiment | region | variable | year | jan | feb | mar | apr | may | jun | jul | aug | sep | oct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1991 | 7.01 | 8.32 | 10.28 | 16.68 | 20.24 | 22.03 | 29.64 | 31.17 | 25.25 | 17.70 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1992 | 1.57 | 9.63 | 10.80 | 15.97 | 17.33 | 25.18 | 30.28 | 29.36 | 25.07 | 16.24 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1993 | 3.75 | 7.72 | 10.61 | 16.57 | 18.46 | 22.11 | 28.80 | 28.73 | 24.66 | 18.45 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1994 | 5.84 | 8.00 | 11.97 | 14.22 | 19.09 | 22.29 | 30.42 | 28.88 | 24.24 | 16.86 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1995 | 8.02 | 9.60 | 13.86 | 17.80 | 19.11 | 24.72 | 32.99 | 27.96 | 24.46 | 16.64 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1996 | 6.85 | 9.35 | 12.37 | 14.99 | 20.10 | 22.04 | 31.46 | 29.46 | 25.57 | 17.83 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1997 | 8.98 | 7.24 | 9.87 | 15.91 | 20.36 | 26.27 | 28.23 | 27.95 | 24.41 | 17.71 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1998 | 6.86 | 8.52 | 11.82 | 15.80 | 19.59 | 22.01 | 32.74 | 29.88 | 22.43 | 16.44 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 1999 | 4.84 | 9.74 | 11.03 | 16.37 | 17.71 | 24.44 | 30.36 | 28.95 | 23.44 | 15.56 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2000 | 5.96 | 8.75 | 13.14 | 15.71 | 19.46 | 24.99 | 30.61 | 31.18 | 25.38 | 17.83 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2001 | 9.61 | 8.43 | 11.99 | 16.06 | 21.14 | 23.83 | 29.45 | 30.27 | 23.05 | 17.51 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2002 | 8.75 | 3.26 | 12.24 | 14.97 | 19.64 | 21.82 | 30.59 | 30.07 | 26.09 | 16.96 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2003 | 8.04 | 7.91 | 11.41 | 15.58 | 19.26 | 24.42 | 31.22 | 30.38 | 22.55 | 17.89 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2004 | 5.73 | 8.74 | 11.93 | 17.76 | 19.79 | 26.28 | 29.52 | 30.15 | 23.94 | 16.62 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2005 | 8.67 | 6.59 | 11.51 | 17.42 | 20.34 | 24.73 | 31.63 | 27.89 | 24.00 | 15.95 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2006 | 8.90 | 9.31 | 13.10 | 14.87 | 23.47 | 23.75 | 31.40 | 33.02 | 24.88 | 17.30 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2007 | 4.84 | 6.32 | 11.77 | 16.29 | 20.87 | 23.52 | 33.10 | 27.25 | 27.33 | 17.71 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2008 | 5.09 | 5.05 | 10.46 | 15.70 | 19.60 | 25.23 | 28.43 | 32.48 | 24.13 | 16.83 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2009 | 9.13 | 9.12 | 11.06 | 14.97 | 18.94 | 22.26 | 31.80 | 29.81 | 24.76 | 18.50 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2010 | 3.08 | 11.38 | 13.93 | 15.13 | 18.10 | 24.59 | 28.59 | 29.90 | 25.66 | 18.21 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2011 | 8.88 | 7.29 | 11.55 | 15.72 | 18.90 | 25.36 | 31.23 | 30.40 | 23.84 | 19.37 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2012 | 4.01 | 7.89 | 15.03 | 15.17 | 23.08 | 26.06 | 30.56 | 33.88 | 24.95 | 18.07 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2013 | 5.14 | 5.26 | 12.46 | 15.34 | 18.97 | 22.70 | 27.01 | 32.24 | 27.20 | 15.31 |
| ACCESS-CM2 | r1i1p1f1 | historical | Central | tasmax | 2014 | 3.58 | 9.12 | 12.76 | 16.39 | 18.95 | 24.17 | 30.91 | 31.42 | 26.87 | 19.09 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2015 | 5.16 | 11.95 | 13.04 | 14.71 | 20.31 | 24.31 | 30.26 | 28.82 | 26.34 | 16.93 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2016 | 6.04 | 7.48 | 14.00 | 15.09 | 21.44 | 26.66 | 30.55 | 31.83 | 21.05 | 17.74 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2017 | 3.79 | 6.18 | 11.80 | 14.09 | 20.53 | 25.24 | 31.56 | 29.87 | 26.29 | 18.84 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2018 | 7.41 | 9.70 | 13.01 | 14.87 | 23.43 | 24.37 | 33.06 | 31.66 | 26.12 | 19.34 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2019 | 7.44 | 7.72 | 13.07 | 15.92 | 21.66 | 27.39 | 31.66 | 30.23 | 25.93 | 16.49 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2020 | 5.65 | 9.85 | 11.09 | 17.57 | 19.81 | 27.86 | 31.70 | 33.44 | 26.69 | 18.92 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2021 | 6.77 | 7.48 | 13.57 | 18.33 | 20.83 | 25.57 | 33.14 | 29.89 | 23.94 | 19.16 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2022 | 6.46 | 7.87 | 12.35 | 16.34 | 20.20 | 25.76 | 31.48 | 33.66 | 27.70 | 20.73 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2023 | 6.91 | 7.52 | 14.64 | 15.71 | 20.55 | 26.91 | 32.54 | 34.41 | 26.95 | 18.44 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2024 | 7.17 | 11.02 | 13.77 | 17.21 | 21.33 | 25.93 | 29.72 | 30.96 | 25.26 | 17.89 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2025 | 8.71 | 7.56 | 12.88 | 15.26 | 22.21 | 26.17 | 31.32 | 31.06 | 26.99 | 18.50 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2026 | 8.52 | 7.38 | 9.70 | 17.53 | 20.34 | 25.32 | 30.59 | 31.17 | 25.68 | 17.62 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2027 | 6.38 | 9.88 | 10.08 | 13.83 | 19.13 | 24.15 | 31.07 | 32.63 | 26.89 | 20.21 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2028 | 11.84 | 12.13 | 9.87 | 18.87 | 24.21 | 26.31 | 30.45 | 31.23 | 26.45 | 20.13 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2029 | 6.83 | 12.52 | 13.68 | 15.78 | 22.10 | 27.31 | 34.66 | 33.94 | 29.75 | 18.66 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2030 | 7.33 | 11.08 | 10.93 | 13.26 | 21.71 | 24.10 | 34.76 | 31.95 | 26.02 | 17.84 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2031 | 8.26 | 9.19 | 11.37 | 15.83 | 20.18 | 26.70 | 32.75 | 31.10 | 26.98 | 20.12 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2032 | 10.08 | 11.14 | 12.51 | 17.88 | 19.86 | 25.41 | 31.51 | 31.25 | 27.29 | 18.07 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2033 | 7.29 | 12.14 | 10.05 | 16.38 | 22.62 | 26.61 | 31.64 | 29.85 | 26.93 | 19.76 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2034 | 10.13 | 12.40 | 12.75 | 16.85 | 21.87 | 28.31 | 31.70 | 34.92 | 25.29 | 18.35 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2035 | 6.96 | 9.51 | 13.04 | 15.51 | 20.62 | 24.83 | 33.40 | 33.21 | 27.51 | 17.65 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2036 | 10.77 | 8.60 | 13.25 | 16.50 | 24.12 | 25.56 | 32.38 | 33.76 | 26.17 | 20.91 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2037 | 7.89 | 9.67 | 16.00 | 18.00 | 22.61 | 23.51 | 32.87 | 34.99 | 29.28 | 18.95 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2038 | 6.18 | 8.73 | 14.94 | 16.12 | 20.54 | 25.86 | 36.58 | 32.52 | 26.66 | 19.27 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2039 | 7.20 | 5.92 | 16.23 | 17.45 | 23.54 | 26.24 | 30.69 | 33.48 | 29.02 | 20.06 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2040 | 4.62 | 9.90 | 14.37 | 15.29 | 21.02 | 25.65 | 34.33 | 30.32 | 24.95 | 19.06 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2041 | 8.64 | 8.32 | 12.96 | 18.25 | 23.00 | 27.76 | 31.91 | 32.95 | 24.74 | 19.15 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2042 | 12.45 | 10.28 | 15.57 | 18.52 | 21.94 | 26.70 | 32.92 | 32.63 | 29.65 | 18.50 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2043 | 8.92 | 8.97 | 11.42 | 19.15 | 19.46 | 28.01 | 31.17 | 32.69 | 25.28 | 18.73 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2044 | 8.23 | 9.96 | 12.20 | 15.89 | 25.25 | 25.01 | 34.19 | 32.81 | 26.94 | 20.02 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2045 | 8.13 | 13.35 | 12.41 | 14.17 | 23.60 | 25.04 | 33.26 | 33.11 | 26.29 | 20.37 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2046 | 7.64 | 8.42 | 15.87 | 19.36 | 22.96 | 25.14 | 32.33 | 33.30 | 27.24 | 19.50 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2047 | 7.13 | 9.35 | 14.03 | 15.31 | 22.49 | 27.68 | 32.39 | 30.93 | 26.73 | 19.59 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2048 | 7.41 | 9.01 | 11.36 | 18.09 | 23.18 | 27.91 | 33.73 | 32.59 | 27.49 | 21.91 |
| ACCESS-CM2 | r1i1p1f1 | ssp245 | Central | tasmax | 2049 | 5.68 | 10.25 | 13.21 | 18.02 | 21.14 | 26.94 | 32.58 | 30.31 | 29.80 | 21.70 |

… (9,221 more rows and more columns in the original file)

## loca2\_readme.txt

[Open the file](inputs/loca2_readme.txt) · text, 1 KB

```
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
```

## member\_meters\_2025.xlsx

[Open the file](inputs/member_meters_2025.xlsx) · Excel workbook, 7 KB

**Sheet: Meters**

| Tamarack Power Cooperative - member meter counts and retail energy |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From member Form 7 returns, year-end. Compiled 11 March 2026, M. Jordan |   |   |   |   |   |   |   |
| Mbr no. | Member / district | Planning region | Residential meters YE 2021 | Residential meters YE 2025 | Non-residential meters YE 2025 | Retail sales 2025, MWh | Remarks |
| 01 | Salmonberry Electric Cooperative | Coast | 8205 | 8470 | 1390 | 168400 |   |
| 02 | Tidewater Lights Cooperative | Coast | 6890 | 7160 | 1120 | 139700 |   |
| 05 | Calapooia Rural Electric - Lobster Valley district | Coast | 2845 | 2980 | 310 | 47900 | West of the summit; rest of the system is in Valley |
| 05 | Calapooia Rural Electric - main system | Valley | 17320 | 17995 | 2760 | 351200 |   |
| 06 | Row River Electric Cooperative | Valley | 11480 | 12110 | 1985 | 229800 |   |
| 08 | Mohawk &amp; Fall Creek Electric Cooperative | Valley | 11050 | 11625 | 1540 | 214600 |   |
| 09 | Ochoco Foothills Electric Cooperative | Central Oregon | 15260 | 17840 | 2710 | 346900 |   |
| 10 | Juniper Flat Electric Cooperative | Central Oregon | 11190 | 12730 | 2075 | 247300 |   |
| 11 | Paulina Marsh Electric Cooperative | Central Oregon | 6760 | 7390 | 1240 | 171500 | Joined 2016 |
| 12 | Butter Creek Electric Cooperative | Columbia Plateau | 12370 | 13260 | 2890 | 498200 | Irrigation accounts listed under non-residential |
| 14 | Lower Echo Rural Electric Association | Columbia Plateau | 8100 | 8620 | 1960 | 331700 | Irrigation accounts listed under non-residential |
|   | Total |   | 111470 | 120180 | 19980 | 2747200 |   |

## station\_daily\_1991-2020.csv

[Open the file](inputs/station_daily_1991-2020.csv) · CSV table, 374 KB

| DATE | COAST\_TMAX | COAST\_TMIN | VALLEY\_TMAX | VALLEY\_TMIN | CENTRAL\_TMAX | CENTRAL\_TMIN | PLATEAU\_TMAX | PLATEAU\_TMIN |
|---|---|---|---|---|---|---|---|---|
| 1991-01-01 | 50 | 38 | 45 | 34 | 42 | 23 | 40 | 27 |
| 1991-01-02 | 51 | 36 | 39 | 36 | 47 | 24 | 39 | 26 |
| 1991-01-03 | 44 | 26 | 33 | 24 | 43 | 23 | 39 | 32 |
| 1991-01-04 | 43 | 30 | 37 | 29 | 40 | 21 | 36 | 21 |
| 1991-01-05 | 45 | 33 | 43 | 34 | 44 | 20 | 40 | 27 |
| 1991-01-06 | 49 | 37 | 43 | 27 | 43 | 24 | 39 | 27 |
| 1991-01-07 | 43 | 34 | 33 | 17 | 28 | 9 | 34 | 21 |
| 1991-01-08 | 41 | 31 | 37 | 26 | 28 | 4 | 28 | 17 |
| 1991-01-09 | 48 | 40 | 41 | 30 | 34 | 16 | 37 | 26 |
| 1991-01-10 | 49 | 38 | 41 | 33 | 36 | 15 | 31 | 18 |
| 1991-01-11 | 49 | 39 | 44 | 31 | 41 | 22 | 29 | 15 |
| 1991-01-12 | 42 | 32 | 41 | 30 | 38 | 17 | 22 | 4 |
| 1991-01-13 | 51 | 40 | 47 | 40 | 43 | 20 | 27 | 12 |
| 1991-01-14 | 48 | 37 | 44 | 37 | 34 | 14 | 29 | 10 |
| 1991-01-15 | 42 | 28 | 39 | 23 | 35 | 16 | 24 | 7 |
| 1991-01-16 | 47 | 34 | 46 | 32 | 39 | 17 | 40 | 25 |
| 1991-01-17 | 45 | 35 | 47 | 34 | 45 | 26 | 50 | 33 |
| 1991-01-18 | 49 | 34 | 46 | 35 | 46 | 28 | 46 | 29 |
| 1991-01-19 | 52 | 43 | 46 | 36 | 44 | 26 | 39 | 24 |
| 1991-01-20 | 49 | 41 | 45 | 30 | 48 | 27 | 31 | 15 |
| 1991-01-21 | 53 | 40 | 45 | 33 | 47 | 23 | 31 | 21 |
| 1991-01-22 | 54 | 43 | 48 | 36 | 41 | 23 | 39 | 21 |
| 1991-01-23 | 55 | 39 | 50 | 39 | 40 | 19 | 38 | 23 |
| 1991-01-24 | 55 | 41 | 47 | 33 | 40 | 19 | 42 | 26 |
| 1991-01-25 | 53 | 41 | 52 | 37 | 44 | 26 | 47 | 34 |
| 1991-01-26 | 50 | 38 | 46 | 34 | 45 | 25 | 45 | 27 |
| 1991-01-27 | 47 | 32 | 48 | 38 | 41 | 20 | 42 | 30 |
| 1991-01-28 | 54 | 36 | 51 | 40 | 39 | 15 | 43 | 32 |
| 1991-01-29 | 50 | 34 | 56 | 38 | 46 | 24 | 47 | 30 |
| 1991-01-30 | 42 | 27 | 43 | 31 | 24 | 1 | 40 | 19 |
| 1991-01-31 | 42 | 29 | 40 | 26 | 31 | 13 | 37 | 18 |
| 1991-02-01 | 50 | 37 | 46 | 30 | 46 | 30 | 45 | 26 |
| 1991-02-02 | 51 | 42 | 47 | 33 | 39 | 20 | 49 | 33 |
| 1991-02-03 | 47 | 36 | 49 | 33 | 40 | 16 | 43 | 27 |
| 1991-02-04 | 47 | 33 | 48 | 33 | 34 | 12 | 33 | 21 |
| 1991-02-05 | 45 | 33 | 44 | 24 | 27 | 6 | 20 | 5 |
| 1991-02-06 | 48 | 34 | 37 | 21 | 27 | 8 | 22 | 7 |
| 1991-02-07 | 49 | 39 | 35 | 16 | 33 | 11 | 30 | 15 |
| 1991-02-08 | 48 | 30 | 32 | 17 | 35 | 15 | 33 | 21 |
| 1991-02-09 | 51 | 35 | 39 | 20 | 44 | 22 | 36 | 20 |
| 1991-02-10 | 51 | 39 | 41 | 28 | 39 | 18 | 44 | 33 |
| 1991-02-11 | 54 | 36 | 45 | 27 | 29 | 6 | 48 | 32 |
| 1991-02-12 | 51 | 30 | 49 | 31 | 38 | 18 | 33 | 21 |
| 1991-02-13 |   |   | 47 | 29 | 36 | 8 | 24 | 4 |
| 1991-02-14 | 52 | 36 | 54 | 35 | 44 | 19 | 42 | 23 |
| 1991-02-15 | 44 | 29 | 47 | 34 | 51 | 28 | 38 | 20 |
| 1991-02-16 | 44 | 29 | 47 | 32 | 43 | 21 | 43 | 25 |
| 1991-02-17 | 52 | 33 | 50 | 34 | 42 | 22 | 49 | 31 |
| 1991-02-18 | 49 | 35 | 54 | 35 | 40 | 24 | 48 | 32 |
| 1991-02-19 | 50 | 35 | 53 | 34 | 41 | 19 | 48 | 34 |
| 1991-02-20 | 50 | 36 | 52 | 34 | 40 | 20 | 42 | 30 |
| 1991-02-21 | 53 | 37 | 51 | 34 | 37 | 16 | 39 | 25 |
| 1991-02-22 | 53 | 34 | 54 | 36 | 41 | 21 | 51 | 32 |
| 1991-02-23 | 53 | 36 | 49 | 35 | 47 | 23 | 39 | 20 |
| 1991-02-24 | 45 | 32 | 49 | 34 | 38 | 19 | 37 | 19 |
| 1991-02-25 | 51 | 36 | 48 | 32 | 39 | 17 | 44 | 25 |
| 1991-02-26 | 50 | 32 | 48 | 26 | 22 | -2 | 46 |   |
| 1991-02-27 | 53 | 41 | 55 | 33 | 41 | 20 | 49 | 30 |
| 1991-02-28 | 50 | 40 | 53 | 35 | 48 | 24 | 50 | 30 |

… (10,899 more rows in the original file)

## weather\_normals\_2022plan.xlsx

[Open the file](inputs/weather_normals_2022plan.xlsx) · Excel workbook, 9 KB

**Sheet: Monthly**

| Region | Month | HDD65 | CDD65 |
|---|---|---|---|
| Coast | 1 | 640 | 0 |
| Coast | 2 | 563 | 0 |
| Coast | 3 | 601 | 0 |
| Coast | 4 | 499 | 0 |
| Coast | 5 | 402 | 0 |
| Coast | 6 | 286 | 1 |
| Coast | 7 | 231 | 3 |
| Coast | 8 | 217 | 4 |
| Coast | 9 | 248 | 4 |
| Coast | 10 | 379 | 1 |
| Coast | 11 | 534 | 0 |
| Coast | 12 | 689 | 0 |
| Valley | 1 | 746 | 0 |
| Valley | 2 | 612 | 0 |
| Valley | 3 | 573 | 0 |
| Valley | 4 | 458 | 0 |
| Valley | 5 | 286 | 4 |
| Valley | 6 | 150 | 30 |
| Valley | 7 | 46 | 122 |
| Valley | 8 | 45 | 118 |
| Valley | 9 | 137 | 42 |
| Valley | 10 | 379 | 2 |
| Valley | 11 | 610 | 0 |
| Valley | 12 | 762 | 0 |
| Central Oregon | 1 | 999 | 0 |
| Central Oregon | 2 | 844 | 0 |
| Central Oregon | 3 | 775 | 0 |
| Central Oregon | 4 | 626 | 0 |
| Central Oregon | 5 | 418 | 4 |
| Central Oregon | 6 | 227 | 24 |
| Central Oregon | 7 | 56 | 127 |
| Central Oregon | 8 | 75 | 104 |
| Central Oregon | 9 | 246 | 25 |
| Central Oregon | 10 | 538 | 1 |
| Central Oregon | 11 | 815 | 0 |
| Central Oregon | 12 | 1051 | 0 |
| Columbia Plateau | 1 | 958 | 0 |
| Columbia Plateau | 2 | 750 | 0 |
| Columbia Plateau | 3 | 609 | 0 |
| Columbia Plateau | 4 | 438 | 2 |
| Columbia Plateau | 5 | 212 | 28 |
| Columbia Plateau | 6 | 70 | 118 |
| Columbia Plateau | 7 | 11 | 291 |
| Columbia Plateau | 8 | 20 | 260 |
| Columbia Plateau | 9 | 116 | 91 |
| Columbia Plateau | 10 | 417 | 5 |
| Columbia Plateau | 11 | 713 | 0 |
| Columbia Plateau | 12 | 982 | 0 |
| System | 1 | 843 | 0 |
| System | 2 | 699 | 0 |
| System | 3 | 644 | 0 |
| System | 4 | 511 | 1 |
| System | 5 | 330 | 8 |
| System | 6 | 180 | 40 |
| System | 7 | 72 | 135 |
| System | 8 | 77 | 122 |
| System | 9 | 183 | 40 |
| System | 10 | 433 | 2 |
| System | 11 | 678 | 0 |

… (1 more rows in the original file)

**Sheet: Annual**

| Region | HDD65 | CDD65 |
|---|---|---|
| Coast | 5292 | 14 |
| Valley | 4804 | 318 |
| Central Oregon | 6668 | 285 |
| Columbia Plateau | 5296 | 795 |
| System | 5528 | 347 |

**Sheet: Peak day**

| Region | Coldest day, 1-in-2 | Coldest day, 1-in-10 | Hottest day, 1-in-2 | Hottest day, 1-in-10 |
|---|---|---|---|---|
| Coast | 30 | 25.4 | 69.5 | 74.1 |
| Valley | 21.5 | 15.3 | 80.3 | 83 |
| Central Oregon | 6 | -6.1 | 81.3 | 85.1 |
| Columbia Plateau | 6.5 | -1.6 | 88.3 | 92 |
| Daily mean temperature, °F |   |   |   |   |

**Sheet: Notes**

- Tamarack Power Cooperative - weather normals for the 2022 Resource Plan
- Basis: station record 1991-2020, no adjustment for warming. Method per PP-04.
- System rows weighted by residential meters at year-end 2021.
- Monthly values are rounded; annual values are summed before rounding and can differ from the sum of the months by a unit or two.
- Monthly tab is read by the load forecast model (one row per region and month, months as 1-12).
- Prepared by L. Daniels, 14 Feb 2022. Checked S. Brooks, 17 Feb 2022.
