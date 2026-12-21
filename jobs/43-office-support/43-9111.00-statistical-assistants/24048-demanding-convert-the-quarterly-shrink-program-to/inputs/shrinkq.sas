/*=====================================================================
  SHRINKQ.SAS      Quarterly shrink estimate and inventory accrual
  Inventory Control Statistics               Author: L. Dubois  03/2009

  IN    counts_&qtr..dat      shelf counts, one line per tag (flat file)
        storemst_&qtr..csv    store master as of quarter end
        deptsales_2026.csv    quarterly retail sales, store x dept
        ratehist.csv          department rates from earlier quarters
  OUT   shrink_detail_&qtr..csv   one line per counted store x dept
        shrink_strata_&qtr..csv   frame, sample and weight by stratum
        shrink_dept_&qtr..csv     rates and accrual by department
        shrink_region_&qtr..csv   rates and accrual by region
        and the listing

  TO RUN: change QTR below, submit. Nothing else should need touching.
  After sign-off somebody adds the new department rates to ratehist.csv
  by hand.

  03/2009 LD  first version
  09/2011 LD  recounts: latest batch wins
  02/2013 LD  moved weights to the frame count, dropped the old factors
  05/2016 LD  caps at P5/P95 instead of throwing stores out
  08/2018 LD  credibility blend with the prior four quarters
  10/2018 LD  region table for the regional VPs
  04/2021 JN  paths to the Linux box
  03/2026 JN  dept 60 label, goes live in April
=====================================================================*/
options nocenter ls=132 ps=66 yearcutoff=1930 nofmterr nomprint;

%let qtr  = 2026Q1;                    /* <=== CHANGE EACH QUARTER */
%let root = /stat/invctl/shrinkq;

%include "&root./pgm/shrinkq_macros.sas";
%qdates(&qtr)

filename cnt "&root./in/counts_&qtr..dat";
filename mst "&root./in/storemst_&qtr..csv";
filename dsl "&root./in/deptsales_2026.csv";
filename hst "&root./hist/ratehist.csv";

/*---------------------------------------------------------------------
  1. Store master: stratum for every open store, and the frame count
---------------------------------------------------------------------*/
data mst;
  infile mst dsd missover firstobs=2;
  input store :$5. city :$20. state :$2. region :$2. status :$1.
        opendt :mmddyy8. lastcnt :mmddyy8. awsales :8.;
  if status='C' then delete;
  agemo = intck('month',opendt,&qend);
  if agemo < &newmo then strat='NEW';
  else strat=put(awsales,vband.);
  if lastcnt=. then lastcnt=opendt;         /* never counted before */
  format opendt lastcnt date9.;
run;
proc sort data=mst; by store; run;

proc freq data=mst noprint;
  tables strat / out=frame(keep=strat count rename=(count=_total_));
run;

/*---------------------------------------------------------------------
  2. Counts. Book and physical are at retail.
---------------------------------------------------------------------*/
data cntraw;
  infile cnt missover lrecl=80;
  input @1  store  $5.
        @7  dept   2.
        @10 tag    $4.
        @15 batch  3.
        @19 cntdt  mmddyy8.
        @28 region $2.
        @31 stat   $1.
        @33 book   10.2
        @44 phys   10.2;
  shr = book - phys;
  format cntdt date9.;
run;

/* a recounted tag comes through twice - keep the latest batch */
proc sort data=cntraw; by store dept tag descending batch; run;
proc sort data=cntraw out=cnt nodupkey; by store dept tag; run;

/* roll tags up to store x dept */
data cntsum;
  set cnt;
  by store dept;
  if stat='V' then delete;                  /* voided tag */
  if first.dept then do;
    ntag=0; tbook=0; tshr=0;
  end;
  ntag+1;
  tbook+book;
  tshr+shr;
  if last.dept then output;
  keep store dept region cntdt ntag tbook tshr;
run;

/*---------------------------------------------------------------------
  3. Put the pieces together. Shrink builds up from one count to the
     next, so the sales it is measured against have to cover the same
     stretch of weeks.
---------------------------------------------------------------------*/
data est0;
  merge cntsum(in=a)
        mst(in=b keep=store state region strat lastcnt);
  by store;
  if a and b;
  wksince = intck('week',lastcnt,cntdt);
run;

data dsales;
  infile dsl dsd missover firstobs=2;
  input qtr :$6. store :$5. dept sales :12.;
  if qtr="&qtr";
run;
proc sort data=dsales; by store dept; run;

data est1;
  merge est0(in=a) dsales(keep=store dept sales);
  by store dept;
  if a;
  cvsales = sales/&wks*wksince;
  if cvsales > 0 then pct = tshr/cvsales;
  else delete;
run;

/* pull the tails in to P5/P95, department by department */
proc means data=est1 noprint nway;
  class dept;
  var pct;
  output out=caps(drop=_type_ _freq_) p5=p5 p95=p95;
run;
proc sort data=est1; by dept store; run;
data est2;
  merge est1 caps;
  by dept;
  capped=0;
  shrink=tshr;
  if pct > p95 then do; shrink=p95*cvsales; capped=1;  end;
  if pct < p5  then do; shrink=p5*cvsales;  capped=-1; end;
run;

