* Carver Point Economics LLC
* Headwaters retail promotion evaluation, contract C-2026-07
* estimates.do   A. Hart   last run 22 Sep 2026, Stata 18
* input: 04_market_period_panel.csv (2,600 rows)
* needs reghdfe

clear all
set more off
import delimited "04_market_period_panel.csv", clear

gen t = (fy - 2022)*13 + period
gen lnq   = ln(volume_lb)
gen lnp   = ln(avg_price_lb)
gen lnr   = ln(rice_price_lb)
gen lnqhh = ln(volume_lb/households_000)
xtset market_id t

* ---- Table 1
summarize volume_lb avg_price_lb rice_price_lb households_000 stores_reporting flight

* ---- Table 2
reghdfe lnq flight lnp lnr, absorb(market_id) vce(robust)
reghdfe lnq flight lnr,     absorb(market_id t) vce(robust)
reghdfe lnq flight lnp lnr, absorb(market_id t) vce(robust)
* column 3 goes to the return model: lift and price elasticity

* ---- Table 3
reghdfe lnqhh flight lnp lnr, absorb(market_id t) vce(robust)
reghdfe lnq flight lnp lnr [aw=households_000], absorb(market_id t) vce(robust)
reghdfe lnq flight lnp lnr if fy != 2024, absorb(market_id t) vce(robust)
reghdfe lnq flight L.flight lnp lnr, absorb(market_id t) vce(robust)

* ---- Figure 2
forvalues y = 2022/2026 {
    reghdfe lnq flight lnp lnr if fy == `y', absorb(market_id t) vce(robust)
}

* ---- Volume in flighted market-periods, for the return model
table fy if flight == 1, statistic(sum volume_lb)
