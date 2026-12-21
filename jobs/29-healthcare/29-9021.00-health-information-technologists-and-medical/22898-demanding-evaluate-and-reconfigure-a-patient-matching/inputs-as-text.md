# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## adjudicated\_pairs\_sample\_feb2026.xlsx

[Open the file](inputs/adjudicated_pairs_sample_feb2026.xlsx) · Excel workbook, 605 KB

**Sheet: Codebook**

| Adjudicated pair sample, drawn from Corvane 8.1 test run of 6 Feb 2026 |   |
|---|---|
| 2,400 pairs: 480 drawn at random from each of the five score bands. Data Integrity, HIM. Contains PHI - keep on the restricted drive. |   |
| Column | What it holds |
| PAIR\_ID | Line number from the test run |
| BAND / SCORE | Band the pair was drawn from, and the score the run gave it |
| A\_ ... / B\_ ... | The two records. A is the older chart, B the newer one. |
| A\_SSN, B\_SSN | Area digits hidden in this copy. Scores were worked out on the full number. |
| A\_PHONE, B\_PHONE | Patients' exchange digits are scrambled in this copy (they start 0 or 1). Same number in, same number out. Clinic numbers are left alone. |
| A\_CREATED\_VIA | How the chart was opened: FRONT DESK, CALL CENTER, ONLINE BOOKING, MOBILE UNIT, HOSPITAL REFERRAL FEED |
| A\_SITE, B\_SITE | Site code of first registration (see registration workbook for names) |
| A\_FLAG, B\_FLAG | Chart flag: P2 substance use program, CNF confidential, LGL legal hold, ADP adoption. Blank = none |
| C\_SSN ... C\_MEDICAID | Comparison result for that field in the test run: E exact, P partial, D different, M missing on one side or both. Meanings and points are in the configuration guide. |
| READER | DK, HIM2, HIM3, HIM4 = Data Integrity. CPS = Corvane Professional Services |
| DECISION | Same, Different, or Cannot tell |
| COMMENT | Reader's own note, where one was left |

**Sheet: Pairs**

| PAIR\_ID | BAND | SCORE | A\_MRN | A\_LAST | A\_FIRST | A\_MIDDLE | A\_DOB | A\_SEX | A\_SSN | A\_MEDICAID | A\_PHONE | A\_ADDRESS | A\_ZIP | A\_CREATED | A\_CREATED\_VIA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0206-00034 | 85-99 | 97 | 2504180 | MURILLO | DOLORES | S | 1984-06-13 | F | xxx-04-7686 |   | 8130826507 | 1450 S SYDNEY BLVD | 33805 | 2016-12-22 | FRONT DESK |
| R0206-00036 | 65-74 | 73 | 2141246 | FLORES TAPIA | FRANCISCO | A | 2001-11-14 | M | xxx-45-6789 | 8205125347 | 8631123320 | 5481 S 56TH LN | 33542 | 2011-10-04 | FRONT DESK |
| R0206-00046 | 100 and over | 108 | 2419940 | GONZALEZ | MARGARITA |   | 2008-09-29 | F | xxx-02-5615 | 8094924411 | 8130681517 | 7583 E TENTH ST APT 181 | 33607 | 2015-10-08 | FRONT DESK |
| R0206-00068 | 75-84 | 78 | 3033692 | ESCOBAR | CARMEN | D | 2018-12-25 | F |   |   | 8631746444 | 11943 W LUMSDEN ST | 33813 | 2023-09-30 | FRONT DESK |
| R0206-00076 | 75-84 | 77 | 2055140 | STEVENS | BABYBOY |   | 2011-04-06 | M | xxx-89-0012 |   | 8630985358 | 1034 LITHIA ST | 33584 | 2011-04-19 | FRONT DESK |
| R0206-00079 | 100 and over | 148 | 2021274 | COLON-DIAZ | MIGUEL | ANGEL | 1954-09-30 | M | xxx-50-5469 | 7371284677 | 8135550100 | 2305 E GIBSONTON CIR | 33563 | 2011-02-11 | FRONT DESK |
| R0206-00089 | 75-84 | 83 | 2256326 | ZUNIGA | SANDRA |   | 1970-03-27 | F | xxx-83-2552 |   | 8131123682 | 12529 W MANATEE CIR | 33615 | 2013-03-02 | FRONT DESK |
| R0206-00095 | 85-99 | 96 | 2746182 | GUTIERREZ | LETICIA | B | 2006-01-07 | F |   | 7694612413 | 8131331335 | 10900 N TENTH CIR APT 270 | 33534 | 2020-03-28 | FRONT DESK |
| R0206-00117 | 65-74 | 69 | 2343590 | CASTRO AYALA | JAVIER | LEE | 1998-07-24 | M | xxx-85-1645 | 8336727803 | 8131239621 | 12005 S PINE AVE | 33605 | 2014-08-06 | FRONT DESK |
| R0206-00118 | 65-74 | 74 | 3083838 | ANDERSON | DAVID | E | 1958-06-01 | M |   |   | 8135555686 | 2274 40TH DR | 33527 | 2024-03-26 | FRONT DESK |
| R0206-00133 | 100 and over | 120 | 2453090 | GONZALEZ | MANUEL | G | 2008-12-27 | M | xxx-79-0324 | 9150272129 | 6561529433 | 9107 PROVIDENCE LN | 33604 | 2016-04-01 | FRONT DESK |
| R0206-00150 | 100 and over | 148 | 2041194 | JONES | STEVEN | O | 1970-07-20 | M | xxx-29-4982 | 9730030562 | 8131766092 | 6430 N COLUMBUS BLVD | 33615 | 2011-03-23 | FRONT DESK |
| R0206-00167 | 75-84 | 81 | 2365142 | GUTIERREZ-REYES | CLAUDIA | ROSE | 2004-04-13 | F |   | 9866700719 | 6561501838 | 3945 W MANATEE AVE | 33510 | 2014-12-10 | FRONT DESK |
| R0206-00175 | 65-74 | 74 | 2639124 | ANDERSON | MELISSA | ANN | 1977-05-06 | F |   |   | 8631409644 | 260 ALEXANDER RD | 33607 | 2018-10-24 | CALL CENTER |
| R0206-00200 | 55-64 | 61 | 2803100 | ANDERSON | CALEB | EDWARD | 1989-07-30 | M | xxx-78-4773 |   | 8631231730 | 4107 N MAPLE CIR | 33542 | 2021-02-26 | FRONT DESK |
| R0206-00214 | 85-99 | 95 | 2085296 | TORRES | JOSE | LUIS | 1972-11-09 | M | xxx-76-5622 |   | 8631293836 | 8850 E ARMENIA LN APT 155 | 33566 | 2011-06-16 | FRONT DESK |
| R0206-00238 | 55-64 | 61 | 2199816 | GUTIERREZ | GUADALUPE |   | 1957-04-01 | F | xxx-70-0688 |   | 8130624368 | 7334 N CHERRY RD | 33605 | 2012-03-23 | CALL CENTER |
| R0206-00243 | 85-99 | 98 | 2223282 | ACOSTA | CARMEN | ISABEL | 1959-08-25 | F |   | 7797124864 | 8131687391 | 2099 E BAYSHORE LN APT 279 | 33615 | 2012-08-10 | FRONT DESK |
| R0206-00260 | 85-99 | 96 | 2034312 | OLIVER | MELISSA |   | 2011-01-23 | F |   | 7711040681 | 8131276998 | 7818 E HIBISCUS RD | 33613 | 2011-03-09 | FRONT DESK |
| R0206-00289 | 85-99 | 86 | 2522106 | MARTINEZ | CLAUDIA |   | 2011-10-17 | F | xxx-97-3965 | 8758839915 | 8131639659 | 4944 E CYPRESS ST | 33614 | 2017-03-22 | FRONT DESK |
| R0206-00292 | 100 and over | 114 | 2527088 | BROOKS | SANDRA |   | 2007-10-23 | F | xxx-56-6647 |   | 8131227165 | 842 S 22ND RD APT 153 | 33598 | 2017-04-17 | MOBILE UNIT |
| R0206-00342 | 55-64 | 55 | 2080016 | PEREZ OTERO | ELIZABETH | I | 2010-10-02 | F |   |   | 8131815944 | 10987 E LUMSDEN CIR APT 312 | 33563 | 2011-06-06 | FRONT DESK |
| R0206-00360 | 55-64 | 64 | 2089046 | MCCRAY | JULIE |   | 1989-04-14 | F | xxx-34-1717 |   | 8130472276 | 4801 N WILLOW DR | 33881 | 2011-06-23 | FRONT DESK |
| R0206-00371 | 75-84 | 83 | 2056052 | LOPEZ | ESTEBAN |   | 1975-08-07 | M | xxx-54-1746 |   | 8131575776 | 2179 N OAK CIR | 33617 | 2011-04-21 | HOSPITAL REFERRAL FEED |
| R0206-00404 | 65-74 | 70 | 2335758 | RIOS ESPINOZA | LUZ | W | 1972-07-10 | F |   |   | 6560392170 | 7554 OAK AVE APT 275 | 33607 | 2014-06-22 | FRONT DESK |
| R0206-00434 | 100 and over | 130 | 2149424 | ADAMS | AARON | ALEJANDRO | 1999-09-21 | M | xxx-92-5803 | 7250388048 | 8135552108 | 11499 E WILLOW AVE | 33614 | 2011-10-20 | FRONT DESK |
| R0206-00442 | 55-64 | 64 | 2437776 | BENNETT | WILLIAM | A | 1970-07-14 | M |   |   | 8130547242 | 12011 S WATERS BLVD | 33523 | 2016-01-13 | FRONT DESK |
| R0206-00450 | 65-74 | 69 | 2536604 | MARTINEZ-VILLA | ALICIA |   | 1985-05-13 | F | xxx-34-3569 |   | 8130829361 | 12826 S HERON LN | 33563 | 2017-06-04 | FRONT DESK |
| R0206-00452 | 85-99 | 90 | 3020780 | GONZALEZ | CAMILA | RENEE | 2017-07-22 | F |   | 8778700173 | 8631931536 | 8757 PELICAN RD | 33598 | 2023-08-14 | MOBILE UNIT |
| R0206-00456 | 100 and over | 119 | 2574582 | FIGUEROA-RAMOS | DANIEL | WAYNE | 1936-03-07 | M | xxx-83-6027 | 8844211579 | 6561666727 | 8543 S ALEXANDER ST | 33598 | 2017-12-14 | FRONT DESK |
| R0206-00470 | 100 and over | 138 | 2409780 | ANDERSON | RUTH | ANN | 1970-08-08 | F | xxx-42-7385 | 7045232984 | 8131331268 | 492 W REYNOLDS BLVD APT 100 | 33598 | 2015-08-13 | FRONT DESK |
| R0206-00475 | 100 and over | 106 | 2858192 | HAGOOD | BETTY |   | 2018-08-21 | F | xxx-33-4482 |   | 8131486403 | 6144 E IVY LN | 33619 | 2021-11-09 | FRONT DESK |
| R0206-00518 | 75-84 | 77 | 2780880 | MARTINEZ REYES | SERGIO | LEE | 1985-05-07 | M | xxx-45-6789 | 7608769951 | 6561963072 | 13618 E COLLINS CIR | 33813 | 2020-10-28 | CALL CENTER |
| R0206-00536 | 100 and over | 108 | 2024616 | BARNES | JAYDEN | G | 1979-08-09 | M | xxx-01-2428 |   | 6560734362 | 10453 N LIME AVE | 33619 | 2011-02-18 | CALL CENTER |
| R0206-00540 | 65-74 | 68 | 2466522 | AGUILAR | LETICIA | W | 2000-12-10 | F | xxx-67-3778 |   | 8631382460 | 8934 E ARMENIA RD | 33563 | 2016-06-09 | FRONT DESK |
| R0206-00543 | 65-74 | 68 | 2294082 | ACOSTA | ELENA | C | 2013-08-31 | F |   |   | 6561512087 | 6094 W SLIGH DR | 33616 | 2013-10-17 | HOSPITAL REFERRAL FEED |
| R0206-00567 | 85-99 | 96 | 2488986 | KELLY | NICHOLAS |   | 2012-05-03 | M | xxx-22-3671 |   |   | 13594 COLLEGE LN | 33605 | 2016-10-04 | FRONT DESK |
| R0206-00576 | 55-64 | 60 | 2646992 | REYES | JOSE | H | 1977-05-16 | M | xxx-68-9319 |   | 8631944131 | 7960 S LAUREL CIR | 33613 | 2018-12-02 | MOBILE UNIT |
| R0206-00579 | 75-84 | 83 | 2218206 | COX | SHIRLEY | NICOLE | 1981-12-29 | F | xxx-68-9815 |   | 8130693969 | 5319 E SUNSET LN | 33523 | 2012-07-11 | CALL CENTER |
| R0206-00600 | 100 and over | 106 | 2338112 | WOOD | KAREN |   | 2008-07-18 | F | xxx-40-9863 |   | 8631409462 | 10661 N CYPRESS BLVD | 33613 | 2014-07-06 | FRONT DESK |
| R0206-00603 | 85-99 | 90 | 2128842 | SERRANO | ROSARIO | D | 2009-04-27 | F |   | 9914240743 | 8130791218 | 3490 S TENTH CIR | 33598 | 2011-09-10 | HOSPITAL REFERRAL FEED |
| R0206-00644 | 75-84 | 81 | 2455670 | TRUJILLO VASQUEZ | JUAN | JAMES | 2009-12-22 | M |   | 9678968029 | 6561461937 | 10349 E WATERS ST | 33527 | 2016-04-14 | FRONT DESK |
| R0206-00661 | 55-64 | 56 | 2191218 | SMITH | KAREN |   | 2011-10-21 | F |   |   | 8130867056 | 3767 S BIG BEND CIR | 33563 | 2012-02-01 | FRONT DESK |
| R0206-00697 | 55-64 | 55 | 2195012 | GARCIA | SERGIO | ANGEL | 1992-10-26 | M | xxx-59-7939 |   | 8130743766 | 10958 S OSPREY LN APT 76 | 33563 | 2012-02-23 | CALL CENTER |
| R0206-00710 | 55-64 | 60 | 2072838 | CARTER | SANDRA | B | 2011-01-02 | F |   |   | 6561326774 | 12949 PELICAN ST | 33607 | 2011-05-23 | FRONT DESK |
| R0206-00747 | 75-84 | 80 | 2520756 | GARCIA GUTIERREZ | RAUL |   | 1985-08-26 | M |   | 8546526189 | 8131271199 | 5418 N MAGNOLIA RD APT 278 | 33527 | 2017-03-16 | FRONT DESK |
| R0206-00759 | 85-99 | 92 | 2029730 | MORALES HERNANDEZ | PEDRO | DAVID | 1966-04-28 | M | xxx-90-3272 |   | 8131897130 | 7509 S NEBRASKA BLVD APT 229 | 33523 | 2011-02-28 | FRONT DESK |
| R0206-00784 | 85-99 | 96 | 2318196 | TOVAR | GLORIA | B | 1960-06-11 | F | xxx-65-3752 |   | 8630646964 | 7955 N MANATEE RD | 33830 | 2014-03-12 | FRONT DESK |
| R0206-00808 | 85-99 | 89 | 2387072 | CASTILLO | IGNACIO |   | 1985-02-19 | M |   | 8778729734 | 8130895544 | 8931 N HILLSBOROUGH LN | 33563 | 2015-04-12 | HOSPITAL REFERRAL FEED |
| R0206-00841 | 100 and over | 104 | 2396334 | SIMS | FRANK |   | 1980-01-13 | M | xxx-18-1167 |   | 3521235888 | 2459 TRAPNELL ST | 33614 | 2015-05-31 | FRONT DESK |
| R0206-00853 | 55-64 | 56 | 2060258 | WHITE | BETTY | B | 1956-05-29 | F |   |   | 6561334847 | 6985 W JASMINE ST APT 59 | 33813 | 2011-04-29 | FRONT DESK |
| R0206-00865 | 100 and over | 134 | 2006810 | CRUZ | ANGEL |   | 2008-10-19 | M | xxx-73-6592 | 7993430142 | 8130511258 | 8160 E EIGHTH RD | 33569 | 2011-01-14 | FRONT DESK |
| R0206-00870 | 75-84 | 76 | 2581466 | WILSON | WILLIE | DAVID | 1982-01-31 | M |   |   | 8130562846 | 11186 E PINE RD APT 177 | 33523 | 2018-01-17 | CALL CENTER |
| R0206-00946 | 65-74 | 74 | 2623028 | CONTRERAS | BENITO |   | 2009-12-27 | M | xxx-27-1323 |   | 8130306429 | 9996 S TRAPNELL RD APT 92 | 33617 | 2018-08-06 | FRONT DESK |
| R0206-00957 | 100 and over | 100 | 2108814 | CARR | JAMES | A | 2008-02-04 | M | xxx-25-7069 | 7960643964 | 6560967905 | 762 S ALEXANDER DR | 33542 | 2011-08-01 | CALL CENTER |
| R0206-00960 | 75-84 | 83 | 2196854 | FLORES HERNANDEZ | LUCIA |   | 2011-12-26 | F | xxx-59-8717 |   | 6561153440 | 6693 S ARMENIA AVE | 33605 | 2012-03-05 | FRONT DESK |
| R0206-00964 | 100 and over | 104 | 2085870 | VALDEZ | SOFIA |   | 1994-08-28 | F | xxx-22-1213 | 7073768940 | 8130391086 | 13729 E MAGNOLIA DR | 33619 | 2011-06-17 | CALL CENTER |
| R0206-00965 | 75-84 | 75 | 3070398 | CRUZ | MARIA | LYNN | 1953-01-23 | F | xxx-17-2345 | 7392870633 | 8631314439 | 11615 W HICKORY DR APT 35 | 33598 | 2024-02-10 | FRONT DESK |
| R0206-00982 | 65-74 | 68 | 2608304 | GOMEZ-RAMIREZ | LETICIA |   | 1979-12-31 | F | xxx-76-9015 |   | 8131969311 | 4268 DOGWOOD AVE | 33566 | 2018-05-27 | CALL CENTER |

