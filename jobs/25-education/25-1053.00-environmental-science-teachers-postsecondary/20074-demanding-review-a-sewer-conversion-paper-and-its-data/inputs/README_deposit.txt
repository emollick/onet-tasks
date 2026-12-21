DATA DEPOSIT FOR SW-2026-118.R1
Version 2, 6 November 2026

water_quality.csv   Monthly canal and bay chemistry, January 2021 to December 2025, 1,069 rows
  date            sampling date
  time_est        time bottle was filled, Eastern Standard Time all year
  basin, station  PB = Palmer Branch, SC = Sabal Creek, IS = Ives Slough, GR = Gratton Run, BB = bay reference
  salinity        practical salinity
  temp_c, do_mgl  water temperature (deg C), dissolved oxygen (mg/L)
  nh4_n, nox_n, tkn, tn   mg N/L.  tn = tkn + nox_n
  tp              mg P/L
  tp_qual         U = not detected, value shown is the method detection limit
                  I = between the method detection limit and the practical quantitation limit
                  blank = no qualifier
  excluded_r1     1 = left out of the analysis in the revised manuscript
  Eleven samples are missing (no access, broken bottle). See field_log.xlsx.
  BB-1 is not used in the analysis.

discharge_rain.csv  Monthly mean discharge at structure PB-S1 (m3/s) and rainfall total (inches)
isotopes.csv        Nitrate isotopes at PB-1 and PB-2, per mil
sucralose.csv       Quarterly sucralose, ng/L, one station per basin
field_log.xlsx      Crew notes, one row per basin per round. Crew initials only.
analysis.R          Script for Table 2, the mixing model and the loads
