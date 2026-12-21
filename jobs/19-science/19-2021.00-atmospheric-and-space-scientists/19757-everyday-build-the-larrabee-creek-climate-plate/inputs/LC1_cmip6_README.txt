LC1_cmip6_monthly_climatology.csv
Jean Garcia, Limber Pine Paleoclimate      12 Dec 2025

What it is
  30-year mean flow for each calendar month at Larrabee Creek gage LC-1,
  from 10 CMIP6 models, statistically downscaled and run through our
  snowmelt runoff model of the basin. Runoff is bias corrected by month so
  that each model's 1991-2020 run lands close to the LC-1 gage for 1991-2020.

Columns
  model      CMIP6 model, one realization each
  scenario   historical, ssp245 (SSP2-4.5), ssp585 (SSP5-8.5)
  period     1991-2020, 2041-2070, 2071-2100 (water years)
  month      calendar month, 1-12
  flow_cfs   mean flow for the month, cubic feet per second

Rows
  10 models x 12 months x (1 historical + 2 scenarios x 2 periods) = 600

Notes
  - February means are over 28.25 days.
  - Compare each future run with the same model's 1991-2020 run, not with
    the gage. Small biases of a percent or so are left after correction.
  - These are averages over 30 years. They say nothing about the size of
    single dry years, so please don't read drought severity off them.
  - Spread across models is not a probability range.
