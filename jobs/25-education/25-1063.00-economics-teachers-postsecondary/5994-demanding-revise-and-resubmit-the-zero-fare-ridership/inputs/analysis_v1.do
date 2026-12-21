* analysis_v1.do
* Zero-fare panel. Tables 1 to 3 and Figure 1 of the submission, RTER-25-0417
* M. Lockhart, 22 Sept 2025. Stata 18.0; needs reghdfe, ftools

version 18
clear all
set more off
global data "../inputs"

import delimited using "$data/panel_quarterly.csv", clear varnames(1)
encode agency_id, gen(aid)
gen tq = yq(year, quarter)
format tq %tq
xtset aid tq

gen ln_upt = ln(upt)
gen ln_pop = ln(svc_pop)

* ---------- Table 1: means, by adopter status
bysort aid: egen adopter = max(farefree)
tabstat upt vrh fare_rev unemp_rate gas_price svc_pop if tq < yq(2014,1), by(adopter) stat(mean sd) nototal

* ---------- Table 2
* col 1
reghdfe ln_upt farefree, absorb(aid tq) vce(robust)
scalar b1 = _b[farefree]
display "percent effect = " 100*(exp(b1)-1)
* col 2
reghdfe ln_upt farefree unemp_rate gas_price ln_pop, absorb(aid tq) vce(robust)
* col 3: drop 2020 Q2 to Q4
reghdfe ln_upt farefree if !inrange(tq, yq(2020,2), yq(2020,4)), absorb(aid tq) vce(robust)

* ---------- Figure 1: adopters less non-adopters, by quarter from resolution
preserve
    bysort tq: egen m0 = mean(cond(adopter==0, ln_upt, .))
    keep if adopter==1
    bysort aid (tq): egen g = min(cond(farefree==1, tq, .))
    gen e = tq - g
    gen gap = ln_upt - m0
    keep if inrange(e, -8, 12)
    bysort aid: egen base = mean(cond(e==-1, gap, .))
    replace gap = gap - base
    collapse (mean) gap, by(e)
    twoway connected gap e, xline(-0.5) ytitle("Log boardings, relative to quarter -1")
    graph export "fig1.png", replace width(1800)
restore

* ---------- Table 3: cost per added boarding, adopters pooled
import excel using "$data/adopter_finance.xlsx", sheet("Year before") cellrange(A5:K22) clear
drop if A == "Total"
rename (D E F G) (boardings hours opcost farerev)
collapse (sum) boardings hours opcost farerev
gen added = boardings*(exp(b1)-1)
gen cost_zero_fare = farerev/added
gen cost_service   = (opcost/hours) / (0.6*boardings/hours)
list
