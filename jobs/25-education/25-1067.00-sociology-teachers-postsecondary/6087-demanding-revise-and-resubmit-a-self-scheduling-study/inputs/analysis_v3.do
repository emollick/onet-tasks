* analysis_v3.do
* Choosing to Stay (Lee, Stevens, Webb)  JWIL submission, May 2026
* E. Stevens, 2026-04-28. Stata 17.
* Runs Tables 1-3.

clear all
set more off
cd "S:\SRCHP\SBS\Lee_selfsched\analysis"

* ---- unit file ----
import excel using "unit_file.xlsx", sheet("Units") cellrange(A3:K27) firstrow clear
gen byte selfsched = self_scheduling == "Y"
keep unit_id facility selfsched
save tmp_units, replace

* ---- personnel roster: job class, shift, hire date ----
import excel using "hr_extract_HRX-25-0611.xlsx", sheet("Roster") firstrow clear
gen years = (td(02jun2024) - hire_date) / 365.25
gen byte night = shift == "Night"
gen byte jobcat = 1 if job_class == "CNA/LPN"
replace jobcat = 2 if job_class == "RN"
replace jobcat = 3 if job_class == "Support"
replace jobcat = 4 if job_class == "Tech/Therapist"
keep study_id years night jobcat
save tmp_roster, replace

* ---- survey ----
import delimited using "panel_survey_w1w2.csv", clear varnames(1)
merge m:1 unit_id using tmp_units, nogen assert(match)
merge 1:1 study_id using tmp_roster, nogen assert(match)

gen byte leave1 = inlist(intent_w1, 4, 5)
gen byte leave2 = inlist(intent_w2, 4, 5) if !missing(intent_w2)
gen byte nonwhite = race_eth != "White"

* panel respondents only
keep if w2_complete == 1
drop if missing(leave2)

global X i.leave1 age i.female i.nonwhite i.child_u18 ib1.jobcat i.night years

* ---- Table 1 ----
tabstat leave1 leave2 schedctl_w1 schedctl_w2 age female nonwhite child_u18 years night, by(selfsched) stat(mean sd n)
tab jobcat selfsched, col

* ---- Table 2 ----
logit leave2 i.selfsched $X, or
estimates store m1
logit leave2 i.selfsched c.schedctl_w2 $X, or
estimates store m2
* share explained = 1 - b(m2)/b(m1)
estimates restore m1
scalar b1 = _b[1.selfsched]
estimates restore m2
scalar b2 = _b[1.selfsched]
display "share explained = " 1 - b2/b1

* ---- Table 3 ----
logit leave2 i.selfsched i.leave1 age i.nonwhite i.child_u18 ib1.jobcat i.night years if female == 1, or
logit leave2 i.selfsched i.leave1 age i.nonwhite i.child_u18 ib1.jobcat i.night years if female == 0, or

exit