… (2,341 more rows and more columns in the original file)

## adt\_merge\_messages\_sample.txt

[Open the file](inputs/adt_merge_messages_sample.txt) · text, 7 KB

```
ADT merge traffic, sample pulled from interface engine archive
Pulled by: R. Gomez, Integration   Pulled: 2026-03-04 08:47
Outbound message first, reply underneath. Segments split one per line for reading.
==============================================================================

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20251007144929||ADT^A40^ADT_A39|CV740211|P|2.5.1
EVN|A40|20251007144929|||HIM3
PID|1||2336904^^^ALAFIA^MR||GARCIA^MANUEL^||19570527|M|||10433 E BIG BEND LN APT 204^^SEFFNER^FL^33584
MRG|2348296^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20251007144932||ACK^A40^ACK|ACV740211|P|2.5.1
MSA|AA|CV740211

--- BAYREFLAB ---
MSH|^~\&|CORVANE|ALAFIA|BAYREFLAB|BRL|20251014082411||ADT^A40^ADT_A39|CV741582|P|2.5.1
EVN|A40|20251014082411|||HIM4
PID|1||2108534^^^ALAFIA^MR||ACOSTA^YESENIA^R||19701206|F|||1394 SEVENTH BLVD^^RUSKIN^FL^33570||8130293515
MRG|2112645^^^ALAFIA^MR

MSH|^~\&|BAYREFLAB|BRL|CORVANE|ALAFIA|20251014082414||ACK^A40^ACK|ACV741582|P|2.5.1
MSA|AA|CV741582

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20251027090610||ADT^A40^ADT_A39|CV742953|P|2.5.1
EVN|A40|20251027090610|||DK
PID|1||2412408^^^ALAFIA^MR||PEREZ^ISABEL^J||19860819|F|||9075 E PALM ST^^TAMPA^FL^33614||8131467022
MRG|2415658^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20251027090613||ACK^A40^ACK|ACV742953|P|2.5.1
MSA|AA|CV742953

--- GULFHIE ---
MSH|^~\&|CORVANE|ALAFIA|GULFHIE|GCHIE|20251106115332||ADT^A40^ADT_A39|CV744324|P|2.5.1
EVN|A40|20251106115332|||DK
PID|1||2919108^^^ALAFIA^MR||RAMOS^DIANA^||20161014|F|||13808 S HERON DR^^LUTZ^FL^33549||8131668807
MRG|2933224^^^ALAFIA^MR

MSH|^~\&|GULFHIE|GCHIE|CORVANE|ALAFIA|20251106115335||ACK^A40^ACK|ACV744324|P|2.5.1
MSA|AA|CV744324

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20251113131601||ADT^A40^ADT_A39|CV745695|P|2.5.1
EVN|A40|20251113131601|||HIM4
PID|1||3246620^^^ALAFIA^MR||HERRERA^YOLANDA^||20071106|F|||7366 W MANATEE BLVD APT 134^^WIMAUMA^FL^33598||8130468701
MRG|3261342^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20251113131604||ACK^A40^ACK|ACV745695|P|2.5.1
MSA|AA|CV745695

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20251117165945||ADT^A40^ADT_A39|CV747066|P|2.5.1
EVN|A40|20251117165945|||HIM2
PID|1||2081310^^^ALAFIA^MR||DAVIS^JASMINE^||20080903|F|||3790 E NEBRASKA BLVD^^RUSKIN^FL^33570||8130897555|||||922890
MRG|2068670^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20251117165948||ACK^A40^ACK|ACV747066|P|2.5.1
MSA|AA|CV747066

--- BAYREFLAB ---
MSH|^~\&|CORVANE|ALAFIA|BAYREFLAB|BRL|20251204090434||ADT^A40^ADT_A39|CV748437|P|2.5.1
EVN|A40|20251204090434|||HIM2
PID|1||2686302^^^ALAFIA^MR||EVANNS^AIDEN^CARLOS||19760822|M|||1420 S PINE CIR^^MULBERRY^FL^33860||8130506602
MRG|2669618^^^ALAFIA^MR

MSH|^~\&|BAYREFLAB|BRL|CORVANE|ALAFIA|20251204090437||ACK^A40^ACK|ACV748437|P|2.5.1
MSA|AA|CV748437

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20251209114551||ADT^A40^ADT_A39|CV749808|P|2.5.1
EVN|A40|20251209114551|||HIM4
PID|1||2095713^^^ALAFIA^MR||STANLEY^MICHELLE^||19711203|F|||2316 E MAPLE ST APT 280^^TAMPA^FL^33614||8631908513|||||930182
MRG|2090546^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20251209114554||ACK^A40^ACK|ACV749808|P|2.5.1
MSA|AA|CV749808

--- MYALAFIA ---
MSH|^~\&|CORVANE|ALAFIA|MYALAFIA|PORTAL|20251215095001||ADT^A40^ADT_A39|CV751179|P|2.5.1
EVN|A40|20251215095001|||DK
PID|1||2308206^^^ALAFIA^MR||MARTINEZ-RAMOS^RAQUEL^H||19851009|F|||11088 N ORANGE CIR^^TAMPA^FL^33602||3520655400
MRG|2318902^^^ALAFIA^MR

MSH|^~\&|MYALAFIA|PORTAL|CORVANE|ALAFIA|20251215095004||ACK^A40^ACK|ACV751179|P|2.5.1
MSA|AA|CV751179

--- GULFHIE ---
MSH|^~\&|CORVANE|ALAFIA|GULFHIE|GCHIE|20260108091551||ADT^A40^ADT_A39|CV752550|P|2.5.1
EVN|A40|20260108091551|||HIM3
PID|1||3024654^^^ALAFIA^MR||MARTINEZ^ARMANDO^||19670101|M|||4847 W BUSCH RD APT 79^^TAMPA^FL^33607||3520518280
MRG|3026425^^^ALAFIA^MR

MSH|^~\&|GULFHIE|GCHIE|CORVANE|ALAFIA|20260108091554||ACK^A40^ACK|ACV752550|P|2.5.1
MSA|AA|CV752550

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20260113124601||ADT^A40^ADT_A39|CV753921|P|2.5.1
EVN|A40|20260113124601|||HIM4
PID|1||2161784^^^ALAFIA^MR||BAPTISTE^BETTY^S||19450122|F|||3633 S NEBRASKA CIR^^TAMPA^FL^33614||3520422961|||||953928
MRG|2164617^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20260113124604||ACK^A40^ACK|ACV753921|P|2.5.1
MSA|AA|CV753921

--- BAYREFLAB ---
MSH|^~\&|CORVANE|ALAFIA|BAYREFLAB|BRL|20260122074705||ADT^A40^ADT_A39|CV755292|P|2.5.1
EVN|A40|20260122074705|||HIM2
PID|1||2294940^^^ALAFIA^MR||HARRIS^TAMMY^||20100924|F|||11434 W GIBSONTON BLVD APT 142^^TAMPA^FL^33614||3520418882
MRG|2299891^^^ALAFIA^MR

MSH|^~\&|BAYREFLAB|BRL|CORVANE|ALAFIA|20260122074708||ACK^A40^ACK|ACV755292|P|2.5.1
MSA|AA|CV755292

--- MYALAFIA ---
MSH|^~\&|CORVANE|ALAFIA|MYALAFIA|PORTAL|20260126133752||ADT^A40^ADT_A39|CV756663|P|2.5.1
EVN|A40|20260126133752|||HIM4
PID|1||3284478^^^ALAFIA^MR||GARCIA^RICARDO^ALEJANDRO||20230516|M|||10691 E BLOOMINGDALE LN APT 136^^HAINES CITY^FL^33844||8131829618
MRG|3291262^^^ALAFIA^MR

MSH|^~\&|MYALAFIA|PORTAL|CORVANE|ALAFIA|20260126133755||ACK^A40^ACK|ACV756663|P|2.5.1
MSA|AA|CV756663

--- BAYREFLAB ---
MSH|^~\&|CORVANE|ALAFIA|BAYREFLAB|BRL|20260205133825||ADT^A40^ADT_A39|CV758034|P|2.5.1
EVN|A40|20260205133825|||HIM4
PID|1||2791352^^^ALAFIA^MR||FORD^JEFFREY^||19581213|M|||4175 E NEBRASKA CIR^^PLANT CITY^FL^33566||8131998839
MRG|2800563^^^ALAFIA^MR

MSH|^~\&|BAYREFLAB|BRL|CORVANE|ALAFIA|20260205133828||ACK^A40^ACK|ACV758034|P|2.5.1
MSA|AA|CV758034

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20260205133825||ADT^A40^ADT_A39|CV759405|P|2.5.1
EVN|A40|20260205133825|||HIM4
PID|1||2800563^^^ALAFIA^MR||FORD^JEFFREY^||19581213|M|||4175 E NEBRASKA CIR^^PLANT CITY^FL^33566||8131998839|||||1163784
MRG|2791352^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20260205133828||ACK^A40^ACK|ACV759405|P|2.5.1
MSA|AA|CV759405

--- GULFHIE ---
MSH|^~\&|CORVANE|ALAFIA|GULFHIE|GCHIE|20260206113613||ADT^A40^ADT_A39|CV760776|P|2.5.1
EVN|A40|20260206113613|||HIM2
PID|1||2126310^^^ALAFIA^MR||BENITEZ^BEATRIZ^||20000127|F|||11947 E PINE BLVD^^TAMPA^FL^33613||8630365756
MRG|2140966^^^ALAFIA^MR

MSH|^~\&|GULFHIE|GCHIE|CORVANE|ALAFIA|20260206113616||ACK^A40^ACK|ACV760776|P|2.5.1
MSA|AA|CV760776

--- BAYREFLAB ---
MSH|^~\&|CORVANE|ALAFIA|BAYREFLAB|BRL|20260212081355||ADT^A40^ADT_A39|CV762147|P|2.5.1
EVN|A40|20260212081355|||HIM2
PID|1||2665346^^^ALAFIA^MR||DELGADO^MOISES^O||20140526|M|||11262 E MAPLE BLVD^^TAMPA^FL^33607||8131617828
MRG|2679672^^^ALAFIA^MR

MSH|^~\&|BAYREFLAB|BRL|CORVANE|ALAFIA|20260212081358||ACK^A40^ACK|ACV762147|P|2.5.1
MSA|AA|CV762147

--- SCRIPTLINE ---
MSH|^~\&|CORVANE|ALAFIA|SCRIPTLINE|RX340B|20260218143553||ADT^A40^ADT_A39|CV763518|P|2.5.1
EVN|A40|20260218143553|||HIM3
PID|1||2179732^^^ALAFIA^MR||MILLER^EDWARD^C||19550328|M|||3457 S ELM DR^^DADE CITY^FL^33523||8631198344|||||956349
MRG|2169048^^^ALAFIA^MR

MSH|^~\&|SCRIPTLINE|RX340B|CORVANE|ALAFIA|20260218143556||ACK^A40^ACK|ACV763518|P|2.5.1
MSA|AA|CV763518
```

