* analysis_v1.do
* Paying for Nights, JAHLE submission, January 2026
* R. Lopez. Last run January 14, 2026, Stata 18
* Needs: reghdfe, ftools, coefplot
version 18
clear all
set more off

* ---------------------------------------------------------------- load
import delimited using "rn_unit_quarter_panel_2020Q3_2025Q3.csv", clear varnames(1)
encode unit_id, gen(unit)
encode service_line, gen(sline)
gen qdate = quarterly(quarter, "YQ")
format qdate %tq
xtset unit qdate

* ---------------------------------------------------------------- outcome
gen sep_rate = 100 * departures / hc_avg
gen ln_sep1  = ln(1 + sep_rate)
gen ln_sep   = ln(sep_rate)          // missing when departures == 0
count if departures == 0             // 208 of 3,887

* ---------------------------------------------------------------- go-live quarter and event time
bysort unit: egen golive = min(cond(spp_live == 1, qdate, .))
gen evt = qdate - golive             // missing if never live
gen byte treated = !missing(golive)

* ---------------------------------------------------------------- Table 1
preserve
keep if qdate < tq(2023q1)
gen elig_share = elig_hours / paid_hours
tabstat hc_avg, by(treated) stat(mean n)
tabstat sep_rate [aw=hc_avg], by(treated) stat(mean)
tabstat base_rate elig_share [aw=paid_hours], by(treated) stat(mean)
restore

* ---------------------------------------------------------------- Table 2
reghdfe ln_sep1 spp_live,               absorb(unit qdate)       vce(cluster unit)
reghdfe ln_sep1 spp_live [aw=hc_avg],   absorb(unit qdate)       vce(cluster unit)   // preferred
scalar b_main = _b[spp_live]
reghdfe ln_sep1 spp_live [aw=hc_avg],   absorb(unit sline#qdate) vce(cluster unit)
reghdfe ln_sep  spp_live [aw=hc_avg],   absorb(unit qdate)       vce(cluster unit)

* ---------------------------------------------------------------- Table 3
reghdfe ln_sep1 i.sline#c.spp_live [aw=hc_avg], absorb(unit qdate) vce(cluster unit)
testparm i.sline#c.spp_live, equal

* ---------------------------------------------------------------- Section 5.3 checks
reghdfe ln_sep1 spp_live [aw=hc_avg] if qdate >= tq(2021q3), absorb(unit qdate) vce(cluster unit)
bysort unit: gen nq = _N
reghdfe ln_sep1 spp_live [aw=hc_avg] if nq == 21,            absorb(unit qdate) vce(cluster unit)
reghdfe ln_sep1 spp_live [aw=hc_avg] if golive != tq(2023q4), absorb(unit qdate) vce(cluster unit)
levelsof hospital, local(hs)
foreach h of local hs {
    reghdfe ln_sep1 spp_live [aw=hc_avg] if hospital != "`h'", absorb(unit qdate) vce(cluster unit)
}

* ---------------------------------------------------------------- Figure 2
gen byte L5 = treated & evt <= -5
forvalues k = 4(-1)2 {
    gen byte L`k' = treated & evt == -`k'
}
forvalues k = 0/7 {
    gen byte F`k' = treated & evt == `k'
}
gen byte F8 = treated & evt >= 8 & !missing(evt)
reghdfe ln_sep1 L5 L4 L3 L2 F0-F8 [aw=hc_avg], absorb(unit qdate) vce(cluster unit)
coefplot, keep(L4 L3 L2 F*) vertical yline(0)

* ---------------------------------------------------------------- Section 5.4
display "elasticity = " b_main / ln(8/3)

* ---------------------------------------------------------------- Table 4
summarize departures if spp_live == 1
scalar obs = r(sum)
scalar avoided = obs * (exp(-b_main) - 1)
scalar saving = avoided * 56300
gen prem = 5 * elig_hours * 1.0765 if spp_live == 1
summarize prem
scalar cost = r(sum)
display "avoided = " avoided "  saving = " saving "  cost = " cost "  net = " saving - cost
