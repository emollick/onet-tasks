SCENARIO SET CONOWAGO-0417
Ethan Lane, Market Risk, LHES, 17 April 2026

File         scenario_paths_2026-04-17.csv
Size         500 paths x 21 months (April 2026 to December 2027), equal weight
Units        power $/MWh, gas $/MMBtu, rgga $/short ton, monthly averages

Columns
  path, month
  westhub_onpk, westhub_offpk    PJM West Hub
  tetco_m3, tetco_m2             gas
  rgga                           allowance, monthly average of nearest December future

How it was built
  1. Each factor is lognormal. Power and gas mean-revert. RGGA does not.
  2. The mean of every column in every month equals the 17 April forward mark
     to within rounding.
  3. Power and gas are correlated with each other (0.50 to 0.88).
  4. RGGA is simulated as a standalone factor. Its correlation with power and gas
     is zero in this set. The carbon-to-power link is still to be calibrated
     (ticket MR-2219). Until then the power columns do not respond to the rgga column.
  5. April is simulated from 17 April and so has little spread.

Desk convention for plant dispatch
  One decision per path, month and block (on-peak, off-peak). The plant runs the
  whole block at available capacity when the power price at the plant exceeds fuel,
  variable O&M, start cost and allowance cost. Otherwise it is off. Must-run plants
  always run. Use the same rule for tolled plants, since tollers dispatch on the
  same economics.

Paths are not daily. Do not use them for margin-call timing inside a month.
