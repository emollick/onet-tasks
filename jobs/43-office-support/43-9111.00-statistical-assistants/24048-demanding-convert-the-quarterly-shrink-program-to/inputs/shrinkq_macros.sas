/*=====================================================================
  SHRINKQ_MACROS.SAS     formats, dates and file writer for SHRINKQ
  L. Dubois 03/2009      JN 03/2026 added dept 60
=====================================================================*/

%let newmo = 18;     /* a store is NEW until its 18th month */

proc format;
  /* average weekly in-store sales, reset every April */
  value vband
    low   -< 17500 = 'LOW'
    17500 -< 31000 = 'MID'
    31000 -  high  = 'HIGH';
  value dname
    10='Cigarettes'         12='Other tobacco'
    20='Beer'               22='Wine and spirits'
    30='Packaged drinks'    32='Candy and snacks'
    34='Dairy and grocery'  40='General merch'
    42='Health and beauty'  50='Fountain and coffee'
    52='Prepared food'      60='Nicotine pouches'
    99='ALL';
run;

/* first day, last day, days and weeks in the quarter */
%macro qdates(q);
  %global qstart qend qdays wks;
  %local yy qn m1;
  %let yy = %substr(&q,1,4);
  %let qn = %substr(&q,6,1);
  %let m1 = %eval((&qn-1)*3+1);
  data _null_;
    s = mdy(&m1,1,&yy);
    e = intnx('month',s,2,'end');
    call symputx('qstart',s);
    call symputx('qend',e);
    call symputx('qdays',e-s+1);
  run;
  %let wks = %eval(&qdays/7);
  %put SHRINKQ &q: QSTART=&qstart QEND=&qend QDAYS=&qdays WKS=&wks;
%mend qdates;

/* csv with the columns in the order asked for */
%macro outcsv(ds,name,vars);
  data _csv;
    retain &vars;
    set &ds;
    keep &vars;
    format _all_;
  run;
  proc export data=_csv outfile="&root./out/shrink_&name._&qtr..csv"
    dbms=csv replace;
  run;
%mend outcsv;
