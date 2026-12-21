Astrid,

The SIM-4127 package is complete: memo, results workbook, model zip, and a one-page deviation request Jeanette can send to Isabella Perkins.

**Release CAL_B with these rates:**

| Rate | Value |
|---|---|
| PNET_UP | 45 kW/s |
| PNET_DN | 75 kW/s |
| N_DN | 10 krpm/s |
| BPV_CL | 1.0 deg/s |

- **Limits:** this set meets every section 4 limit and 5.2 (falling response), at both depots, at beginning of life and at 20,000 h.
- **Virginia's rates cannot go out:** at Charlotte they push the compressor past the surge line on 16 Route 9 tip-outs. They also miss 5.2, at 1.44 s against 1.0 s.
- **CAL_A and CAL_C both fail at Aurora:** CAL_A misses surge margin and discharge temperature at any rates. CAL_C misses outlet humidity, at 84.3 % against 90 %.
- **5.1 (rising response) cannot be met:** the best I can support is 1.6 s against 1.0 s. Cathode lambda at Aurora at 20,000 h sets it.

**Before it goes to Palisade**
1. **The lambda margin is thin:** 0.042 against a model error of 0.037. At 50 kW/s the response would be 1.44 s, but the margin would be smaller than the error.
2. **Low barometer at Aurora:** 2 kPa below standard pressure takes lambda to 1.59, under the limit. PNET_UP 40 would hold it, at 1.8 s. The ICD does not ask for this case, but you and Jeanette should decide on it before the request goes out.
3. **Outlet humidity has no test behind it:** neither run measured it, so 4.7 rests on the humidifier supplier's table.

**Checks**
- The zip, run from a clean folder, reproduces the workbook exactly in 6 to 10 minutes.
- `output/` already held a draft of this package. I checked it, corrected it and replaced it.
- I also wrote a second model with a different structure, in `crosscheck/` in the zip. It gives the same lambda (1.64) and supports the same decisions. Surge depth depends more on the model: with Virginia's rates, −12 % and 14 tip-outs against −20 % and 16. These figures are not in the workbook.

**Assumptions:** the humidity for R-0611 and the exhaust gas property are assumed and marked in the workbook. Rotor inertia and humidifier wet-side temperature were fitted to the test data.

**To fill in:** the memo's "From" line and the date on the deviation request are blank.