## clinic\_reported\_duplicates\_2025.csv

[Open the file](inputs/clinic_reported_duplicates_2025.csv) · CSV table, 124 KB

| TICKET | REPORTED | REPORTED\_BY | A\_MRN | A\_LAST | A\_FIRST | A\_MIDDLE | A\_DOB | A\_SEX | A\_SSN | A\_MEDICAID | A\_PHONE | A\_ADDRESS | A\_ZIP | A\_CREATED | A\_CREATED\_VIA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HD25-4100 | 2025-01-06 | Front desk | 2001660 | GARCIA GUTIERREZ | MARGARITA | SOFIA | 1974-05-27 | F | xxx-51-2503 |   | 8131029207 | 4928 E MERIDIAN LN APT 176 | 33614 | 2011-01-04 | FRONT DESK |
| HD25-4118 | 2025-01-06 | Lab room | 2004732 | YOUNG | JASON | L | 1998-09-23 | M |   | 9717420351 | 8131146529 | 4710 OSPREY RD APT 293 | 33860 | 2011-01-10 | FRONT DESK |
| HD25-4136 | 2025-01-07 | Nurse triage | 2078714 | SALGADO | ADRIAN | EDWARD | 2010-05-15 | M | xxx-29-4923 | 8282288525 | 6561443881 | 11595 W FLORIBRASKA DR | 33523 | 2011-06-03 | FRONT DESK |
| HD25-4151 | 2025-01-09 | Lab room | 2114408 | ROGERS | JASMINE | A | 1948-05-05 | F | xxx-61-3658 | 9256695025 | 8130202062 | 11993 W HICKORY AVE | 33617 | 2011-08-12 | CALL CENTER |
| HD25-4170 | 2025-01-09 | Pharmacy | 2104224 | ORTIZ | ELENA | LOUISE | 2002-02-16 | F |   | 8520993098 | 6560214595 | 12814 COLUMBUS LN | 33619 | 2011-07-23 | FRONT DESK |
| HD25-4188 | 2025-01-13 | Provider | 2081240 | DELGADO | MARIA |   | 2004-03-07 | F |   | 7826756681 | 8131189264 | 6952 E MANATEE ST | 33584 | 2011-06-08 | FRONT DESK |
| HD25-4203 | 2025-01-14 | Provider | 2180538 | SANTOS-AYALA | EFRAIN | MICHAEL | 1992-04-06 | M | xxx-24-3161 |   | 8630201951 | 2807 BAKER LN | 33607 | 2011-12-20 | FRONT DESK |
| HD25-4222 | 2025-01-15 | Billing | 2125920 | DAVIS | GREGORY | O | 2002-07-22 | M |   |   |   | 12382 NEBRASKA DR | 33542 | 2011-09-04 | CALL CENTER |
| HD25-4240 | 2025-01-15 | Billing | 2033186 | TORRES GARCIA | CARLOS |   | 1953-05-06 | M | xxx-61-6047 |   | 8131122642 | 4800 S OAK LN APT 231 | 33619 | 2011-03-07 | FRONT DESK |
| HD25-4255 | 2025-01-16 | Provider | 2059638 | CARRILLO TOLEDO | CARLOS | S | 2007-06-02 | M |   | 8656567787 | 8130343276 | 3943 PARSONS CIR APT 104 | 33613 | 2011-04-28 | CALL CENTER |
| HD25-4274 | 2025-01-17 | Nurse triage | 2087876 | HERNANDEZ MEDINA | SERGIO | G | 2001-06-21 | M | xxx-10-5468 | 7383285195 | 6560764401 | 1344 EDGEWATER CIR | 33830 | 2011-06-21 | FRONT DESK |
| HD25-4292 | 2025-01-17 | Pharmacy | 2125616 | WILSON | ETHAN | C | 1982-05-29 | M |   |   | 8131989497 | 13924 W 34TH BLVD | 33563 | 2011-09-03 | FRONT DESK |
| HD25-4307 | 2025-01-17 | Pharmacy | 2094264 | COLE | VICTORIA |   | 2002-01-26 | F | xxx-17-9037 | 7688259626 | 8631003720 | 3541 E HILLSBOROUGH AVE | 33534 | 2011-07-03 | FRONT DESK |
| HD25-4325 | 2025-01-17 | Referrals | 2052054 | SUMNER | LINDA | ROSE | 1947-01-02 | F | xxx-65-1397 |   | 8130479030 | 1978 W WHEELER CIR APT 3 | 33566 | 2011-04-13 | FRONT DESK |
| HD25-4344 | 2025-01-20 | Nurse triage | 2129184 | HERNANDEZ | CARLOS | L | 1995-09-01 | M | xxx-46-2941 |   | 8131283514 | 496 N ALAFIA DR | 33566 | 2011-09-10 | CALL CENTER |
| HD25-4359 | 2025-01-21 | Nurse triage | 2097782 | BENITEZ-ORTEGA | SOFIA |   | 1971-01-01 | F |   |   | 8131213077 | 5199 E LUMSDEN RD | 33566 | 2011-07-11 | FRONT DESK |
| HD25-4377 | 2025-01-22 | Pharmacy | 2023910 | TORRES | TERESA | MARIE | 1966-02-21 | F | xxx-86-7386 |   | 8631029030 | 9662 W PELICAN BLVD | 33605 | 2011-02-16 | FRONT DESK |
| HD25-4396 | 2025-01-23 | Billing | 2024642 | MORENO | JOSE |   | 1957-01-05 | M |   |   | 8131263483 | 2705 S MAPLE RD | 33615 | 2011-02-18 | FRONT DESK |
| HD25-4411 | 2025-01-24 | Billing | 2055158 | MEJIA | ENRIQUE |   | 1971-02-07 | M | xxx-88-8675 |   | 8131122503 | 5730 FLORIBRASKA RD APT 282 | 33805 | 2011-04-19 | CALL CENTER |
| HD25-4429 | 2025-01-24 | Billing | 2031056 | HARRISON | AMANDA |   | 1950-04-14 | F | xxx-64-9918 |   | 8130428762 | 5852 N SHELL POINT ST APT 70 | 33598 | 2011-03-03 | HOSPITAL REFERRAL FEED |
| HD25-4448 | 2025-01-24 | Provider | 2101160 | TOLEDO | JULIO |   | 1976-07-29 | M |   |   | 8131428707 | 206 N EIGHTH DR | 33619 | 2011-07-17 | HOSPITAL REFERRAL FEED |
| HD25-4463 | 2025-01-24 | Nurse triage | 2173410 | GALINDO | KARLA | C | 1982-09-06 | F | xxx-62-6748 |   |   | 7286 TURKEY CREEK BLVD | 33563 | 2011-12-06 | HOSPITAL REFERRAL FEED |
| HD25-4481 | 2025-01-24 | Lab room | 2181434 | TORRES QUINONES | CARLOS | D | 1969-08-18 | M | xxx-32-0433 |   | 8631046582 | 8204 W BAYSHORE BLVD | 33563 | 2011-12-22 | FRONT DESK |
| HD25-4499 | 2025-01-28 | Provider | 2105162 | LOPEZ | ANTONIO | WAYNE | 1997-09-02 | M |   | 9690044108 |   | 9950 W EIGHTH DR APT 133 | 33602 | 2011-07-25 | CALL CENTER |
| HD25-4515 | 2025-01-28 | Front desk | 2059040 | RODRIGUEZ-ACOSTA | YOLANDA | D | 1945-05-29 | F | xxx-04-6805 | 9813244075 | 8131251819 | 4099 WATERS RD | 33844 | 2011-04-27 | FRONT DESK |
| HD25-4533 | 2025-01-29 | Nurse triage | 2017802 | JIMENEZ | JORGE | W | 1996-02-19 | M | xxx-67-7988 |   | 3520486704 | 8218 PROVIDENCE LN | 33598 | 2011-02-04 | FRONT DESK |
| HD25-4551 | 2025-01-29 | Front desk | 2038590 | WAGNER | LOGAN | JAVIER | 2004-10-11 | M |   |   | 8130802885 | 2241 S OSPREY DR | 33607 | 2011-03-18 | FRONT DESK |
| HD25-4567 | 2025-01-30 | Lab room | 2207850 | ZAMORA | JUANA |   | 2008-09-19 | F | xxx-70-7911 |   | 8130475776 | 3635 W GARDENIA AVE | 33569 | 2012-05-10 | FRONT DESK |
| HD25-4585 | 2025-01-31 | Lab room | 2195892 | VELEZ | TERESA |   | 1979-03-12 | F | xxx-42-1869 | 8472801399 | 8131921266 | 3881 W THONOTOSASSA LN APT 206 | 33566 | 2012-02-28 | FRONT DESK |
| HD25-4603 | 2025-01-31 | Lab room | 2147942 | COOK | GEORGE |   | 1993-11-04 | M |   |   | 8131913908 | 9943 COLUMBUS AVE | 33605 | 2011-10-17 | FRONT DESK |
| HD25-4619 | 2025-02-04 | Billing | 2181986 | PATTERSON | BETTY |   | 2011-06-23 | F | xxx-20-1788 |   | 8130317731 | 8135 S ELM RD | 33534 | 2011-12-23 | FRONT DESK |
| HD25-4637 | 2025-02-05 | Pharmacy | 2264342 | WALKER | CRYSTAL | GRACE | 1965-05-08 | F | xxx-75-9869 |   | 6561192287 | 11607 E PARSONS BLVD | 33614 | 2013-04-19 | FRONT DESK |
| HD25-4655 | 2025-02-06 | Nurse triage | 2192714 | LOPEZ | MARIO | N | 1971-09-25 | M |   |   | 8131217722 | 9073 W BAYSHORE ST APT 30 | 33523 | 2012-02-10 | FRONT DESK |
| HD25-4670 | 2025-02-06 | Lab room | 2201874 | ZUNIGA BRAVO | ENRIQUE | E | 1977-05-22 | M | xxx-29-9296 |   | 8130513951 | 10718 W PELICAN CIR | 33569 | 2012-04-04 | FRONT DESK |
| HD25-4689 | 2025-02-07 | Nurse triage | 2133114 | MENDOZA | MARIA |   | 1994-05-01 | F | xxx-89-5688 |   | 8130829003 | 6817 E EIGHTH BLVD | 33598 | 2011-09-18 | FRONT DESK |
| HD25-4707 | 2025-02-07 | Provider | 2127996 | KELLY | REGINALD | D | 1964-01-01 | M | xxx-76-0298 |   | 3520605698 | 1330 E PARSONS BLVD | 33615 | 2011-09-08 | FRONT DESK |
| HD25-4722 | 2025-02-07 | Pharmacy | 2006300 | DUNCAN | LINDA | I | 1949-10-28 | F | xxx-56-3459 |   | 8131065010 | 8811 W 22ND DR APT 150 | 33602 | 2011-01-13 | FRONT DESK |
| HD25-4741 | 2025-02-07 | Pharmacy | 2113860 | VELASQUEZ-VALENCIA | ALICIA |   | 1935-02-13 | F | xxx-05-1120 |   | 8130281299 | 13484 W BUSCH BLVD | 33602 | 2011-08-11 | MOBILE UNIT |
| HD25-4759 | 2025-02-07 | Nurse triage | 2131538 | CASTILLO | PEDRO |   | 2010-08-01 | M | xxx-99-9999 | 8406170641 | 8130844910 | 11447 S IVY RD | 33617 | 2011-09-15 | FRONT DESK |
| HD25-4774 | 2025-02-11 | Provider | 2229318 | HERNANDEZ-LEON | ANDREA |   | 2005-04-27 | F | xxx-36-7145 | 7924877452 | 8131879038 | 1307 EDGEWATER BLVD | 33614 | 2012-09-15 | FRONT DESK |
| HD25-4793 | 2025-02-12 | Pharmacy | 2129778 | PETERSON | CAROLYN |   | 2009-05-26 | F |   |   | 6560307636 | 10256 BAYSHORE CIR APT 254 | 33523 | 2011-09-12 | FRONT DESK |
| HD25-4811 | 2025-02-13 | Nurse triage | 2118006 | CHAVEZ-MIRANDA | ALICIA | ELENA | 2009-10-10 | F |   |   | 8630785191 | 6102 ALEXANDER CIR | 33570 | 2011-08-19 | HOSPITAL REFERRAL FEED |
| HD25-4826 | 2025-02-14 | Billing | 2208624 | SANTIAGO ALVAREZ | MATEO | J | 1954-01-26 | M | xxx-13-6138 | 8650793487 | 8130404037 | 494 N NEBRASKA ST APT 94 | 33537 | 2012-05-15 | FRONT DESK |
| HD25-4844 | 2025-02-14 | Provider | 2201918 | VASQUEZ | FRANCISCO | C | 1965-05-08 | M |   |   | 8131485742 | 12912 S ARMENIA ST | 33510 | 2012-04-04 | FRONT DESK |
| HD25-4863 | 2025-02-17 | Front desk | 2230856 | GARCIA | ANA | A | 1966-09-12 | F | xxx-86-8172 |   | 8630879118 | 13440 N ARMENIA DR | 33615 | 2012-09-25 | FRONT DESK |
| HD25-4878 | 2025-02-20 | Lab room | 2131850 | HUERTA RAMIREZ | ANTONIO |   | 2008-04-29 | M | xxx-39-0548 |   | 8130287747 | 13506 E CHERRY DR | 33566 | 2011-09-16 | FRONT DESK |
| HD25-4896 | 2025-02-20 | Provider | 2167268 | NAVA ALVAREZ | VERONICA | MARIE | 1978-02-19 | F | xxx-88-9008 |   | 8630537878 | 8127 S OAK LN | 33598 | 2011-11-24 | FRONT DESK |
| HD25-4915 | 2025-02-21 | Provider | 2288696 | GARCIA | JUANA | C | 2005-08-01 | F | xxx-63-1261 | 8251710741 | 8131994843 | 1957 E HICKORY BLVD | 33570 | 2013-09-13 | CALL CENTER |
| HD25-4930 | 2025-02-21 | Billing | 2111174 | GRANT | KAREN | RENEE | 1963-10-16 | F | xxx-27-4250 | 9924452563 | 8130521429 | 388 N LUMSDEN DR | 33616 | 2011-08-06 | FRONT DESK |
| HD25-4948 | 2025-02-21 | Provider | 2305302 | THOMPSON | HENRY | JOSEPH | 2001-04-12 | M |   | 8416023355 | 8131121022 | 6910 S BAYSHORE LN | 33598 | 2013-12-25 | MOBILE UNIT |
| HD25-4967 | 2025-02-21 | Lab room | 2043924 | PALACIOS | MARIELA | G | 2010-01-25 | F | xxx-82-8290 |   | 6560811686 | 947 S WILLOW RD APT 129 | 33616 | 2011-03-28 | FRONT DESK |
| HD25-4982 | 2025-02-24 | Provider | 2007500 | MURPHY | EMMA | LUZ | 2010-06-19 | F | xxx-76-5611 |   | 8131843970 | 13842 W OAK BLVD | 33605 | 2011-01-15 | CALL CENTER |
| HD25-5000 | 2025-02-25 | Lab room | 2071052 | SANTIAGO | IRMA |   | 1997-03-17 | F | xxx-73-0876 | 7255020537 | 8131103716 | 2083 N LITHIA CIR APT 41 | 33844 | 2011-05-20 | FRONT DESK |
| HD25-5018 | 2025-02-25 | Billing | 2159396 | MOORE | EMMA |   | 1989-03-20 | F | xxx-01-4132 |   | 8631465085 | 10424 N LAUREL AVE | 33844 | 2011-11-09 | FRONT DESK |
| HD25-5034 | 2025-02-27 | Lab room | 2271248 | GUTIERREZ DIAZ | JUAN | J | 1965-01-01 | M | xxx-69-9164 |   | 8130568420 | 6927 N HOWARD AVE APT 277 | 33566 | 2013-05-31 | FRONT DESK |
| HD25-5052 | 2025-02-28 | Pharmacy | 2224014 | PEREZ SANCHEZ | MERCEDES |   | 2001-01-14 | F | xxx-00-0000 | 8027190985 | 8630687976 | 11166 S WILLOW ST APT 280 | 33563 | 2012-08-15 | FRONT DESK |
| HD25-5070 | 2025-02-28 | Nurse triage | 2110128 | CASTRO | JOSE | H | 1930-05-03 | M |   |   | 8131775480 | 5202 E SLIGH ST APT 114 | 33617 | 2011-08-04 | CALL CENTER |
| HD25-5086 | 2025-02-28 | Nurse triage | 2263154 | JIMENEZ | NICOLAS | MICHAEL | 1967-06-13 | M | xxx-80-6895 |   | 8630931690 | 1025 W PALM ST | 33604 | 2013-04-11 | FRONT DESK |
| HD25-5104 | 2025-02-28 | Nurse triage | 2219928 | BOSTICK | DEBORAH |   | 1986-02-15 | F | xxx-28-4084 | 7437826718 | 8131575657 | 2853 N MERIDIAN AVE | 33613 | 2012-07-21 | FRONT DESK |

