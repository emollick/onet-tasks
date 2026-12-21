* analysis_v1.do
* Drought surcharge paper, HMWSC billing panel
* Tables 2 and 3 and Figure 1 as submitted to SAER, Nov 2025
* KR 10/28/2025   (reghdfe + ftools from SSC)

version 17
clear all
set more off

import delimited using "hmwsc_billing_panel.csv", clear varnames(1)

* ---- dates and treatment -------------------------------------------
gen ym = monthly(bill_month, "YM")
format ym %tm
gen byte moy    = month(dofm(ym))
gen byte mesa   = system == "MESA"
gen byte post   = ym >= tm(2023m6)
gen byte did    = mesa*post
gen byte summer = inrange(moy, 6, 9)

egen rt = group(route)        // 48 reading routes, M-01..M-26, V-01..V-22

* ---- sample --------------------------------------------------------
count                                   // 15,379
drop if read_type == "E"                // estimated reads, 291
drop if use_kgal == 0                   // vacant months, 171 more
count                                   // 14,917
gen lnuse = ln(use_kgal)

* household mean use over the 12 pre months (on this sample)
bysort acct_id: egen preuse = mean(cond(post == 0, use_kgal, .))

* ---- Table 2 -------------------------------------------------------
gen byte over5  = use_kgal > 5
gen byte over12 = use_kgal > 12
tabstat use_kgal over5 over12 vol_chg if post == 0, by(system) stat(mean sd n)
preserve
    bysort acct_id: keep if _n == 1
    tabstat lot_sqft yr_built, by(system) stat(mean sd n)
restore

* ---- Table 3 -------------------------------------------------------
gen mesa_summer = mesa*summer
gen did_summer  = did*summer

regress lnuse did mesa post, vce(robust)                                   // col 1
reghdfe lnuse did, absorb(acct_id ym) vce(robust)                          // col 2
display "elasticity, top block: " _b[did]/ln(9.86/5.80)
reghdfe lnuse did did_summer mesa_summer, absorb(acct_id ym) vce(robust)   // col 3

* ---- Figure 1 ------------------------------------------------------
preserve
    collapse (mean) use_kgal, by(mesa ym)
    twoway (connected use_kgal ym if mesa) (connected use_kgal ym if !mesa, lpattern(dash)), ///
        xline(760.5, lpattern(dot)) legend(order(1 "Mesa (surcharge)" 2 "Valley (frozen rates)")) ///
        ytitle("Mean use (kgal per month)") xtitle("")
    graph export "fig1.png", replace width(1240)
restore
