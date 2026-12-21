/*--------------------------------------------------------------------
  PROGRAM   : mort14.sas
  STUDY     : 2208  Haldane foundry mortality cohort
  PURPOSE   : SMRs for the 2014 report, follow-up 1960-2009
              (Table 3 = by cause, Table 4 = lung cancer by silica)
  AUTHOR    : C. Hunter
  SAS       : 9.4
  RUN TIME  : about 35 min (day loop in step 5)
  HISTORY   : 11MAR2014  first version
              02APR2014  sup. records in work history now closed off
              29APR2014  IHD, pneumoconiosis rows added to table 3
              14MAY2014  final for report GLF-R-14-03
  INPUT     : in/personnel.csv  in/workhist.csv  in/vitalstat.csv
              fdy.jem, fdy.rates  (loaded by loadref.sas; rates has
              AGELO = first year of age group, PERLO = first year of
              period, RATE per 100,000)
--------------------------------------------------------------------*/
options nocenter ls=120 ps=60 msglevel=i;
%let root    = /trust/studies/2208/y2014;
libname fdy "&root/sasdata";

%let startfu = '01JAN1960'd;
%let endfu   = '31DEC2009'd;
%let hirelim = '01JAN1985'd;
%let mindays = 365;
%let lagyr   = 15;

/* 1. read ----------------------------------------------------------*/
data pers;
  infile "&root/in/personnel.csv" dsd firstobs=2 truncover;
  length studyid $6 plant $1 ssnkey $10 dob 8 sex $1 race $1
         hire term 8 addr_st $2;
  informat dob hire term date9.;
  format   dob hire term date9.;
  input studyid plant ssnkey dob sex race hire term addr_st;
  if race='U' then race='W';            /* unknown race = white */
run;

data wh;
  infile "&root/in/workhist.csv" dsd firstobs=2 truncover;
  length studyid $6 seq 8 dept $3 start end 8;
  informat start end date9.;
  format   start end date9.;
  input studyid seq dept start end;
run;

data vs;
  infile "&root/in/vitalstat.csv" dsd firstobs=2 truncover;
  length studyid $6 vs09 $1 vs19 $1 dod 8 ucod $5 source $8 dlo 8;
  informat dod dlo date9.;
  format   dod dlo date9.;
  input studyid vs09 vs19 dod ucod source dlo;
run;

proc sort data=pers; by studyid; run;
proc sort data=vs;   by studyid; run;
proc sort data=wh;   by studyid descending start; run;

/* 2. clean work history: a later record closes off an earlier one --*/
data jobs;
  merge wh(in=w) pers(in=p keep=studyid term);
  by studyid;
  if w and p;
  retain nextst;
  if first.studyid then nextst=.;
  if end=. then end=term;
  if nextst ne . then end=min(end,nextst-1);
  nextst=start;
  if dept in ('900','910') or end<start then delete;
  days=end-start+1;
run;

proc means data=jobs noprint nway;
  class studyid;
  var days;
  output out=emp(keep=studyid empdays) sum=empdays;
run;

/* 3. cohort and follow-up ------------------------------------------*/
data coh;
  merge pers(in=p) emp vs;
  by studyid;
  if p and hire<&hirelim and empdays>=&mindays;
  start=max(hire,&startfu);
  if      vs09='D' then stop=dod;
  else if vs09='A' then stop=&endfu;
  else                  stop=min(dlo,&endfu);
  if stop<start then delete;
  died=(vs09='D');
  expdate=intnx('year',stop,-&lagyr,'same');

  /* cause groups */
  length c3 $3;
  c3=substr(ucod,1,3);
  all =died;
  mn  =died and ('140'<=c3<='208' or c3=:'C');
  lung=died and c3 in ('162','C34');
  ihd =died and ('410'<=c3<='414' or 'I20'<=c3<='I25');
  nmrd=died and ('460'<=c3<='519' or c3=:'J');
  pneu=died and ('500'<=c3<='505' or 'J60'<=c3<='J65');
  format start stop expdate date9.;
run;

/* 4. cumulative silica, mg/m3-years --------------------------------*/
proc sql;
  create table cum as
  select c.studyid,
         sum( j.mgm3 * max(0, min(b.end,  mdy(12,31,j.yr_to), c.expdate)
                            - max(b.start,mdy(1,1,j.yr_from)) + 1) )
           / 365.25 as cumexp
  from coh c
       inner join jobs    b on b.studyid=c.studyid
       inner join fdy.jem j on j.plant=c.plant and j.dept=b.dept
                           and year(b.start)<=j.yr_to
                           and year(b.end)  >=j.yr_from
  group by c.studyid
  order by c.studyid;
quit;

data coh;
  merge coh(in=a) cum;
  by studyid;
  if a;
  if      cumexp<0.5 then expcat=1;
  else if cumexp<1.5 then expcat=2;
  else if cumexp<3.0 then expcat=3;
  else                    expcat=4;
run;

/* 5. person-years --------------------------------------------------*/
data pyv / view=pyv;
  set coh(keep=studyid sex race dob start stop expcat);
  do day=start to stop;
    age  =int(yrdif(dob,day,'AGE'));
    agelo=max(15,min(85,5*int(age/5)));
    perlo=1960+5*int((year(day)-1960)/5);
    output;
  end;
run;

proc summary data=pyv nway missing;
  class sex race agelo perlo expcat;
  output out=py(drop=_type_ rename=(_freq_=pdays));
run;

/* 6. expected ------------------------------------------------------*/
proc sql;
  create table expd as
  select r.cause, p.expcat, p.pdays/365.25 as pyr,
         p.pdays/365.25*r.rate/100000 as e
  from py p left join fdy.rates r
       on  p.sex=r.sex and p.race=r.race
       and p.agelo=r.agelo and p.perlo=r.perlo;

  create table t3e as select cause, sum(e) as expected
    from expd where cause ne ' ' group by cause;
  create table t4e as select expcat, sum(e) as expected
    from expd where cause='LUNG' group by expcat;
  create table t4py as select expcat, sum(pdays)/365.25 as pyr
    from py group by expcat;
quit;

/* 7. observed and tables -------------------------------------------*/
proc means data=coh noprint;
  var all mn lung ihd nmrd pneu;
  output out=t3o(drop=_type_ _freq_) sum=;
run;
proc transpose data=t3o out=t3o(rename=(col1=observed)) name=cause; run;
data t3o; length cause $8; set t3o; cause=upcase(cause); run;
proc sort data=t3o; by cause; run;

proc means data=coh noprint nway;
  class expcat;
  var lung;
  output out=t4o(keep=expcat observed) sum=observed;
run;

%macro smr(o,e,by,out);
  data &out;
    merge &o &e;
    by &by;
    smr=observed/expected;
    /* Byar limits */
    if observed>0 then
      lcl=observed*(1-1/(9*observed)-1.96/(3*sqrt(observed)))**3/expected;
    else lcl=0;
    ucl=(observed+1)*(1-1/(9*(observed+1))
         +1.96/(3*sqrt(observed+1)))**3/expected;
  run;
  proc print data=&out noobs; format expected 8.1 smr lcl ucl 6.2; run;
%mend smr;

title "2208 Table 3  SMRs by cause, 1960-2009";
%smr(t3o,t3e,cause,t3);
title "2208 Table 4  Lung cancer by cumulative silica, 15 y lag";
%smr(t4o,t4e,expcat,t4);
title;
/* end mort14.sas */
