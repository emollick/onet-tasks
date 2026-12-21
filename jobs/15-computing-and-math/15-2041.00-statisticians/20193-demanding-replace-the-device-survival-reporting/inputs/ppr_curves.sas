/*---------------------------------------------------------------------
  ppr_curves.sas
  Product Performance Report, neurostimulation: Tables 1-4, curves
  Method: SM-0147

  v1.0  2020-01-09  S. Mitchell   first version
  v1.4  2021-09-20  S. Mitchell   Table 4, reasons for removal
  v2.0  2023-03-14  S. Mitchell   min at risk 10 -> 20 (Rev C)
  v2.2  2024-10-02  S. Mitchell   Solace added to model format
  v2.3  2025-10-20  S. Mitchell   fall 2025 run, Solace Mini added

  Reads the frozen copy made at database lock. Change the two %lets.
---------------------------------------------------------------------*/
%let cut  = '30SEP2025'd;
%let path = /biostat/ppr/2025F/frozen;

options nofmterr mprint nodate;
ods graphics on;

%macro rd(f);
  proc import datafile="&path/&f..csv" out=&f dbms=csv replace;
    guessingrows=max;
  run;
%mend;
%rd(registry_patients)
%rd(registry_devices)
%rd(registry_events)
%rd(registry_visits)
%rd(cec_decisions)
%rd(rpa_log)            /* saved as csv by hand from the lab's workbook */

proc format;
  value $mdl  'AR-3716'='Meridian 16'  'AR-3732R'='Meridian 32R'
              'AR-4116'='Solace'       'AR-4108'='Solace Mini'
              'AL-2208'='Arc-8'        'AL-2218'='Arc-8S'
              'AL-3016'='Plano-16';
  value $site 'Device not working','Unable to communicate',
              'High impedance','Lead fracture'      = 'Malfunction'
              'Battery depleted'                    = 'Normal battery depletion'
              'Infection','Pocket complication'     = 'Infection / pocket'
              'Loss of pain relief',
              'Inadequate coverage'                 = 'Inadequate pain relief'
              'Lead moved'                          = 'Lead migration'
              other                                 = 'Other';
run;

/*---- category of each event (SM-0147 4.2) --------------------------*/
proc sort data=rpa_log(where=(status='Complete')) out=rpa;
  by device_sn report_dt;
run;
data rpa; set rpa; by device_sn; if last.device_sn; keep device_sn finding_code; run;

proc sort data=cec_decisions out=cec; by event_id decision_no; run;
data cec; set cec; by event_id; if last.event_id; keep event_id category; run;

proc sql;
  create table ev as
  select e.*, r.finding_code, c.category
  from registry_events e
       left join rpa r on e.device_sn = r.device_sn
       left join cec c on e.event_id  = c.event_id
  where e.event_dt <= &cut;
quit;

data ev;
  set ev;
  length cat $24;
  code = input(compress(finding_code,'F'), ?? 3.);
  if 1 <= code < 40          then cat = 'Malfunction';
  else if code = 41          then cat = 'Normal battery depletion';
  else if category ne ' '    then cat = category;
  else                            cat = put(site_reason, $site.);
run;

/*---- last contact (4.5) --------------------------------------------*/
proc sql;
  create table contact as
  select pt_id, max(d) as last_dt format=yymmdd10. from
   (select pt_id, visit_dt as d from registry_visits   where visit_dt <= &cut
    union all
    select pt_id, event_dt as d from ev
    union all
    select pt_id, exit_dt  as d from registry_patients where . < exit_dt <= &cut)
  group by pt_id;

  create table malf as
  select device_sn, min(event_dt) as malf_dt from ev
  where cat = 'Malfunction' group by device_sn;
quit;

proc sort data=ev(where=(disposition =: 'Explanted')) out=expl;
  by device_sn event_dt;