/*---------------------------------------------------------------------
  4. Weights
---------------------------------------------------------------------*/
proc sql;
  create table nh as
    select strat, count(distinct store) as nstores,
           sum(ntag) as ntag, sum(tshr) as tshr, sum(cvsales) as cvsales
    from est2
    group by strat
    order by strat;
  select count(distinct store) - count(distinct strat)
    into :df trimmed from est2;
quit;
data strata;
  merge nh(in=a) frame;
  by strat;
  if a;
  wt = _total_/nstores;
run;
proc sort data=est2; by strat store dept; run;
data est3;
  merge est2 strata(keep=strat wt);
  by strat;
run;

/*---------------------------------------------------------------------
  5. Estimate: chain, department, region
---------------------------------------------------------------------*/
title "Shrink estimate &qtr";
proc surveymeans data=est3 total=frame nobs mean stderr clm;
  strata strat;
  cluster store;
  weight wt;
  var shrink cvsales;
  ratio shrink / cvsales;
  domain dept region;
  ods output Ratio=rall DomainRatio=rdom;
run;

data rdept rregion;
  set rdom;
  if dept ne . then output rdept;
  else output rregion;
run;

/*---------------------------------------------------------------------
  6. Credibility blend with the prior four quarters.  Full credibility
     when the 90% interval is inside +/-10% of the rate.
---------------------------------------------------------------------*/
data hist;
  infile hst dsd missover firstobs=2;
  input qtr :$6. dept rate;
  if qtr < "&qtr";
run;
data stack;
  set hist rdept(in=c keep=dept n ratio stderr lowercl uppercl
                 rename=(ratio=rate));
  if c then qtr="&qtr";
  rate=round(rate,.00001);
run;
proc sort data=stack; by dept qtr; run;
data blend;
  set stack;
  l1=lag1(rate); l2=lag2(rate); l3=lag3(rate); l4=lag4(rate);
  if qtr="&qtr";
  prior = mean(of l1-l4);
  z     = min(1, .10*rate/(1.645*stderr));
  brate = round(z*rate + (1-z)*prior, .00001);
run;

/*---------------------------------------------------------------------
  7. Accrual on the stores that were not counted
---------------------------------------------------------------------*/
proc sql;
  create table unc as
    select s.dept, m.region, s.sales
    from dsales s, mst m
    where s.store=m.store
      and s.store not in (select store from cntsum);
  create table udept as
    select dept, sum(sales) as usales from unc group by dept;
  create table uregion as
    select region, sum(sales) as usales from unc group by region;
quit;

data deptout;
  merge blend udept end=eof;
  by dept;
  accr   = round(brate*usales, 1);
  accrhi = round((brate + tinv(.95,&df)*z*stderr)*usales, 1);
  totacc + accr;
  tothi  + accrhi;
  totus  + usales;
  if eof then call symputx('totacc',totacc);
  output;
  if eof then do;
    set rall(keep=n ratio stderr lowercl uppercl rename=(ratio=rate));
    dept=99; prior=.; z=.; brate=.;
    usales=totus; accr=totacc; accrhi=tothi;
    output;
  end;
run;

proc sort data=rregion; by region; run;
data regraw;
  merge rregion uregion end=eof;
  by region;
  raw = ratio*usales;
  totraw + raw;
  if eof then call symputx('totraw',put(totraw,best32.));
run;
data regout;
  set regraw end=eof;
  alloc = round(&totacc*raw/&totraw, 1);
  if eof then alloc = &totacc - cum;        /* last region takes the rounding */
  cum + alloc;
run;

/*---------------------------------------------------------------------
  8. Files and listing
---------------------------------------------------------------------*/
proc sort data=est3; by store dept; run;
data detail;
  set est3;
  tbook=round(tbook,.01); tshr=round(tshr,.01);
  cvsales=round(cvsales,.01); pct=round(pct,.00001); wt=round(wt,.0001);
run;
%outcsv(detail,detail,store dept state region strat wt ntag tbook tshr wksince cvsales pct capped)

data strata;
  set strata;
  tshr=round(tshr,.01); cvsales=round(cvsales,.01); wt=round(wt,.0001);
run;
%outcsv(strata,strata,strat _total_ nstores wt ntag tshr cvsales)

data deptout;
  set deptout;
  rate=round(rate,.00001);       stderr=round(stderr,.000001);
  lowercl=round(lowercl,.00001); uppercl=round(uppercl,.00001);
  prior=round(prior,.00001);     z=round(z,.0001);
run;
%outcsv(deptout,dept,dept n rate stderr lowercl uppercl prior z brate usales accr accrhi)

data regout;
  set regout;
  rate=round(ratio,.00001);      stderr=round(stderr,.000001);
  lowercl=round(lowercl,.00001); uppercl=round(uppercl,.00001);
run;
%outcsv(regout,region,region n rate stderr lowercl uppercl usales alloc)

title2 'Strata';
proc print data=strata noobs;
  var strat _total_ nstores wt ntag tshr cvsales;
run;
title2 'Departments (99 = all)';
proc print data=deptout noobs;
  var dept n rate stderr lowercl uppercl prior z brate usales accr accrhi;
  format dept dname. usales accr accrhi comma14.;
run;
title2 'Regions';
proc print data=regout noobs;
  var region n rate stderr lowercl uppercl usales alloc;
  format usales alloc comma14.;
run;
title2 'Store x department detail - first 60';
proc print data=detail(obs=60) noobs;
  var store dept state region strat wt ntag tbook tshr wksince cvsales pct capped;
run;
title;
