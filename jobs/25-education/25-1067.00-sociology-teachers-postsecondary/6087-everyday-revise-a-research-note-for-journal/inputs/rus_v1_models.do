* rus_v1_models.do
* Under One Roof - models as submitted to RUS, Feb 2026
* BR 2/11/26   data: nycbs2024_congregations.csv (codebook v1.2)
* Stata 18

version 18
clear all
import delimited using "nycbs2024_congregations.csv", clear varnames(1)

* --- missing codes ---
mvdecode attend trend pct_fb income seats founded, mv(-8 -9)
* seats is -1 for non-owners
replace seats = . if seats == -1

* --- outcome: 14 D1 items ---
egen nprog = rowtotal(pr01-pr14)

* --- hosting: C4 only asked of owners, non-owners set to 0 ---
gen hosts = host
replace hosts = 0 if host == -1
gen owns = tenure == 1

* --- controls ---
gen att100 = attend/100
gen fb10   = pct_fb/10
gen pov10  = cd_pov/10
* income: 32 DK/RF, left out for now

* --- Table 1 ---
quietly regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough
gen byte insamp = e(sample)
summarize nprog hosts owns attend att100 pct_fb cd_pov if insamp, detail
tab1 trad borough if insamp

* --- Table 2 ---
regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough

* --- H2: split at 100 ---
regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough if attend < 100
regress nprog i.hosts att100 fb10 pov10 ib2.trad ib3.borough if attend >= 100 & !missing(attend)

* tenure, n_hosted, trend, seats not used in this version
