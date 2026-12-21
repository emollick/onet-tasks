EWR PLATFORM DATA - FIELD DESCRIPTIONS
Betty Garza, Hydrometeorology data desk          rev 6, 4 June 2026
----------------------------------------------------------------------

1. EWR_PLAT_flux30_*.dat      (two files, TOA5, comma separated)
   Straight off the logger. Time stamp is the END of the 30-minute block,
   Pacific Standard Time all year. Missing = "NAN". No gap filling.
   The second file starts when the main program was switched to the second
   gas analyzer. Units are in the third header line of each file.

   w_Ts_cov    covariance of vertical wind and sonic temperature
   w_H2O_cov   covariance of vertical wind and the water vapor signal, in the
               units the analyzer puts out
   Hs_online   sensible heat flux worked out on the logger from w_Ts_cov
   LE_online   latent heat flux worked out on the logger from w_H2O_cov
               (latent heat from air temperature). Feeds the web dashboard.
   ustar       friction velocity
   WS, WD      mean wind speed, and direction the wind is FROM, 3.2 m above
               water, from the sonic
   Ta, RH      3.0 m above water, aspirated shield
   Press       station pressure
   Tsfc_IRT    water surface temperature, infrared, corrected for emissivity
               and reflected sky
   SW_in/out   shortwave, down and up, over water, 4-component radiometer
   LW_in/out   longwave, down and up, corrected for body temperature
   Rain        tipping bucket
   diag_irga   0 = good; anything else and w_H2O_cov is set to NAN

   Processing on the logger is block averaging, double coordinate rotation
   and lag removal. Nothing else is applied to the covariances.
   Fluxes are positive upward (away from the water).

2. EWR_thermistor_daily_mean.csv
   Daily mean water temperature (degC) at 16 depths below the surface, string
   hung in 47 m of water 60 m east of the platform. Midnight to midnight PST.
   Bath-checked +/- 0.05 degC. No missing days.

3. EWR_reservoir_operations.xlsx
   Area-capacity table, monthly inflow, release and their temperatures. From
   Angela Reed, Reservoir Operations.

4. EWR_shore_station_monthly.csv
   Boat ramp station: monthly mean temperature, humidity, 2 m wind,
   precipitation, and Class A pan total (observer read daily, rain added back).

5. IRGA_side_by_side_Apr2025.xlsx
   Both gas analyzers running together, from Jerry Haddad.

6. EWR_platform_station_description.pdf
   Site, instruments and service log.

Reporting years used by River Operations: 1 April to 31 March.