run;
data expl;
  set expl(keep=device_sn event_dt cat rename=(event_dt=expl_dt cat=expl_cat));
  by device_sn; if first.device_sn;
run;

/*---- one row per device --------------------------------------------*/
proc sql;
  create table dev0 as
  select d.device_sn, d.component, put(d.model_no,$mdl.) as model length=14,
         d.implant_dt, p.enroll_dt, p.exit_dt, p.exit_reason,
         c.last_dt, m.malf_dt, x.expl_dt, x.expl_cat
  from registry_devices d
       inner join registry_patients p on d.pt_id = p.pt_id
       left  join contact c on d.pt_id     = c.pt_id
       left  join malf    m on d.device_sn = m.device_sn
       left  join expl    x on d.device_sn = x.device_sn
  where d.implant_dt <= &cut and p.enroll_dt <= &cut;
quit;

data dev;
  set dev0;
  length rcat $24;
  last_dt = max(last_dt, implant_dt);

  /* malfunction-free survival */
  end_dt = min(malf_dt, expl_dt, last_dt);
  fail   = (malf_dt ne . and malf_dt <= end_dt);
  t      = end_dt - implant_dt;

  /* out, or already failed, before the patient joined: site history
     only, not ours to count */
  if implant_dt < enroll_dt and end_dt <= enroll_dt then delete;

  /* removal */
  rem_dt = min(expl_dt, last_dt);
  rt     = rem_dt - implant_dt;
  if expl_dt ne . then rcat = expl_cat;
  else if exit_reason = 'Death' and . < exit_dt <= &cut then rcat = 'Patient died';
run;

proc sort data=dev; by component model; run;

/*---- Tables 1-3: malfunction-free survival -------------------------*/
%let yrs = 365.25 730.5 1095.75 1461 1826.25 2191.5 2556.75 2922
           3287.25 3652.5 4017.75 4383;

proc lifetest data=dev method=km conftype=loglog alpha=0.05
              timelist=(&yrs) reduceout outsurv=surv plots=survival(cl atrisk);
  by component model;
  time t*fail(0);
run;

proc sql;                              /* at risk and failures by year */
  create table nrisk as
  select a.component, a.model, b.timelist,
         sum(a.t >= b.timelist)                  as at_risk,
         sum(a.fail = 1 and a.t <= b.timelist)   as malfunctions,
         count(*)                                as devices
  from dev a, (select distinct timelist from surv) b
  group by a.component, a.model, b.timelist;

  create table tab123 as
  select n.component, n.model, round(n.timelist/365.25) as year,
         n.devices, n.malfunctions, n.at_risk,
         100*s.survival as surv_pct, 100*s.sdf_lcl as lcl, 100*s.sdf_ucl as ucl
  from nrisk n, surv s
  where n.component = s.component and n.model = s.model
    and n.timelist = s.timelist and n.at_risk >= 20
  order by 1, 2, 3;
quit;

/*---- Table 4: reasons for removal ----------------------------------*/
%macro t4(n, r);
  data r&n; set dev(where=(component='IPG')); hit = (rcat = "&r"); run;
  proc lifetest data=r&n method=km timelist=(&yrs) reduceout
                outsurv=o&n noprint;
    by model;
    time rt*hit(0);
  run;
  data o&n; set o&n; length reason $24;
    reason = "&r"; year = round(timelist/365.25); pct = 100*(1 - survival);
    keep model reason year pct;
  run;
%mend;
%t4(1, Malfunction)
%t4(2, Normal battery depletion)
%t4(3, Infection / pocket)
%t4(4, Inadequate pain relief)
%t4(5, Other)
%t4(6, Patient died)

data tab4; set o1-o6; run;
proc sort data=tab4; by model year; run;

/* years with fewer than 20 at risk are dropped by hand in the layout */
proc print data=tab123 noobs; format surv_pct lcl ucl 6.1; run;
proc print data=tab4   noobs; format pct 5.1; run;
