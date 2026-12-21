* ---------------------------------------------------------------
* turnover_models_v4.do
* Schedule notice and turnover, hourly hotel employees
* Produces Tables 1-3 and Figure 1 of the May 2026 submission
* RR   last run 14 May 2026, Stata 18
* ---------------------------------------------------------------
clear all
set more off
import delimited "sched_notice_analytic_v4.csv", clear varnames(1)

* 462 rows = 474 returned less 12 who did not agree to record linkage

* --- exclusions -------------------------------------------------
drop if complete == 0              // 14, most attitude items blank
drop if missing(wage)              // 9, wage not returned by HR
count                              // 439

* --- scales (mean of items answered) ----------------------------
gen sup3 = 8 - sup3r               // reverse-worded item
egen support = rowmean(sup1 sup2 sup3 sup4)
egen turnint = rowmean(ti1 ti2 ti3)
alpha sup1 sup2 sup3 sup4
alpha ti1 ti2 ti3

* --- departure by 31 Mar 2026 -----------------------------------
* transfers (5) are still with the company, so 0
gen left6 = inlist(sep_code, 1, 2, 3, 4)

* --- centering --------------------------------------------------
summarize notice
gen notice_c = notice - r(mean)
summarize support
gen support_c = support - r(mean)
gen nxs = notice_c * support_c

* --- Table 1 ----------------------------------------------------
summarize turnint left6 notice support age tenure_mo wage ft
pwcorr turnint left6 notice support age tenure_mo wage ft, sig

* --- Table 2: turnover intention --------------------------------
regress turnint age tenure_mo wage ft
regress turnint age tenure_mo wage ft notice_c support_c
regress turnint age tenure_mo wage ft notice_c support_c nxs

* simple slopes at +/- 1 SD of support
summarize support_c
local sd = r(sd)
lincom notice_c - `sd'*nxs
lincom notice_c + `sd'*nxs

* --- Table 3: departure -----------------------------------------
logit left6 age tenure_mo wage ft
logit left6 age tenure_mo wage ft notice support

* --- Figure 1 drawn from the Table 2 Model 3 estimates ----------
