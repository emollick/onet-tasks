EASTERN WOODLANDS DROUGHT ATLAS (EWDA), VERSION 2.1
Release notes and file description                           19 August 2024
===========================================================================

1. CONTENTS
   Gridded June-August (JJA) Palmer Drought Severity Index, one value per
   cell per year, 0.5 x 0.5 degree. Coordinates are cell centres. Values are
   stored as 16-bit integers; multiply by 0.01. Water cells are -32768.
   NetCDF-3 (classic). The northeast subset has 26 columns, 15 rows and
   606 years, 1400 to 2005 CE.

2. SIGN CONVENTION
   Negative is dry. Customary classes: -2.0 to -2.9 moderate, -3.0 to -3.9
   severe, -4.0 and below extreme; positive classes mirror these.

3. INSTRUMENTAL TARGET
   ERCA gridded JJA PDSI (v3 at the time of calibration; v4 agrees with v3
   to within 0.01 over 1895-2005). Potential evapotranspiration is from the
   Thornthwaite (1948) method. Index calibration period 1931-1990.

4. METHOD
   Point-by-point principal-components regression. For each cell the
   candidate predictors are the standardized ring-width chronologies within
   450 km of the cell centre. If fewer than five are available for a given
   year the radius is widened in 50 km steps until five are found.
   Calibration 1928-1978. Verification 1900-1927.

   Regressions are re-estimated each time a chronology drops out going back
   in time, so that each cell is a sequence of nested models. Regression
   output is released as estimated; nests are joined without adjustment.

5. VERIFICATION STATISTICS
   rsq_cal, re_ver, ce_ver and rmse_ver in the data file are those of the
   1900 nest at each cell (the full network). Statistics for earlier nests
   were not archived in v2.1. The chronologies, with their start years and
   the number of series through time, are in the network workbook.

6. PERIOD OF RECORD
   1400-1978   regression estimates
   1979-2005   ERCA v3 instrumental JJA PDSI, appended so that users have a
               continuous file to the year of release of v2.0. Many sites
               were last cored in the late 1970s and 1980s and have not
               been updated.

7. CHANGES SINCE v2.0 (2015)
   - Added sites HMP, JEW, PKM and SCH.
   - Corrected the land mask at Long Island and Cape Cod.
   - Corrected the year label of the Que. site LDT, which was one year late
     before 1612. No change to values after 1612.
   - v2.0 was distributed from 1500; v2.1 is distributed from 1400.

8. CITATION
   EWDA Project (2024). Eastern Woodlands Drought Atlas, version 2.1.
   Dataset, release 19 August 2024.

9. CONTACT
   Data desk, EWDA Project. Please quote file name and version.
