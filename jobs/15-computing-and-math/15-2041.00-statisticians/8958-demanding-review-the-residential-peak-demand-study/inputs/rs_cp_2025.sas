/*--------------------------------------------------------------------*/
/* Program : rs_cp_2025.sas                                           */
/* Purpose : Rate RS demand at monthly system peak, calendar 2025     */
/*           Tables 2 and 3 of report LR-2026-03                      */
/* Author  : K. Novak, Load Research                                  */
/* History : 03/02/2026  adapted from rs_cp_2019.sas                  */
/*           04/14/2026  strata from test-year usage                  */
/*           05/18/2026  final run for report                         */
/*--------------------------------------------------------------------*/

libname lr "/data/loadres/rs2025";
%let z = 1.645;

/* 1. System peaks: month, date, hour ending; class energy (kWh)       */

data peaks;
  input month read_date :yymmdd10. peak_he class_kwh;
  format read_date yymmdd10.;
datalines;
 1 2025-01-22  8 219151000
 2 2025-02-20  8 191803000
 3 2025-03-06  8 150081000
 4 2025-04-09  8 115676000
 5 2025-05-15 18 117091000
 6 2025-06-24 18 147807000
 7 2025-07-29 18 176150000
 8 2025-08-18 18 169124000
 9 2025-09-04 18 132423000
10 2025-10-06 18 110207000
11 2025-11-11  8 128778000
12 2025-12-15  8 182422000
;
run;

/* 2. Site energy and usage stratum                                    */

data sites;
  set lr.site_monthly_kwh_2025;
  avgkwh = mean(of kwh01-kwh12);
  if      avgkwh <  500 then stratum = 1;
  else if avgkwh < 1000 then stratum = 2;
  else if avgkwh < 1600 then stratum = 3;
  else                       stratum = 4;
run;

data energy;                       /* one record per site and month    */
  set sites;
  array k{12} kwh01-kwh12;
  do month = 1 to 12;
    kwh = k{month};
    output;
  end;
  keep site_id stratum month kwh;
run;

/* 3. Demand at the peak hour                                          */

proc sql;
  create table iv as
  select a.*, b.month, b.peak_he
  from lr.peak_day_intervals_2025 a, peaks b
  where a.read_date = b.read_date;
quit;

data cp;
  set iv;
  array h{24} h01-h24;
  kw = h{peak_he};
  if kw > 0;                       /* zero = failed read, drop         */
  keep site_id month kw;
run;

/* 4. Expansion weights: population over sample, by stratum            */

data popn;
  input stratum popn @@;
datalines;
1 16226  2 38901  3 39459  4 26436
;
run;

proc sql;
  create table d1 as
  select c.site_id, c.month, c.kw, e.kwh, e.stratum
  from cp c, energy e
  where c.site_id = e.site_id and c.month = e.month;

  create table d2 as
  select d1.*, p.popn, count(*) as n, p.popn / count(*) as w
  from d1, popn p
  where d1.stratum = p.stratum
  group by d1.month, d1.stratum;

/* 5. Combined ratio, kW at peak per kWh of monthly energy             */

  create table ratio as
  select month, sum(w*kw) / sum(w*kwh) as r, sum(w*kwh) as xhat
  from d2
  group by month;

  create table d3 as
  select d2.*, ratio.r, ratio.xhat, d2.kw - ratio.r*d2.kwh as e
  from d2, ratio
  where d2.month = ratio.month;

/* 6. Variance of the ratio, stratified random sampling                */

  create table vh as
  select month, stratum, max(r) as r, max(xhat) as xhat,
         max(popn)**2 * (1 - count(*)/max(popn)) * var(e) / count(*) as vh
  from d3
  group by month, stratum;

  create table se as
  select month, max(r) as r, sqrt(sum(vh)) / max(xhat) as se_r
  from vh
  group by month;

  create table table2 as
  select s.month, p.read_date, p.peak_he,
         s.r * p.class_kwh / 1000     as cp_mw,
         s.se_r * p.class_kwh / 1000  as se_mw,
         100 * &z * s.se_r / s.r      as rel_prec
  from se s, peaks p
  where s.month = p.month
  order by s.month;

/* 7. Twelve-month average                                             */

  create table table3 as
  select mean(cp_mw)                                    as cp12_mw,
         sqrt(sum(se_mw**2)) / 12                       as se12_mw,
         100 * &z * (sqrt(sum(se_mw**2)) / 12) / mean(cp_mw)
                                                        as rel_prec12
  from table2;
quit;

proc print data=table2 noobs; format cp_mw se_mw 8.1 rel_prec 6.1; run;
proc print data=table3 noobs; format cp12_mw se12_mw 8.1 rel_prec12 6.1; run;