… (341 more rows and more columns in the original file)

## corvane\_8.1\_matching\_configuration\_guide.pdf

[Open the file](inputs/corvane_8.1_matching_configuration_guide.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
Identity Hub 8.1 Matching Configuration Guide  |  Doc IH81-MC rev C  |  January 2026
Page 1
Identity Hub 8.1
Matching Configuration Guide
Document IH81-MC, revision C, January 2026. For client administrators.
1. How a pair is found, scored and acted on
Matching has three steps, run nightly on new and changed records and on request for the whole index (a
backfill).
Blocking. Comparing every record with every other isn't practical. Two records are only compared if at least
one active blocking pass brings them together.
Scoring. Each field of the pair is compared and given a code and points (section 3). The points are added. The
highest possible score is 148.
Action. Pairs at or above REVIEW_FLOOR are listed. Pairs at or above AUTO_THRESHOLD are merged
without review if AUTO_ENABLED is YES and no hold applies. All other listed pairs go to the review queue.
Pairs below REVIEW_FLOOR are dropped and not shown.
2. Blocking passes
Pass
Records are compared when these agree
Default
P1
SSN (exact)
On
P2
Soundex of surname and full date of birth
On
P3
Phone (exact) and first 3 letters of first name
On
P4
First name (exact) and full date of birth
Off
P5
Medicaid ID (exact)
Off
P6
Soundex of surname, first 3 letters of first name, year of birth
Off
P7
Address (exact) and year of birth
Off
P8
Last 4 of SSN and year of birth
Off
P9
Soundex of surname, Soundex of first name, ZIP
Off
No more than five passes can be active. Passes that use the surname use the whole surname as entered.
COMPOUND_SURNAME has no effect on blocking.

--- page 2 of 4 ---
Identity Hub 8.1 Matching Configuration Guide  |  Doc IH81-MC rev C  |  January 2026
Page 2
3. Field comparison and points
Field
E: exact
P: partial
D:
different
M: missing
What counts as partial
SSN
+40
+22
-15
0
One digit differs, or two neighboring digits
swapped
DOB
+25
+12
-20
0
Month and day swapped, or one of month, day,
year differs
LAST
+15
+10
-8
0
Same Soundex code, or one letter added,
dropped, changed or swapped. Hyphen and
space are treated alike
FIRST
+15
+9
-12
0
On the nickname table, same Soundex code, or
one letter added, dropped, changed or swapped
MIDDLE
+4
+2
-4
0
One side is an initial that fits the other
SEX
+1
n/a
-8
0
PHONE
+10
n/a
0
0
ADDR
+8
+4
0
0
Same street address, unit number differs or
missing
MEDICAID
+30
n/a
0
0
Points are fixed in 8.1 and can't be edited by clients. A field is M when it is blank on either record, or when
DEFAULT_VALUES removes it.

--- page 3 of 4 ---
Identity Hub 8.1 Matching Configuration Guide  |  Doc IH81-MC rev C  |  January 2026
Page 3
4. Settings a client can change
Setting
Allowed
Default
Effect
BLOCKING_PASSES
Up to five of P1 to
P9
P1, P2, P3
See section 2.
DEFAULT_VALUES
List, by field: SSN,
DOB, FIRST,
PHONE,
ADDRESS,
MEDICAID
Empty
If either record holds a listed value, that field
scores M for the pair. Exact values only; no
wildcards. Up to 500 values.
DOB_JAN1
FULL, PARTIAL
FULL
PARTIAL: two identical 1 January birth dates
score P, not E.
COMPOUND_SURNAME
ON, OFF
OFF
ON: if a two-part or hyphenated surname
shares a whole part of three letters or more
with the other surname, LAST scores P where
it would have scored D.
MULTIPLE_BIRTH_GUARD
OFF, A, B, C
OFF
Holds a pair for review whatever its score. All
three look at pairs where DOB and LAST are
both E and either PHONE or ADDR is E.
A holds those where FIRST is D.
B holds those where FIRST is anything but E.
C holds those where FIRST is anything but E,
or MIDDLE is D.
AUTO_HOLD_FLAGS
List of chart flags
Empty
Holds a pair for review if either record carries a
listed flag.
REVIEW_FLOOR
55 to 80
55
Lowest score listed.
AUTO_ENABLED
YES, NO
NO
Master switch for merging without review.
AUTO_THRESHOLD
56 to 148
85
Lowest score merged without review.
AUTO_NIGHTLY_MAX
0 to 50,000
0 (no limit)
Most automatic merges in one night. The rest
wait for the next night, highest score first.
SNAPSHOT_DAYS
30 to 180
30
How long both original records are kept after a
merge.
Holds are tested after scoring, using the codes left once DEFAULT_VALUES, DOB_JAN1 and
COMPOUND_SURNAME have been applied. Holds don't change the score.
5. Undoing a merge
A merge can be undone from the administration screen while its snapshot exists. The two original records are
restored and an unmerge notice is written to the log. No message is sent downstream for an unmerge. After the
snapshot is deleted the charts have to be separated by hand, entry by entry.
6. Merge messages
Each merge, manual or automatic, produces one ADT^A40 message. It is handed to the client's interface
engine, which maps and delivers it to each subscribing system. Identity Hub records the delivery, not what the
receiving system did with it.

--- page 4 of 4 ---
Identity Hub 8.1 Matching Configuration Guide  |  Doc IH81-MC rev C  |  January 2026
Page 4
7. Testing settings
Any set of values can be tried with AUTO_ENABLED set to NO. The run lists every pair with its score, field
codes and what would have happened to it. Compare Two scores any two records on demand with the settings
in force.
8. Settings sheet
Send one row per setting with the setting name exactly as printed in section 4 and the value. For
DEFAULT_VALUES send one row per value with the field name. Dates are YYYY-MM-DD; phone numbers are
ten digits without punctuation.
```

## corvane\_8.1\_proposal\_CQ-11873.pdf

[Open the file](inputs/corvane_8.1_proposal_CQ-11873.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Corvane Identity, Inc.  |  Quote CQ-11873  |  Prepared for Alafia Community Health Centers
Page 1
Corvane Identity Hub 8.1
Upgrade proposal for Alafia Community Health Centers, Inc.
Quote CQ-11873. Prepared by Joe Nichols, Client Solutions. 3 March 2026. Prices good to 30 April 2026.
1. What we propose
Move Alafia from Identity Hub 7.4 to 8.1 and switch on automatic merging. Add RefMatch to clear what
automatic merging leaves behind. Alafia's index would be under 1.0% duplicates by the 2 October conversion
extract.
Today, 7.4 flags possible duplicates one at a time and a person has to close every one. Your team closes
about 250 a week. At that pace the existing backlog would take more than two and a half years.
2. What the test run showed
On 6 February we ran 8.1 at its standard settings against a copy of your production index.
Measure
Result
Person records read
431,620
Duplicates found
37,020
Duplicate rate
8.6%
Scored 85 or over (merge automatically)
19,140
Scored 55 to 84 (for review)
17,880
Pairs at 85 or over read by reviewers
960
Of those, confirmed as the same person
952 (99.2%)
The 85 setting is our standard. It is in use at 140 client sites. The pairs at 85 and over that were read by our
own services staff came back 480 out of 480.
3. Proposed settings
We recommend going live at the 8.1 defaults, which are the settings used in the test run:
Setting
Value
BLOCKING_PASSES
P1, P2, P3
AUTO_ENABLED / AUTO_THRESHOLD
YES / 85
REVIEW_FLOOR
55
All other settings
8.1 default
Settings can be changed later from the administration screen. Each change takes effect on the next nightly run.
4. RefMatch
RefMatch compares both records in a review pair with a reference file of 320 million US adults, built from credit
header, utility, property and telephone records. Where both records point to the same reference person, the
pair is merged without review.
At Tri-County Regional Health, a six-hospital system whose patients are mostly commercially insured or on
Medicare, RefMatch cleared 71% of the review queue. Applied to Alafia's 17,880 review pairs, that would clear
about 12,700 and leave about 5,200, or 1.3% of the index. Your own team would finish those before October.

--- page 2 of 2 ---
Corvane Identity, Inc.  |  Quote CQ-11873  |  Prepared for Alafia Community Health Centers
Page 2
5. Timeline
Step
Date
Order signed
3 April 2026
8.1 in production
15 May 2026
Automatic merge of the 19,140 pairs at 85 and over
Weekend of 16 May 2026
RefMatch pass over the review queue
Weekend of 30 May 2026
Remaining pairs closed by Alafia staff
June to September 2026
6. Price
Item
Basis
Amount
Identity Hub 8.1 upgrade: install, settings, two days of
training
One-time
$46,000.00
RefMatch
$0.31 x 431,620 person records, per
year
$133,802.20
RefMatch discount if ordered with 8.1
10% off the first year
-$13,380.22
Total, first year
$166,421.98
8.1 and RefMatch can be ordered separately. Annual maintenance on Identity Hub does not change. Version
7.4 leaves support on 31 December 2026.
7. What we need from Alafia
A signed settings sheet, using the setting names in the 8.1 Matching Configuration Guide, at least ten working
days before go-live. A named contact for interface questions. Downstream systems should be ready to receive
merge messages.
```

## corvane\_test\_run\_R0206.xlsx

[Open the file](inputs/corvane_test_run_R0206.xlsx) · Excel workbook, 9 KB

**Sheet: Run settings**

| Corvane Identity Hub 8.1 - test run on copy of Alafia production index |   |
|---|---|
| Run ID | R0206 |
| Run date | 2026-02-06 22:14 to 2026-02-07 03:51 |
| Index copy taken | 2026-02-01 |
| Person records read | 431620 |
| Pairs listed (score 55 and over) | 37020 |
| Settings used | 8.1 defaults throughout |
| BLOCKING\_PASSES | P1, P2, P3 |
| COMPOUND\_SURNAME | OFF |
| DOB\_JAN1 | FULL |
| DEFAULT\_VALUES | (empty) |
| MULTIPLE\_BIRTH\_GUARD | OFF |
| AUTO\_HOLD\_FLAGS | (empty) |
| REVIEW\_FLOOR | 55 |
| AUTO\_THRESHOLD | 85 |
| AUTO\_ENABLED | NO (test) |
| Notes from J. Nichols, Corvane |   |
| 1. Each newer record is listed once, against its best-scoring older record. One line = one suspected surplus record. |   |
| 2. Nothing was merged. The test index is kept until 30 Sept 2026 and can be re-run with other settings at no charge (allow 5 working days). |   |
| 3. The Compare Two screen will score any two records you type in, whether or not the run listed them. |   |
| 4. 5,584 further pairs scored 45 to 54. They are not listed; the floor can't go lower than 55. |   |

**Sheet: Score bands**

| Score band | Pairs listed | Pairs drawn for sample |
|---|---|---|
| 100 and over | 10580 | 480 |
| 85-99 | 8560 | 480 |
| 75-84 | 2632 | 480 |
| 65-74 | 6446 | 480 |
| 55-64 | 8802 | 480 |
| Total | 37020 | 2400 |

**Sheet: Score by point**

| Score | Pairs listed |
|---|---|
| 148 | 137 |
| 146 | 11 |
| 144 | 239 |
| 143 | 16 |
| 142 | 12 |
| 141 | 1 |
| 140 | 193 |
| 139 | 30 |
| 138 | 340 |
| 136 | 276 |
| 135 | 46 |
| 134 | 538 |
| 133 | 41 |
| 132 | 30 |
| 131 | 88 |
| 130 | 457 |
| 129 | 86 |
| 128 | 81 |
| 127 | 35 |
| 126 | 596 |
| 125 | 135 |
| 124 | 40 |
| 123 | 65 |
| 122 | 17 |
| 121 | 228 |
| 120 | 64 |
| 119 | 20 |
| 118 | 286 |
| 117 | 138 |
| 116 | 67 |
| 115 | 85 |
| 114 | 490 |
| 113 | 213 |
| 112 | 57 |
| 111 | 123 |
| 110 | 382 |
| 109 | 71 |
| 108 | 879 |
| 107 | 121 |
| 106 | 547 |
| 105 | 113 |
| 104 | 1404 |
| 103 | 257 |
| 102 | 115 |
| 101 | 190 |
| 100 | 1220 |
| 99 | 236 |
| 98 | 776 |
| 97 | 88 |
| 96 | 1689 |
| 95 | 422 |
| 94 | 1054 |
| 93 | 243 |
| 92 | 104 |
| 91 | 603 |
| 90 | 963 |
| 89 | 178 |
| 88 | 181 |
| 87 | 414 |

… (32 more rows in the original file)

**Sheet: Optional passes**

| Pass | Records are compared when these agree | Added pairs at 55+, COMPOUND\_SURNAME off | Added pairs at 55+, COMPOUND\_SURNAME on |
|---|---|---|---|
| P4 | First name (exact) and full date of birth | 916 | 1846 |
| P5 | Medicaid ID (exact) | 1947 | 2037 |
| P6 | Soundex of surname, first 3 letters of first name, year of birth | 940 | 940 |
| P7 | Address (exact) and year of birth | 1039 | 1705 |
| P8 | Last 4 of SSN and year of birth | 464 | 466 |
| P9 | Soundex of surname, Soundex of first name, ZIP | 1030 | 1030 |
| Each pass was counted on its own, as pairs not already listed by P1, P2 or P3. Passes overlap, so the counts don't add. All other settings at default. |   |   |   |
| With P1 to P3 only, turning COMPOUND\_SURNAME on adds 799 pairs at 55+. |   |   |   |

## data\_integrity\_team\_notes\_2026-03-04.docx

[Open the file](inputs/data_integrity_team_notes_2026-03-04.docx) · Word document, 38 KB

#### Data Integrity: notes on the pair sample, the clinic tickets and our hours

Duane Knight, 4 March 2026. For Yuki, so you don't have to chase me while I'm out.

##### The 2,400-pair sample

Joe's test run listed 37,020 pairs. I had 480 pulled at random from each of the five score bands. We read them between 9 and 27 February. Reading only, nothing was merged. A read takes about 4 minutes.

DK, HIM2, HIM3 and HIM4 are us. We ran short of hours, so in the last week Corvane's services people (CPS in the file) read 480 of them: half of the 85-99 band and half of the 100 and over band, picked at random. They used our rules below and worked from the same screens.

Rules we read by:

- Same: name, birth date and at least one other thing agree, and nothing in either chart says two people.

- Different: two people. Two live ID numbers that don't belong to one person, two photos, two signatures, both seen on the same day as separate patients, or somebody told us.

- Cannot tell: we looked and there isn't enough. These stay as two charts until the patient comes in.

##### The 400 clinic tickets

During 2025 nurses, billing, the lab room and others opened help desk tickets when they tripped over a patient with two charts. I kept the first 400 that we confirmed by hand as the same person. We haven't merged them; I wanted them left alone for the test. Nobody used Corvane to find them. I typed each one into Compare Two so you have the same codes as the sample, and put the test run line number next to the ones I could find in Joe's list.

##### What we can get through

Four of us, and none of us full time on duplicates. We also do corrections, release of information and the birth certificate queue, which I can't drop. The last 12 ordinary weeks before the sample:

| **Week of** | **Pairs closed** | **Hours closing pairs** | **Hours on other work** | **Out**                     |
|-------------|------------------|-------------------------|-------------------------|-----------------------------|
| 17 Nov 2025 | 270              | 37.0                    | 113.0                   |                             |
| 24 Nov 2025 | 158              | 21.5                    | 88.5                    | D. out 2 days; Thanksgiving |
| 01 Dec 2025 | 261              | 34.5                    | 115.5                   |                             |
| 08 Dec 2025 | 267              | 35.5                    | 114.5                   |                             |
| 15 Dec 2025 | 295              | 39.5                    | 110.5                   |                             |
| 22 Dec 2025 | 211              | 27.5                    | 82.5                    | Christmas                   |
| 29 Dec 2025 | 190              | 25.0                    | 85.0                    | New Year                    |
| 05 Jan 2026 | 228              | 30.5                    | 119.5                   |                             |
| 12 Jan 2026 | 251              | 33.5                    | 116.5                   |                             |
| 19 Jan 2026 | 293              | 39.5                    | 78.5                    | 1 out sick                  |
| 26 Jan 2026 | 303              | 39.5                    | 110.5                   |                             |
| 02 Feb 2026 | 252              | 33.0                    | 117.0                   |                             |
| 12 weeks    | 2,979            | 396.5                   |                         |                             |

Closing a pair means reading it, deciding, and merging if it's the same person. That's the time that matters for the backlog. Contract reviewers we used in 2024 ran at the same speed as us after the first week.

##### Dental

DentaWorks gets a list from us on Fridays with every merge where the patient has a dental chart. Their records clerk does about 40 a week. She was roughly 900 behind at the end of February.

##### Chart flags

P2 is the substance use program. CNF is a confidential chart (staff, protected address, some teens). LGL is a legal hold. ADP is a child whose chart was reopened under a new name after adoption. We read all of these ourselves and never merge one without the privacy office.

## index\_value\_frequency\_2026-02-01.csv

[Open the file](inputs/index_value_frequency_2026-02-01.csv) · CSV table, 6 KB

| FIELD | VALUE | RECORDS |
|---|---|---|
| ADDRESS | HOMELESS | 1431 |
| ADDRESS | GENERAL DELIVERY | 995 |
| ADDRESS | 4410 HARVEST CAMP RD | 785 |
| ADDRESS | 15990 BALM RIVERVIEW RD | 670 |
| ADDRESS | 3630 N 50TH ST | 562 |
| ADDRESS | 2217 STRAWBERRY LOOP | 512 |
| ADDRESS | 1405 N FLORIDA AVE | 500 |
| ADDRESS | 6112 CITRUS GROVE LN | 436 |
| ADDRESS | 3005 SAM ALLEN RD | 387 |
| ADDRESS | 702 COLLEGE AVE E LOT | 356 |
| ADDRESS | 38200 TRILBY RD | 308 |
| ADDRESS | 801 W LUTZ LAKE CAMP | 139 |
| ADDRESS | 3587 N SUNSET CIR | 4 |
| ADDRESS | 8297 E CYPRESS CIR | 4 |
| ADDRESS | 4623 S SUNSET ST | 3 |
| ADDRESS | 3374 N ARMENIA CIR | 3 |
| ADDRESS | 12313 SUNSET CIR | 3 |
| ADDRESS | 6710 E ALAFIA RD | 3 |
| ADDRESS | 218 W MAPLE DR | 3 |
| ADDRESS | 10002 N LAUREL BLVD | 3 |
| ADDRESS | 5723 W HIBISCUS BLVD | 3 |
| ADDRESS | 184 N LIME BLVD | 3 |
| ADDRESS | 12706 KINGS DR | 3 |
| ADDRESS | 10998 N 34TH CIR | 3 |
| ADDRESS | 13751 E THONOTOSASSA CIR | 3 |
| ADDRESS | 4205 S 40TH DR | 3 |
| ADDRESS | 7161 WILLOW CIR | 3 |
| ADDRESS | 3156 50TH ST | 3 |
| ADDRESS | 3496 DOGWOOD AVE | 3 |
| ADDRESS | 12339 SHELL POINT BLVD | 3 |
| DOB | 1900-01-01 | 522 |
| DOB | 1984-01-01 | 277 |
| DOB | 1989-01-01 | 264 |
| DOB | 1981-01-01 | 254 |
| DOB | 1987-01-01 | 244 |
| DOB | 1978-01-01 | 241 |
| DOB | 1980-01-01 | 230 |
| DOB | 1976-01-01 | 227 |
| DOB | 1979-01-01 | 227 |
| DOB | 1985-01-01 | 226 |
| DOB | 1988-01-01 | 221 |
| DOB | 1977-01-01 | 221 |
| DOB | 1986-01-01 | 221 |
| DOB | 1982-01-01 | 220 |
| DOB | 1991-01-01 | 217 |
| DOB | 1973-01-01 | 209 |
| DOB | 1990-01-01 | 209 |
| DOB | 1972-01-01 | 209 |
| DOB | 1975-01-01 | 206 |
| DOB | 1983-01-01 | 205 |
| DOB | 1974-01-01 | 203 |
| DOB | 1970-01-01 | 199 |
| DOB | 1992-01-01 | 196 |
| DOB | 1966-01-01 | 192 |
| DOB | 1993-01-01 | 191 |
| DOB | 1994-01-01 | 190 |
| DOB | 1967-01-01 | 185 |
| DOB | 1969-01-01 | 185 |
| DOB | 1968-01-01 | 185 |

… (264 more rows in the original file)

## interface\_inventory\_2026-03.xlsx

[Open the file](inputs/interface_inventory_2026-03.xlsx) · Excel workbook, 7 KB

**Sheet: Interfaces**

| System | What it is | Owner here | Feed | ADT events taken | How a merge gets there | Current map | Last map change | Last tested | Persons on file | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| BAYREFLAB | Bay Reference Laboratories, results and orders | R. Gomez | HL7 2.5.1 over VPN | A04, A08, A40 | ADT^A40, automatic | LAB-ADT v7 | 2024-08-02 | 2025-09-18: A04, A08, A40 | 298400 | Lab accepts up to 1,500 merges a night, by agreement since 2024. More than that and they throttle us. |
| SCRIPTLINE | ScriptLine 340B pharmacy | R. Gomez | HL7 2.5.1 | A04, A08, A40 | ADT^A40, automatic | RX-ADT v4 | 2025-11-14 21:00 | 2025-11-14: A04, A08 | 177200 | v4 rebuilt the patient segments to add the account number (PID-18) for 340B billing. Replaced v3. 100% of messages acknowledged since. |
| DENTAWORKS | Dental charting and imaging | J. West | HL7 2.3 | A04, A08 | Friday list from HIM, merged by hand | DEN-ADT v2 | 2022-05-10 | 2022-05-10: A04, A08 | 125300 | Quote DW-2281 for an A40 listener: \$21,500, 10 weeks from order. Good to 30 June. |
| GULFHIE | Gulf Coast Health Information Exchange | R. Gomez | HL7 2.5.1 | A01, A04, A08, A40 | ADT^A40, automatic | HIE-ADT v5 | 2025-03-21 | 2025-03-21: A04, A08, A40 | 401900 |   |
| MYALAFIA | Patient portal | R. Gomez | HL7 2.5.1 | A04, A08, A40 | ADT^A40, automatic | PORT-ADT v3 | 2024-11-06 | 2025-06-12: A08, A40 | 139800 | Portal log-ins on both charts are joined under the surviving number. |
| FLSHOTS | Florida SHOTS, state immunization registry | R. Gomez | HL7 2.5.1 VXU | none | Not sent. The state matches patients on its side | VXU v6 | 2025-01-15 | 2025-01-15: VXU | 188600 |   |
| DWH | Reporting warehouse | R. Gomez | Nightly flat file | n/a | Number crosswalk in the nightly file | n/a | 2023-10-30 | nightly row count | 431620 | Reads the crosswalk; nothing to do per merge. |

**Sheet: Change log**

| Date | System | Change | By |
|---|---|---|---|
| 2026-02-05 | All | Archive retention extended to 180 days | R. Gomez |
| 2025-11-14 | SCRIPTLINE | RX-ADT v3 replaced by v4. PID rebuilt from account table; PID-18 added. Cutover 21:00. | R. Gomez |
| 2025-09-18 | BAYREFLAB | Annual retest, no change | R. Gomez |
| 2025-06-12 | MYALAFIA | Retest after portal release 9.2 | R. Gomez |
| 2025-03-21 | GULFHIE | HIE-ADT v5, ZIP+4 added | R. Gomez |
| 2025-01-15 | FLSHOTS | VXU v6, new funding codes | R. Gomez |

## merge\_log\_2025-07\_to\_2026-02.csv

[Open the file](inputs/merge_log_2025-07_to_2026-02.csv) · CSV table, 526 KB

| MERGE\_ID | MERGED\_AT | SURVIVING\_MRN | RETIRED\_MRN | USER | REASON | DENTAL\_CHART | PHARMACY\_PROFILE |
|---|---|---|---|---|---|---|---|
| MG58211 | 2025-07-01 07:31:36 | 3145261 | 3139800 | HIM3 | Newborn renamed | N | Y |
| MG58212 | 2025-07-01 08:06:43 | 2083332 | 2100778 | HIM4 | Duplicate registration | Y | N |
| MG58213 | 2025-07-01 08:30:54 | 3040729 | 3026784 | DK | Online booking duplicate | N | Y |
| MG58214 | 2025-07-01 08:35:35 | 2026194 | 2037565 | HIM4 | Name change | N | N |
| MG58215 | 2025-07-01 09:01:06 | 2220444 | 2233471 | HIM4 | Duplicate registration | Y | N |
| MG58216 | 2025-07-01 09:12:11 | 2694158 | 2711646 | HIM4 | Name change | N | Y |
| MG58217 | 2025-07-01 09:17:05 | 3221204 | 3238605 | HIM2 | Online booking duplicate | N | N |
| MG58218 | 2025-07-01 09:17:54 | 3174063 | 3162986 | HIM4 | Duplicate registration | N | N |
| MG58219 | 2025-07-01 09:23:42 | 2383558 | 2376942 | HIM2 | Newborn renamed | N | Y |
| MG58220 | 2025-07-01 09:34:30 | 3138258 | 3152731 | DK | Online booking duplicate | N | N |
| MG58221 | 2025-07-01 09:41:24 | 2286100 | 2272734 | HIM3 | Name change | N | N |
| MG58222 | 2025-07-01 09:57:02 | 2118979 | 2105802 | HIM2 | Online booking duplicate | Y | Y |
| MG58223 | 2025-07-01 09:57:29 | 2260836 | 2249930 | HIM3 | Name change | N | N |
| MG58224 | 2025-07-01 10:19:57 | 2902200 | 2907067 | HIM2 | Duplicate registration | Y | Y |
| MG58225 | 2025-07-01 10:30:02 | 3016261 | 3004158 | DK | Name change | N | N |
| MG58226 | 2025-07-01 10:49:26 | 2972618 | 2990403 | HIM3 | Duplicate registration | N | Y |
| MG58227 | 2025-07-01 10:50:06 | 2651509 | 2646138 | DK | Duplicate registration | Y | Y |
| MG58228 | 2025-07-01 11:27:37 | 2056081 | 2045562 | HIM3 | Duplicate registration | Y | N |
| MG58229 | 2025-07-01 11:31:42 | 2160570 | 2169739 | HIM3 | Duplicate registration | Y | N |
| MG58230 | 2025-07-01 11:48:33 | 2627870 | 2638125 | HIM2 | Duplicate registration | Y | N |
| MG58231 | 2025-07-01 11:56:42 | 2292244 | 2288034 | DK | Duplicate registration | N | N |
| MG58232 | 2025-07-01 11:56:50 | 2607740 | 2611782 | HIM2 | Newborn renamed | N | N |
| MG58233 | 2025-07-01 11:59:32 | 2996438 | 3000051 | DK | Duplicate registration | Y | N |
| MG58234 | 2025-07-01 12:05:08 | 2731028 | 2745981 | HIM2 | Duplicate registration | N | N |
| MG58235 | 2025-07-01 12:38:38 | 2749226 | 2752599 | HIM3 | Duplicate registration | Y | Y |
| MG58236 | 2025-07-01 12:48:08 | 2049008 | 2057034 | DK | Duplicate registration | Y | N |
| MG58237 | 2025-07-01 13:01:41 | 2732774 | 2742132 | HIM3 | Online booking duplicate | N | Y |
| MG58238 | 2025-07-01 13:48:32 | 2790318 | 2791288 | DK | Duplicate registration | N | Y |
| MG58239 | 2025-07-01 13:52:09 | 2083026 | 2074058 | DK | Name change | N | N |
| MG58240 | 2025-07-01 13:52:11 | 3082706 | 3094533 | HIM2 | Duplicate registration | Y | N |
| MG58241 | 2025-07-01 13:56:50 | 2244656 | 2254077 | HIM4 | Name change | N | Y |
| MG58242 | 2025-07-01 14:03:02 | 2620086 | 2621581 | HIM4 | Name change | N | N |
| MG58243 | 2025-07-01 14:20:06 | 3289184 | 3295134 | HIM3 | Duplicate registration | N | Y |
| MG58244 | 2025-07-01 14:32:03 | 2837954 | 2839080 | HIM4 | Clinic request | N | N |
| MG58245 | 2025-07-01 14:58:10 | 2382308 | 2391462 | HIM4 | Duplicate registration | N | N |
| MG58246 | 2025-07-01 15:27:37 | 2173513 | 2163054 | HIM3 | Duplicate registration | N | N |
| MG58247 | 2025-07-01 15:39:08 | 2289458 | 2292531 | HIM2 | Online booking duplicate | Y | Y |
| MG58248 | 2025-07-01 16:00:53 | 2350298 | 2366838 | HIM4 | Duplicate registration | N | N |
| MG58249 | 2025-07-01 16:16:00 | 2180832 | 2177258 | HIM3 | Online booking duplicate | N | N |
| MG58250 | 2025-07-01 16:18:41 | 2091342 | 2095537 | HIM2 | Clinic request | N | Y |
| MG58251 | 2025-07-01 16:29:34 | 3068130 | 3080308 | HIM3 | Name change | N | N |
| MG58252 | 2025-07-01 16:29:38 | 3210278 | 3217221 | HIM4 | Name change | Y | N |
| MG58253 | 2025-07-01 16:32:22 | 3288492 | 3289675 | HIM3 | Online booking duplicate | N | Y |
| MG58254 | 2025-07-01 16:44:36 | 2989802 | 3001953 | HIM2 | Online booking duplicate | N | N |
| MG58255 | 2025-07-01 16:45:56 | 2700490 | 2697906 | HIM4 | Online booking duplicate | Y | Y |
| MG58256 | 2025-07-02 07:30:57 | 3102630 | 3114313 | HIM2 | Duplicate registration | Y | Y |
| MG58257 | 2025-07-02 07:32:34 | 3090174 | 3103090 | HIM3 | Newborn renamed | Y | N |
| MG58258 | 2025-07-02 07:46:28 | 2668028 | 2683416 | DK | Name change | N | N |
| MG58259 | 2025-07-02 07:47:55 | 3116640 | 3129484 | HIM3 | Online booking duplicate | N | N |
| MG58260 | 2025-07-02 07:55:58 | 3199194 | 3201133 | HIM3 | Clinic request | N | Y |
| MG58261 | 2025-07-02 08:13:45 | 2137956 | 2154190 | HIM2 | Clinic request | Y | Y |
| MG58262 | 2025-07-02 08:16:04 | 2810360 | 2811327 | HIM3 | Duplicate registration | N | N |
| MG58263 | 2025-07-02 08:27:31 | 3200724 | 3212104 | HIM2 | Name change | Y | Y |
| MG58264 | 2025-07-02 08:50:16 | 3035508 | 3051568 | HIM3 | Duplicate registration | Y | N |
| MG58265 | 2025-07-02 08:51:11 | 3108182 | 3116085 | HIM4 | Online booking duplicate | N | Y |
| MG58266 | 2025-07-02 10:21:55 | 2827548 | 2827696 | DK | Duplicate registration | Y | N |
| MG58267 | 2025-07-02 10:34:45 | 3155442 | 3169990 | HIM2 | Name change | Y | Y |
| MG58268 | 2025-07-02 10:46:23 | 2205804 | 2222707 | HIM3 | Online booking duplicate | N | Y |
| MG58269 | 2025-07-02 10:53:55 | 2373212 | 2384115 | HIM4 | Clinic request | Y | N |

… (7,248 more rows in the original file)

## registration\_volumes\_and\_sites\_2025.xlsx

[Open the file](inputs/registration_volumes_and_sites_2025.xlsx) · Excel workbook, 11 KB

**Sheet: Sites**

| Site code | Site | City | ZIP | Main phone | EHR location ID |
|---|---|---|---|---|---|
| S01 | Plant City Main | Plant City | 33563 | (813) 555-0100 | 4100 |
| S02 | Plant City Pediatrics | Plant City | 33566 | (813) 555-0103 | 4107 |
| S03 | Dover | Dover | 33527 | (813) 555-0106 | 4114 |
| S04 | Wimauma | Wimauma | 33598 | (813) 555-0109 | 4121 |
| S05 | Ruskin | Ruskin | 33570 | (813) 555-0112 | 4128 |
| S06 | Riverview | Riverview | 33569 | (813) 555-0115 | 4135 |
| S07 | Gibsonton | Gibsonton | 33534 | (813) 555-0118 | 4142 |
| S08 | Brandon | Brandon | 33510 | (813) 555-0121 | 4149 |
| S09 | Seffner | Seffner | 33584 | (813) 555-0124 | 4156 |
| S10 | Temple Terrace | Temple Terrace | 33617 | (813) 555-0127 | 4163 |
| S11 | Sulphur Springs | Tampa | 33604 | (813) 555-0130 | 4170 |
| S12 | Tampa Heights | Tampa | 33602 | (813) 555-0133 | 4177 |
| S13 | Ybor City | Tampa | 33605 | (813) 555-0136 | 4184 |
| S14 | West Tampa | Tampa | 33607 | (813) 555-0139 | 4191 |
| S15 | Town 'n' Country | Tampa | 33615 | (813) 555-0142 | 4198 |
| S16 | Egypt Lake | Tampa | 33614 | (813) 555-0145 | 4205 |
| S17 | University | Tampa | 33613 | (813) 555-0148 | 4212 |
| S18 | Progress Village | Tampa | 33619 | (813) 555-0151 | 4219 |
| S19 | Port Tampa | Tampa | 33616 | (813) 555-0154 | 4226 |
| S20 | Lutz | Lutz | 33549 | (813) 555-0157 | 4233 |
| S21 | Dade City | Dade City | 33523 | (352) 555-0160 | 4240 |
| S22 | Zephyrhills | Zephyrhills | 33542 | (813) 555-0163 | 4247 |
| S23 | Lacoochee | Dade City | 33537 | (352) 555-0166 | 4254 |
| S24 | Wesley Chapel | Wesley Chapel | 33544 | (813) 555-0169 | 4261 |
| S25 | Lakeland North | Lakeland | 33805 | (863) 555-0172 | 4268 |
| S26 | Lakeland South | Lakeland | 33813 | (863) 555-0175 | 4275 |
| S27 | Mulberry | Mulberry | 33860 | (863) 555-0178 | 4282 |
| S28 | Winter Haven | Winter Haven | 33881 | (863) 555-0181 | 4289 |
| S29 | Haines City | Haines City | 33844 | (863) 555-0184 | 4296 |
| S30 | Bartow | Bartow | 33830 | (863) 555-0187 | 4303 |
| S31 | Balm Mobile Base | Wimauma | 33598 | (813) 555-0190 | 4310 |

**Sheet: New charts 2025**

| Site code | Site | Front Desk | Call Center | Online Booking | Mobile Unit | Hospital Referral Feed | Total |
|---|---|---|---|---|---|---|---|
| S01 | Plant City Main | 1984 | 660 | 578 | 90 | 186 | 3498 |
| S02 | Plant City Pediatrics | 1121 | 350 | 308 | 40 | 120 | 1939 |
| S03 | Dover | 793 | 227 | 211 | 33 | 88 | 1352 |
| S04 | Wimauma | 1202 | 369 | 358 | 55 | 132 | 2116 |
| S05 | Ruskin | 1118 | 316 | 303 | 40 | 129 | 1906 |
| S06 | Riverview | 805 | 268 | 210 | 49 | 86 | 1418 |
| S07 | Gibsonton | 501 | 157 | 143 | 19 | 40 | 860 |
| S08 | Brandon | 916 | 318 | 268 | 29 | 93 | 1624 |
| S09 | Seffner | 461 | 140 | 126 | 23 | 44 | 794 |
| S10 | Temple Terrace | 614 | 182 | 172 | 27 | 57 | 1052 |
| S11 | Sulphur Springs | 899 | 292 | 221 | 35 | 87 | 1534 |
| S12 | Tampa Heights | 695 | 201 | 174 | 32 | 77 | 1179 |
| S13 | Ybor City | 802 | 262 | 265 | 47 | 83 | 1459 |
| S14 | West Tampa | 1020 | 302 | 273 | 36 | 107 | 1738 |
| S15 | Town 'n' Country | 996 | 307 | 280 | 37 | 90 | 1710 |
| S16 | Egypt Lake | 846 | 285 | 229 | 35 | 86 | 1481 |
| S17 | University | 916 | 295 | 247 | 38 | 111 | 1607 |
| S18 | Progress Village | 579 | 186 | 143 | 29 | 59 | 996 |
| S19 | Port Tampa | 358 | 104 | 85 | 6 | 41 | 594 |
| S20 | Lutz | 284 | 83 | 67 | 15 | 30 | 479 |
| S21 | Dade City | 773 | 231 | 232 | 29 | 83 | 1348 |
| S22 | Zephyrhills | 617 | 198 | 171 | 24 | 75 | 1085 |
| S23 | Lacoochee | 249 | 78 | 76 | 12 | 37 | 452 |
| S24 | Wesley Chapel | 293 | 101 | 65 | 7 | 28 | 494 |
| S25 | Lakeland North | 774 | 248 | 206 | 25 | 87 | 1340 |
| S26 | Lakeland South | 445 | 143 | 141 | 20 | 48 | 797 |
| S27 | Mulberry | 402 | 135 | 95 | 13 | 50 | 695 |
| S28 | Winter Haven | 505 | 177 | 131 | 24 | 56 | 893 |
| S29 | Haines City | 669 | 191 | 180 | 25 | 61 | 1126 |
| S30 | Bartow | 321 | 88 | 79 | 14 | 36 | 538 |
| S31 | Balm Mobile Base | 188 | 66 | 85 | 1096 | 27 | 1462 |
|   | All sites | 22146 | 6960 | 6122 | 2004 | 2334 | 39566 |

**Sheet: Duplicates by site 2025**

| Duplicate charts closed by Data Integrity in 2025, by site where the newer chart was opened. Source: 7.4 queue. Prepared by E. Jensen, Patient Access, Jan 2026. |   |   |
|---|---|---|
| Site | Duplicates closed | Rank |
| Plant City Main | 675 | 1 |
| Wimauma | 400 | 2 |
| Plant City Pediatrics | 354 | 3 |
| Ruskin | 332 | 4 |
| Brandon | 322 | 5 |
| Town 'n' Country | 318 | 6 |
| University | 298 | 7 |
| West Tampa | 292 | 8 |
| Ybor City | 282 | 9 |
| Sulphur Springs | 279 | 10 |
| Balm Mobile Base | 264 | 11 |
| Riverview | 261 | 12 |
| Dade City | 259 | 13 |
| Dover | 247 | 14 |
| Egypt Lake | 243 | 15 |
| Lakeland North | 240 | 16 |
| Haines City | 196 | 17 |
| Zephyrhills | 195 | 18 |
| Tampa Heights | 195 | 19 |
| Temple Terrace | 187 | 20 |
| Progress Village | 182 | 21 |
| Winter Haven | 179 | 22 |
| Gibsonton | 159 | 23 |
| Seffner | 150 | 24 |
| Lakeland South | 147 | 25 |
| Mulberry | 124 | 26 |
| Port Tampa | 106 | 27 |
| Bartow | 100 | 28 |
| Lacoochee | 83 | 29 |
| Wesley Chapel | 78 | 30 |
| Lutz | 77 | 31 |

**Sheet: How charts are opened**

| Channel | Live since | What happens before a new chart is made |
|---|---|---|
| Front desk | - | Clerk searches by name and date of birth in the EHR, picks from a list, asks for photo ID and card. New chart if nothing looks right. |
| Call center | - | Agent searches by name, date of birth or phone. No ID to look at. |
| Online booking | 2024-03-18 | Patient types name, date of birth, phone. Links to a chart only if surname, first name, date of birth and phone are all the same as the chart; otherwise opens a new one. SSN is not asked for. |
| Mobile unit | - | Offline tablet; charts are made in the field and loaded overnight without a search. |
| Hospital referral feed | - | Charts made from hospital discharge and newborn referrals. Newborns come across without a given name when the birth certificate isn't done. |

## steering\_committee\_direction\_2026-02-26.docx

[Open the file](inputs/steering_committee_direction_2026-02-26.docx) · Word document, 38 KB

#### IT Steering Committee: patient index clean-up before the Brightwater conversion

Direction to staff from the meeting of 26 February 2026  
Alafia Community Health Centers, Inc., Tampa  
Chair: Robert Hoffman, CIO. Present: Grace Martinez MD (CMO), Janice McCoy (HIM), Raul Gomez (Integration), Jamal West (Dental Operations), Ethan Jensen (Patient Access). Joe Nichols (Corvane) joined for item 2.

##### 1. Why now

We move to the Brightwater EHR this fall. The patient extract is taken on Friday 2 October 2026 and the index is frozen that day. Whatever duplicates are in it go with us. Corvane has also told us version 7.4 leaves support on 31 December 2026, and Brightwater will keep using Corvane as the index after the move.

##### 2. What the committee wants

1.  Duplicates at or below 1.0% of person records in the 2 October extract. This is the figure in Brightwater's data readiness checklist. They will convert above it, but we own the clean-up afterwards.

2.  Dr. Martinez's condition for letting software merge charts with nobody looking: no more than 1 wrong merge in every 1,000, and that has to be demonstrated to her on our own patients before it is switched on.

3.  After any merge, every clinical system must show the patient's results and medications under the surviving number.

4.  One-time spending of no more than \$140,000 in total between now and 2 October, whatever it is spent on. First-year subscriptions count. No new positions.

5.  Contract chart reviewers can be used through the existing staffing agreement at \$44.00 an hour. That comes out of the same \$140,000.

##### 3. Requests already on the table

| **Request**                                                                         | **From**                | **Cost**                                         | **Lead time**          |
|-------------------------------------------------------------------------------------|-------------------------|--------------------------------------------------|------------------------|
| Corvane 8.1 upgrade                                                                 | J. Nichols / R. Hoffman | \$46,000 one-time                                | 6 weeks from signature |
| Corvane RefMatch add-on                                                             | J. Nichols              | \$0.31 per person record per year (see proposal) | Can start with 8.1     |
| Merge listener for DentaWorks (quote DW-2281)                                       | J. West                 | \$21,500 one-time                                | 10 weeks from order    |
| Online booking: live index search before a chart is opened (Bookwell quote 26-0117) | R. Gomez                | \$27,000 one-time                                | 12 weeks from order    |
| Front desk retraining, all sites, starting with Plant City                          | E. Jensen               | \$24,000 one-time                                | 8 weeks                |

Ethan's view is that this is a front desk problem. Plant City Main has the most duplicates every year and the desks there turn over quickly. Jamal asked that dental not be left with another pile to fix by hand. No decisions were taken on any of the five.

##### 4. Next step

Janice to bring HIM's recommendation to the 19 March meeting: what to buy, how to set it, what order to do things in, and where the duplicate rate will really land on 2 October. The committee would like one recommendation, not a menu.
