# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CSP\_grant\_costs\_FY27.xlsx

[Open the file](inputs/CSP_grant_costs_FY27.xlsx) · Excel workbook, 8 KB

**Sheet: Staff**

| CSP transport grant: staff rates and planned time, 12 months from 10/01/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| P. Yang, Finance, 06/11/2026. Salaries are FY27 rates, no mid-year increase. |   |   |   |   |   |   |
| Name | Title | Role on project | Base salary (12 mo) | Planned effort | Fringe rate | Note |
| Latoya Peterson, PhD | Director, Research &amp; Development | Principal Investigator | 128000 | 0.04 | 0.26 |   |
| Darnell Richards, PhD | Research Scientist | Co-Investigator | 84000 | 0.08 | 0.26 |   |
| Elizabeth Pena, MLS(ASCP) | Laboratory Technologist | Study technologist | 58000 | 0.2 | 0.26 |   |
| Astrid Roberts, MD | Medical Director | Co-Investigator, medical oversight |   | 0.02 |   | In kind, no charge to the grant |
| Bernice Rivera | Distribution Manager | Courier and site coordination |   | 0.03 |   | In kind, no charge to the grant |
| Mary Welch, MS | Consulting biostatistician (contract) | Randomization list, analysis plan, final analysis | \$110/hour | 24 hours |   | Not an employee, no fringe. Quote MW-0526 |

**Sheet: Supplies and other**

| Supplies, services and travel. Prices good through 12/31/2026. |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Unit | Unit cost | How many | Vendor / quote | Note |
| PER COLLECTION (one donation = 2 bags, each tested on 3 days) |   |   |   |   |   |
| Double-platelet apheresis kit with ACD-A | kit | 198 | 1 per collection | Q-77120 |   |
| Split/storage bag set and weld wafers | set | 21 | 1 per collection | Q-77120 |   |
| TEG kaolin cup, pin and reagent | run | 14 | 12 per collection | Q-3381 | Duplicate runs |
| LTA cuvette and collagen | run | 9.5 | 6 per collection | Q-3381 |   |
| Flow cytometry panel (CD41, CD62P, annexin V) | sample | 23 | 6 per collection | Q-FC-0614 |   |
| Blood gas cartridge (pH, glucose, lactate) | cartridge | 11.5 | 6 per collection | standing order |   |
| Day 14 culture set (aerobic + anaerobic) | set | 8 | 2 per collection | standing order | One set per bag |
| Donor compensation | donor | 50 | 1 per collection | gift card | Put under Other, not Supplies |
| ONE TIME |   |   |   |   |   |
| Temperature and 3-axis vibration logger | each | 685 | 4 | Q-26-1093 | One per cooler and a spare |
| Logger calibration certificate | each | 95 | 4 | Q-26-1093 |   |
| Insulated shipper, validated 1-6 C for 24 h | each | 410 | 3 | Q-5517 |   |
| Dummy bags, 10% glycerol | lot | 120 | 1 | in-house | For the logging runs, reusable |
| IRB amendment and continuing review fee | fee | 450 | 1 | DPIRB schedule | Other |
| Courier runs, study bags and logging runs | run | 0 | as needed | Distribution | Ride on scheduled vans. In kind |
| Product collection staff and refrigerator space |   | 0 | as needed | Collections | In kind |
| TRAVEL: Foundation annual meeting, Omaha, September 2027, one person |   |   |   |   |   |
| Mileage, Rapid City to Omaha and back | mile | 0.7 | 1,050 | center rate |   |
| Hotel | night | 149 | 2 | estimate |   |
| Meals | day | 59 | 3 | center per diem |   |

## CSP\_pilot\_data\_RD-25-11.xlsx

[Open the file](inputs/CSP_pilot_data_RD-25-11.xlsx) · Excel workbook, 11 KB

**Sheet: Read me**

| CSP pilot: transported vs static, 6 split donations |   |
|---|---|
| Rimrock Community Blood Center, Research &amp; Development lab. Protocol RD-25-11. Runs Jan-Apr 2026. |   |
| Column | Meaning |
| donation | Study code. One double-yield apheresis collection, 100% plasma, ACD-A, split evenly into two bags on Day 0. Different donor each time. |
| arm | S = static, stayed in the Rapid City lab refrigerator. T = transported, out to Winner on Day 2 on the regular Route E van, held in their blood bank refrigerator, back on Day 9. |
| day | Day of storage (collection = Day 0). Day 1 is before the first trip, Day 10 is the day after the bag gets back. |
| plt\_count | Platelet count in bag, x10^9/L |
| pH\_22C | pH at 22 C |
| glucose / lactate | mmol/L |
| MA\_run1, MA\_run2 | Kaolin TEG maximum amplitude, mm, two runs from the same sample. Sample set to 200 x10^9/L in pooled plasma first. We use the mean of the two. |
| CD62P\_pct | % CD41+ events positive for CD62P |
| AnnexinV\_pct | % CD41+ events positive for annexin V |
| LTA\_coll\_pct | Light transmission aggregometry, collagen 10 ug/mL, max %. One run. |
| visible\_agg | Aggregates seen on inspection: 0 none, 1 few small, 2 many |
| Notes |   |
| CSP-03 Day 10: aggregometer lamp failed, no LTA on either bag. Everything else was run. |   |
| CSP-05 return leg: cooler read 6.4 C for 11 min at the Murdo handover. Bag kept in the study. See Transport log. |   |
| Day 14 cultures (aerobic and anaerobic) no growth, all 12 bags. |   |
| Bags labelled for research use only. None were released for transfusion. |   |
| Entered E. Pena, second check D. Richards 05/04/2026. |   |

**Sheet: Results**

| donation | arm | day | date\_tested | plt\_count | pH\_22C | glucose | lactate | MA\_run1 | MA\_run2 | CD62P\_pct | AnnexinV\_pct | LTA\_coll\_pct | visible\_agg | tech |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CSP-01 | S | 1 | 2026-01-14 | 1345 | 7.23 | 18.7 | 2.8 | 67 | 67.8 | 28.1 | 4.4 | 75 | 0 | EP |
| CSP-01 | T | 1 | 2026-01-14 | 1315 | 7.24 | 18.6 | 2.5 | 67.6 | 67.8 | 29.4 | 4.9 | 74 | 0 | EP |
| CSP-01 | S | 10 | 2026-01-23 | 1235 | 6.99 | 14.9 | 7.6 | 64.8 | 65 | 62.5 | 13 | 52 | 0 | EP |
| CSP-01 | T | 10 | 2026-01-23 | 1205 | 6.99 | 14 | 8.2 | 60.6 | 62.4 | 66 | 15.1 | 47 | 1 | EP |
| CSP-01 | S | 14 | 2026-01-27 | 1195 | 6.89 | 13.1 | 10.2 | 61.5 | 63.1 | 69.4 | 19.3 | 38 | 0 | EP |
| CSP-01 | T | 14 | 2026-01-27 | 1160 | 6.87 | 12.7 | 10.8 | 55.1 | 57.1 | 75.6 | 22 | 32 | 1 | EP |
| CSP-02 | S | 1 | 2026-01-28 | 1250 | 7.17 | 17.4 | 2.4 | 69 | 71.2 | 19.4 | 3.8 | 82 | 0 | EP |
| CSP-02 | T | 1 | 2026-01-28 | 1255 | 7.18 | 17.1 | 2.7 | 69.4 | 70 | 23.5 | 3.2 | 79 | 0 | EP |
| CSP-02 | S | 10 | 2026-02-06 | 1195 | 6.96 | 13.4 | 8.7 | 66.2 | 68.2 | 56.3 | 11.9 | 59 | 0 | EP |
| CSP-02 | T | 10 | 2026-02-06 | 1175 | 6.96 | 13.5 | 7.9 | 69.3 | 68.3 | 56 | 11.5 | 58 | 0 | EP |
| CSP-02 | S | 14 | 2026-02-10 | 1130 | 6.85 | 11.4 | 11.1 | 64.5 | 62.5 | 64.9 | 17.3 | 46 | 0 | EP |
| CSP-02 | T | 14 | 2026-02-10 | 1125 | 6.85 | 11.9 | 10.8 | 66.7 | 66.1 | 63.9 | 17.2 | 46 | 0 | EP |
| CSP-03 | S | 1 | 2026-02-11 | 1405 | 7.21 | 17.9 | 2.5 | 66.4 | 65.2 | 24.4 | 4.3 | 80 | 0 | EP |
| CSP-03 | T | 1 | 2026-02-11 | 1400 | 7.21 | 18 | 2.7 | 65.4 | 67.2 | 23.7 | 4 | 79 | 0 | EP |
| CSP-03 | S | 10 | 2026-02-20 | 1300 | 7.01 | 14 | 8 | 62.2 | 62.6 | 59 | 12.2 |   | 0 | EP |
| CSP-03 | T | 10 | 2026-02-20 | 1285 | 6.98 | 14 | 8.2 | 59.4 | 61 | 62.3 | 15.1 |   | 1 | EP |
| CSP-03 | S | 14 | 2026-02-24 | 1250 | 6.86 | 12.2 | 10.6 | 59.6 | 61.6 | 65.2 | 19 | 42 | 1 | EP |
| CSP-03 | T | 14 | 2026-02-24 | 1240 | 6.86 | 12 | 10.8 | 57.2 | 57 | 72.4 | 19.7 | 39 | 1 | EP |
| CSP-04 | S | 1 | 2026-02-25 | 1290 | 7.21 | 17.6 | 2.4 | 70 | 67.8 | 24.6 | 5.3 | 79 | 0 | DR |
| CSP-04 | T | 1 | 2026-02-25 | 1295 | 7.23 | 18.2 | 2.3 | 69.5 | 67.9 | 25.6 | 4.2 | 77 | 0 | DR |
| CSP-04 | S | 10 | 2026-03-06 | 1210 | 7 | 14.4 | 7.8 | 67.5 | 66.1 | 57.7 | 11.9 | 50 | 0 | DR |
| CSP-04 | T | 10 | 2026-03-06 | 1180 | 7 | 14.4 | 7.7 | 68.1 | 67.3 | 61.4 | 13.7 | 53 | 0 | DR |
| CSP-04 | S | 14 | 2026-03-10 | 1150 | 6.88 | 12.8 | 10.5 | 65.5 | 64.3 | 68.3 | 18.1 | 42 | 1 | DR |
| CSP-04 | T | 14 | 2026-03-10 | 1140 | 6.91 | 12.7 | 10.3 | 66.6 | 67 | 70.6 | 19.7 | 39 | 1 | DR |
| CSP-05 | S | 1 | 2026-03-18 | 1380 | 7.23 | 18.1 | 2.8 | 66.9 | 65.7 | 28.4 | 4.4 | 75 | 0 | EP |
| CSP-05 | T | 1 | 2026-03-18 | 1380 | 7.24 | 18.3 | 2.8 | 66.1 | 66.7 | 25.1 | 4.3 | 77 | 0 | EP |
| CSP-05 | S | 10 | 2026-03-27 | 1290 | 6.99 | 14.7 | 7.8 | 62.3 | 63.5 | 59.2 | 12.7 | 54 | 0 | EP |
| CSP-05 | T | 10 | 2026-03-27 | 1260 | 6.98 | 13.9 | 8.1 | 60.7 | 58.9 | 65.5 | 16.1 | 48 | 1 | EP |
| CSP-05 | S | 14 | 2026-03-31 | 1235 | 6.89 | 12.6 | 10.6 | 62.7 | 60.9 | 67.9 | 18 | 42 | 0 | EP |
| CSP-05 | T | 14 | 2026-03-31 | 1205 | 6.85 | 12.3 | 10.9 | 57.5 | 55.5 | 74.7 | 20.3 | 34 | 1 | EP |
| CSP-06 | S | 1 | 2026-04-01 | 1240 | 7.21 | 17.2 | 2.6 | 69.6 | 69.8 | 21.7 | 3.4 | 80 | 0 | EP |
| CSP-06 | T | 1 | 2026-04-01 | 1235 | 7.19 | 17.4 | 2.6 | 69.9 | 68.5 | 22.8 | 3.7 | 80 | 0 | EP |
| CSP-06 | S | 10 | 2026-04-10 | 1170 | 6.97 | 13.4 | 8.7 | 65.8 | 67.2 | 54.8 | 11.7 | 55 | 0 | EP |
| CSP-06 | T | 10 | 2026-04-10 | 1155 | 6.97 | 13.9 | 8.3 | 66.8 | 67 | 57.4 | 11.8 | 56 | 0 | EP |
| CSP-06 | S | 14 | 2026-04-14 | 1105 | 6.87 | 12 | 11.1 | 62.9 | 63.3 | 65.8 | 17.6 | 46 | 0 | EP |
| CSP-06 | T | 14 | 2026-04-14 | 1110 | 6.82 | 11.8 | 11.1 | 65.1 | 63.5 | 66.3 | 18 | 46 | 0 | EP |

**Sheet: Transport log**

| donation | leg | date | left | arrived | hours | temp\_min\_C | temp\_max\_C | remarks |
|---|---|---|---|---|---|---|---|---|
| CSP-01 | Out to Winner | 2026-01-15 | 06:15 | 11:10 | 4.9 | 3 | 4.6 |   |
| CSP-01 | Return to Rapid City | 2026-01-22 | 12:11 | 17:20 | 5.2 | 2.7 | 4.8 |   |
| CSP-02 | Out to Winner | 2026-01-29 | 06:14 | 11:13 | 5 | 3.1 | 5.2 | Wind advisory, held 20 min at Kadoka |
| CSP-02 | Return to Rapid City | 2026-02-05 | 12:25 | 17:18 | 4.9 | 3.1 | 4.4 |   |
| CSP-03 | Out to Winner | 2026-02-12 | 06:39 | 11:44 | 5.1 | 3.1 | 4.6 |   |
| CSP-03 | Return to Rapid City | 2026-02-19 | 12:13 | 16:49 | 4.6 | 2.4 | 4.9 |   |
| CSP-04 | Out to Winner | 2026-02-26 | 06:30 | 11:10 | 4.7 | 2.6 | 4.9 |   |
| CSP-04 | Return to Rapid City | 2026-03-05 | 12:33 | 17:18 | 4.8 | 3.1 | 4.3 |   |
| CSP-05 | Out to Winner | 2026-03-19 | 06:19 | 11:30 | 5.2 | 3.1 | 5.1 |   |
| CSP-05 | Return to Rapid City | 2026-03-26 | 12:29 | 17:30 | 5 | 2.6 | 6.4 | 6.4 C for 11 min, lid open at Murdo handover |
| CSP-06 | Out to Winner | 2026-04-02 | 06:35 | 11:18 | 4.7 | 3 | 4.3 |   |
| CSP-06 | Return to Rapid City | 2026-04-09 | 12:22 | 17:02 | 4.7 | 2.2 | 4.3 |   |

## CSP\_references.ris

[Open the file](inputs/CSP_references.ris) · RIS file, 6 KB

```
TY  - JOUR
AU  - Murphy, S.
AU  - Gardner, F.H.
TI  - Effect of storage temperature on maintenance of platelet viability--deleterious effect of refrigerated storage
JO  - N Engl J Med
PY  - 1969
VL  - 280
IS  - 20
SP  - 1094
EP  - 1098
N1  - LP: The paper that took platelets out of the fridge. Chilled platelets clear fast after transfusion.
ER  - 

TY  - JOUR
AU  - Slichter, S.J.
AU  - Harker, L.A.
TI  - Preparation and storage of platelet concentrates. II. Storage variables influencing platelet viability and function
JO  - Br J Haematol
PY  - 1976
VL  - 34
IS  - 3
SP  - 403
EP  - 419
N1  - LP: Why everybody settled on room temp with agitation.
ER  - 

TY  - JOUR
AU  - Hoffmeister, K.M.
AU  - Felbinger, T.W.
AU  - Falet, H.
AU  - Denis, C.V.
AU  - Bergmeier, W.
AU  - Mayadas, T.N.
AU  - von Andrian, U.H.
AU  - Wagner, D.D.
AU  - Stossel, T.P.
AU  - Hartwig, J.H.
TI  - The clearance mechanism of chilled blood platelets
JO  - Cell
PY  - 2003
VL  - 112
IS  - 1
SP  - 87
EP  - 97
N1  - LP: Mechanism: GPIb clusters on chilling, liver macrophages take them up.
ER  - 

TY  - JOUR
AU  - Moroff, G.
AU  - George, V.M.
TI  - The maintenance of platelet properties upon limited discontinuation of agitation during storage
JO  - Transfusion
PY  - 1990
VL  - 30
IS  - 5
SP  - 427
EP  - 430
N1  - LP: Room temp platelets can go a limited time without agitation. This is what current shipping practice leans on. Room temp only.
ER  - 

TY  - JOUR
AU  - Thomas, S.
TI  - Platelets: handle with care
JO  - Transfus Med
PY  - 2016
VL  - 26
IS  - 5
SP  - 330
EP  - 338
N1  - LP: Review of handling and mechanical stress on platelets. Good for the gap: transport is usually studied at room temp.
ER  - 

TY  - JOUR
AU  - Reddoch, K.M.
AU  - Pidcoke, H.F.
AU  - Montgomery, R.K.
AU  - Fedyk, C.G.
AU  - Aden, J.K.
AU  - Ramasubramanian, A.K.
AU  - Cap, A.P.
TI  - Hemostatic function of apheresis platelets stored at 4 C and 22 C
JO  - Shock
PY  - 2014
VL  - 41 Suppl 1
SP  - 54
EP  - 61
N1  - LP: In vitro, 4 C platelets hold clot strength and aggregation better than 22 C.
ER  - 

TY  - JOUR
AU  - Nair, P.M.
AU  - Pidcoke, H.F.
AU  - Cap, A.P.
AU  - Ramasubramanian, A.K.
TI  - Effect of cold storage on shear-induced platelet aggregation and clot strength
JO  - J Trauma Acute Care Surg
PY  - 2014
VL  - 77
IS  - 3 Suppl 2
SP  - S88
EP  - S93
N1  - LP: Clot strength and structure after cold storage.
ER  - 

TY  - JOUR
AU  - Getz, T.M.
AU  - Montgomery, R.K.
AU  - Bynum, J.A.
AU  - Aden, J.K.
AU  - Pidcoke, H.F.
AU  - Cap, A.P.
TI  - Storage of platelets at 4 C in platelet additive solutions prevents aggregate formation and preserves platelet functional responses
JO  - Transfusion
PY  - 2016
VL  - 56
IS  - 6
SP  - 1320
EP  - 1328
N1  - LP: Aggregates are a problem in 100% plasma, less so in PAS. We are in plasma, so we have to talk about this.
ER  - 

TY  - JOUR
AU  - Johnson, L.
AU  - Tan, S.
AU  - Wood, B.
AU  - Davis, A.
AU  - Marks, D.C.
TI  - Refrigeration and cryopreservation of platelets differentially affect platelet metabolism and function: a comparison with conventional platelet storage conditions
JO  - Transfusion
PY  - 2016
VL  - 56
IS  - 7
SP  - 1807
EP  - 1818
N1  - LP: Slower metabolism in the cold, more activation markers.
ER  - 

TY  - JOUR
AU  - Stolla, M.
AU  - Fitzpatrick, L.
AU  - Gettinger, I.
AU  - Bailey, S.L.
AU  - Pellham, E.
AU  - Christoffel, T.
AU  - Slichter, S.J.
TI  - In vivo viability of extended 4 C-stored autologous apheresis platelets
JO  - Transfusion
PY  - 2018
VL  - 58
IS  - 10
SP  - 2407
EP  - 2413
N1  - LP: Recovery and survival drop with cold storage time. So: for active bleeding, not for prophylaxis.
ER  - 

TY  - JOUR
AU  - Strandenes, G.
AU  - Sivertsen, J.
AU  - Bjerkvig, C.K.
AU  - Fosse, T.K.
AU  - Cap, A.P.
AU  - Del Junco, D.J.
AU  - Kristoffersen, E.K.
AU  - Haaverstad, R.
AU  - Kvalheim, V.
AU  - Braathen, H.
AU  - Lunde, T.H.F.
AU  - Hervig, T.
AU  - Hufthammer, K.O.
AU  - Spinella, P.C.
AU  - Apelseth, T.O.
TI  - A pilot trial of platelets stored cold versus at room temperature for complex cardiothoracic surgery
JO  - Anesthesiology
PY  - 2020
VL  - 133
IS  - 6
SP  - 1173
EP  - 1183
N1  - LP: Small human trial, cold stored up to 14 days, postoperative bleeding similar to room temp. Not powered for efficacy.
ER  - 

TY  - JOUR
AU  - Apelseth, T.O.
AU  - Cap, A.P.
AU  - Spinella, P.C.
AU  - Hervig, T.
AU  - Strandenes, G.
TI  - Cold stored platelets in treatment of bleeding
JO  - ISBT Sci Ser
PY  - 2017
VL  - 12
IS  - 4
SP  - 488
EP  - 495
N1  - LP: Review.
ER  - 

TY  - JOUR
AU  - Kogler, V.J.
AU  - Stolla, M.
TI  - There and back again: the once and current developments in donor-derived platelet products for hemostatic therapy
JO  - Blood
PY  - 2022
VL  - 139
IS  - 26
SP  - 3688
EP  - 3698
N1  - LP: Recent review, good for background.
ER  - 

TY  - JOUR
AU  - Holcomb, J.B.
AU  - Tilley, B.C.
AU  - Baraniuk, S.
AU  - Fox, E.E.
AU  - Wade, C.E.
AU  - Podbielski, J.M.
AU  - del Junco, D.J.
AU  - Brasel, K.J.
AU  - Bulger, E.M.
AU  - Callcut, R.A.
AU  - PROPPR Study Group
TI  - Transfusion of plasma, platelets, and red blood cells in a 1:1:1 vs a 1:1:2 ratio and mortality in patients with severe trauma: the PROPPR randomized clinical trial
JO  - JAMA
PY  - 2015
VL  - 313
IS  - 5
SP  - 471
EP  - 482
N1  - LP: 24 h and 30 d mortality not different, but fewer deaths from exsanguination at 24 h with 1:1:1. Early platelets matter.
ER  - 

TY  - GOVDOC
AU  - U.S. Food and Drug Administration
TI  - Alternative Procedures for the Manufacture of Cold-Stored Platelets Intended for the Treatment of Active Bleeding when Conventional Platelets Are Not Available or Their Use Is Not Practical: Guidance for Industry
PB  - Silver Spring, MD: FDA
PY  - 2023
N1  - LP: June 2023. 1-6 C, up to 14 days from collection, active bleeding only, when conventional platelets are not available or not practical. This is our regulatory footing.
ER  - 

TY  - JOUR
AU  - Piaggio, G.
AU  - Elbourne, D.R.
AU  - Pocock, S.J.
AU  - Evans, S.J.W.
AU  - Altman, D.G.
AU  - CONSORT Group
TI  - Reporting of noninferiority and equivalence randomized trials: extension of the CONSORT 2010 statement
JO  - JAMA
PY  - 2012
VL  - 308
IS  - 24
SP  - 2594
EP  - 2604
N1  - LP: For the stats section.
ER  - 
```

## CSP\_transport\_study\_notes.docx

[Open the file](inputs/CSP_transport_study_notes.docx) · Word document, 39 KB

**CSP transport study: running notes**

L. Peterson. Started 05/07/2026, last touched 06/12/2026. CSP = cold-stored platelets, RT = room temperature.

##### The question

- We have made CSP for the Rapid City trauma service since August 2025 under the 2023 FDA guidance (1-6 C, 14 days, active bleeding only). None has gone further than across town.

- What the rural hospitals want is a bag on their own shelf. The only way that works without throwing most of them out is rotation: send it out on Day 2, let it sit in their blood bank refrigerator, bring it back on Day 9 if nobody needed it, and use it in Rapid City before Day 14.

- Nobody can tell us whether two long van rides do anything to a cold platelet. The transport papers are about RT platelets and the cold papers are about bags that sat still.

- Bernice pulled FY2025 (July 2024 to June 2025) for every hospital we serve. Those are all conventional RT platelets. "plt_on_shelf" means they keep platelets in stock. In the STAT columns, one request is one order, and "cancelled or transferred" means the platelets had not arrived when the patient left or died or the order was pulled.

##### Aims (agreed with Astrid 05/21)

- Aim 1. Is clot strength at Day 14 in bags that made the round trip non-inferior to the matching bags that stayed put?

- Aim 2. Measure what the bags go through on our routes (vibration, shocks, temperature, hours), and look at whether more of it goes with more loss of function. Exploratory. We should not oversell this one.

##### Design

- Same as the pilot: one double-yield apheresis collection in 100% plasma, split into two bags on Day 0, coin flip for which one travels. Each donor is their own control. A different donor each time.

- Three host hospitals, all past 4 hours one way: Winner (Route E, paved all the way), Martin (Route P) and Lemmon (Route N, the most gravel). The pilot only used Winner.

- Route is assigned in blocks of three, one collection to each host per block. So the total has to divide by 3.

- Half the collections in the cold months and half in the warm months. Each half balanced across the three routes.

- Out Day 2, back Day 9. Test both bags on Day 1, Day 10 and Day 14. Distribution relabels the bags with a code when they come back so Elizabeth tests blind.

- Bags are stored flat at 1-6 C with no agitation, in both arms.

- Study bags carry a research-only label and sit in a marked quarantine bin at the host hospital. None is ever transfused.

##### Measurements

- Primary: kaolin TEG maximum amplitude (MA) on Day 14, mean of duplicate runs, sample set to 200 x10^9/L in pooled plasma.

- Secondary: MA on Day 10, LTA to collagen, CD62P, annexin V, pH, glucose, lactate, count, visible aggregates. Cultures on Day 14.

- A logger rides in the cooler on every study trip: temperature once a minute and 3-axis acceleration. From that we take RMS acceleration, number of shocks over 2 g, hours in transit and minutes above 6 C.

- Logging runs for Aim 2, with dummy bags and no platelets: all six van routes (W, B, S, P, E, N), four runs each, two in the cold months and two in the warm.

##### Statistics

- Non-inferiority margin: 5 mm of MA. Astrid's call. A drop smaller than that would not change what she does at the bedside, and it is more than double the largest gap we see between duplicate runs.

- Non-inferior if the lower limit of the two-sided 95% CI for the mean paired difference (transported minus static) is above -5 mm. Same thing as one-sided alpha 0.025.

- Sample size: 90% power. Use the Day 14 paired differences from our six pilot donations for the SD, and assume the true difference is what we saw in the pilot, not zero. Then allow for losing about 1 collection in 10 (low yield, missed van, instrument down), and round up to a number that divides by 3.

- Secondary outcomes: mixed model with donor as random effect, arm, day and arm x day. Estimates with CIs, no claims from p values.

- Aim 2: plot each donor's Day 14 difference against vibration and time above 6 C, Spearman plus a simple regression. Interval estimates only.

- Mary Welch has agreed to write the randomization list and the analysis plan before the first collection and to run the final analysis.

##### Timing

- October 2026: IRB amendment approved, loggers bought and checked, analysis plan signed, host labs walked through it.

- Cold-month collections November to February. March and April: clean the data, progress report. Warm-month collections May to July. No more than one collection a week, because of refrigerator space and Elizabeth's time.

- Logging runs fit around these in the same seasons.

- August: last data in and analysis. September: Omaha meeting, manuscript and next application.

##### IRB

- Dakota Plains IRB, protocol RD-25-11, approved 11/18/2025 for up to 6 donors, expires 11/17/2026. We will file the amendment (more donors, two more host sites) and the continuing review together in August.

- Donors: healthy adults 18 and over who meet all regular FDA platelet donor criteria, with a pre-donation count high enough for a double. Written consent by R&D staff, separate from the donor room consent. \$50 gift card. Samples coded, key kept by me. We aim for equal numbers of women and men, though doubles run male because of counts and body size (the pilot was 4 men and 2 women).

##### Things reviewers will poke at

- Aggregates. We store in plasma, not additive solution, and cold plasma bags can clump. We score it and report it. Moving to PAS would be the next thing to try.

- Temperature excursions. Keep the bag in the main analysis and repeat the analysis without it if it was above 6 C for more than 30 minutes.

- It is all in vitro. TEG is not a bleeding patient.

- If transport does hurt: test packaging (foam, damping) and one-way shipping with no return. If it does not: a rotation trial with real patients at the three host hospitals, aimed at NIH or DoD money.

## HPTMF\_2026\_Pilot\_Award\_RFA.pdf

[Open the file](inputs/HPTMF_2026_Pilot_Award_RFA.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
HPTMF-PRA-2026 Request for Applications
Page 1
High Plains Transfusion Medicine Foundation
2026 Pilot Research Awards
Request for Applications HPTMF-PRA-2026
Released
April 20, 2026
Applications due
Friday, July 10, 2026, 5:00 p.m. Central
Decisions sent
September 4, 2026
Project period
October 1, 2026 to September 30, 2027 (12 months, not renewable)
Award size
Up to $60,000 total, direct and indirect costs combined
Number of awards
Four expected
Contact
Program Office, 1410 Harney Court, Omaha, NE 68102. grants@hptmf.org
1. Purpose
The Foundation supports research that makes transfusion safer and easier to reach for patients in the
northern and central plains. Pilot Research Awards pay for small, well-defined studies that answer one
practical question and put the investigator in a position to seek larger funding. Pilot awards are not
meant to cover routine operations, quality improvement with no research question, or literature reviews.
2. Priorities for 2026
Applications should address at least one of these.
• Availability of blood components in rural and frontier hospitals
• Storage, handling and transport of blood components
• Donor health and donor retention
• Detection and prevention of transfusion reactions
3. Eligibility
Nonprofit blood centers, hospitals, colleges and universities, and tribal health organizations located in
Colorado, Iowa, Kansas, Minnesota, Montana, Nebraska, North Dakota, South Dakota or Wyoming.
The Principal Investigator must hold a doctoral degree and be employed by the applicant. An
organization may submit one application per year.
4. How to submit
Upload one PDF of the application (Sections A to H below, in order), Form B as an Excel file, and the
separate attachments. Attachments are an NIH-style biosketch for the Principal Investigator and each
Co-Investigator, and letters of support from any site outside the applicant organization that takes part in
the study. Attachments do not count toward page limits.
Use letter-size pages, 1-inch margins and an 11-point or larger font for text. Tables, figures and
legends may use 9-point. Number the pages. Put the Principal Investigator's last name in the header of
each page. Figures and tables count toward the limit of the section they are in.

--- page 2 of 3 ---
HPTMF-PRA-2026 Request for Applications
Page 2
5. What the application contains
Section
Limit
Contents
A. Cover page
1 page
Project title (120 characters or fewer), priority or priorities addressed,
Principal Investigator and contact details, applicant organization,
address and EIN, signing official, project period, total requested,
whether human participants are involved and IRB status, up to five
keywords.
B. Lay summary
250 words
Plain-language description for the Foundation's board, most of whom
are not scientists. If the project is funded this text is published.
C. Specific aims
1 page
The problem, the gap in knowledge, the overall objective and
hypothesis, each aim, and what the results will make possible.
D. Research plan
4 pages
Significance. Why the problem matters, with regional need.
Innovation. What is new. Preliminary data. Approach. Design,
methods, outcomes, sample size with its justification, statistical
analysis, expected results, potential problems and alternatives, and a
timeline with milestones.
E. Human participants
1/2 page
Who takes part, consent, risks and protections, inclusion of women
and men, and IRB status. If no human participants are involved, say
so.
F. Team and
environment
1/2 page
Who does what, and why the organization can do this work.
G. References
25 references
Numbered in order of citation. No page limit.
H. Budget justification
1 page
Explains each line on Form B. List in-kind contributions here. Do not
put them on Form B.
6. Budget rules
• The total requested, including indirect costs, may not exceed $60,000.
• Indirect costs are limited to 10% of total direct costs. Organizations with a higher negotiated rate may
not charge the difference.
• Salary and fringe for the Principal Investigator and Co-Investigators together may not exceed 35% of
total direct costs. There is no limit on technical staff.
• Single items costing $5,000 or more are not allowed.
• Each award must include travel for one person to present at the Foundation's annual meeting
(Omaha, September 2027), up to $1,500. Other travel needs a reason tied to the study.
• Donor or participant compensation and IRB fees are allowed. Tuition, entertainment, and patient
care costs are not.
• Round each line to the nearest whole dollar.
7. Review
Each application is read by three reviewers, at least one from outside transfusion medicine, and scored
out of 100.

--- page 3 of 3 ---
HPTMF-PRA-2026 Request for Applications
Page 3
Criterion
Points
Reviewers ask
Significance and regional
benefit
30
Does the question matter to patients in the Foundation's nine
states? Would the answer change practice?
Approach
40
Are the design, outcomes, sample size and analysis sound? Are
problems foreseen?
Feasibility
20
Can this team finish in 12 months with this budget? Do the
preliminary data support the plan?
Path forward
10
What comes next if the study succeeds, and if it does not?
8. Award conditions
Studies with human participants may apply with IRB approval in hand or pending. Funds are released
once the Foundation has a copy of the approval covering the work proposed. Awardees send a
one-page progress report by April 15, 2027 and a final scientific and financial report by November 30,
2027. Unspent funds are returned.
```

## HPTMF\_Form\_B\_budget.xlsx

[Open the file](inputs/HPTMF_Form_B_budget.xlsx) · Excel workbook, 7 KB

**Sheet: Budget**

| High Plains Transfusion Medicine Foundation |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Form B: Project Budget, 2026 Pilot Research Awards |   |   |   |   |   |   |
| White cells are for the applicant. Shaded cells calculate. Whole dollars. See Section 6 of the Request for Applications. |   |   |   |   |   |   |
| Project title |   |   |   |   |   |   |
| Principal Investigator |   |   |   |   |   |   |
| Applicant organization |   |   |   |   |   |   |
| Project period |   |   |   |   |   |   |
| 1. Personnel |   |   |   |   |   |   |
| Name | Role | Base salary | % effort | Salary requested | Fringe requested | Total |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
| Personnel subtotal |   |   |   |   |   | 0 |
| 2. Consultants and contracts |   |   |   |   |   |   |
| Item | Basis / description | Unit cost | Quantity |   |   | Total |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
| Consultants and contracts subtotal |   |   |   |   |   | 0 |
| 3. Supplies and small equipment (under \$5,000 each) |   |   |   |   |   |   |
| Item | Basis / description | Unit cost | Quantity |   |   | Total |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
| Supplies and small equipment subtotal |   |   |   |   |   | 0 |
| 4. Travel |   |   |   |   |   |   |
| Item | Basis / description | Unit cost | Quantity |   |   | Total |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
| Travel subtotal |   |   |   |   |   | 0 |
| 5. Other direct costs |   |   |   |   |   |   |
| Item | Basis / description | Unit cost | Quantity |   |   | Total |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
| Other direct costs subtotal |   |   |   |   |   | 0 |
| Summary |   |   |   |   |   |   |
| A. Total direct costs |   |   |   |   |   | 0 |
| B. Indirect costs requested (up to 10% of line A) |   |   |   |   |   |   |
| C. Total requested (A + B, up to \$60,000) |   |   |   |   |   | 0 |

## Rimrock\_grant\_boilerplate\_2026.docx

[Open the file](inputs/Rimrock_grant_boilerplate_2026.docx) · Word document, 37 KB

**Rimrock Community Blood Center: standard text for grant applications**

Kept by G. OBrien. Updated May 2026. Trim to fit.

##### Applicant details

| Item             | Entry                                                                                              |
|------------------|----------------------------------------------------------------------------------------------------|
| Legal name       | Rimrock Community Blood Center, Inc. (501(c)(3) nonprofit)                                         |
| Address          | 3120 Plant Street, Rapid City, SD 57702                                                            |
| EIN              | 46-0559127                                                                                         |
| Signing official | Carl Pierce, Executive Director, cpierce@rimrockblood.org, 605-555-0140                            |
| Research contact | Latoya Peterson, PhD, Director of Research & Development, lpeterson@rimrockblood.org, 605-555-0163 |
| Finance contact  | Patricia Yang, Finance Manager, pyang@rimrockblood.org, 605-555-0144                               |
| Indirect rate    | No negotiated federal rate. Use the sponsor's limit.                                               |

##### About the organization

Rimrock Community Blood Center was founded in 1971 and has 43 employees. It is the sole blood supplier to 18 hospitals in western and central South Dakota and neighboring parts of Nebraska, North Dakota and Wyoming. It collects about 14,500 whole blood units and 1,700 platelet units a year at its Rapid City center and on mobile drives. The center is FDA licensed and AABB accredited. Six courier van routes leave Rapid City every weekday.

##### Facilities and equipment

The Research & Development laboratory (900 sq ft) is next to component manufacturing. It has a TEG hemostasis analyzer, a four-channel light transmission aggregometer, a three-laser flow cytometer, a blood gas and metabolite analyzer, a hematology analyzer, an automated culture system shared with quality control, a biosafety cabinet and a monitored 1-6 C refrigerator with an alarm. Apheresis is done on four collection devices in the donor room, 40 feet away. Data are kept on an encrypted server with nightly backup.

##### People

Latoya Peterson, PhD, Director of Research & Development. Platelet biologist with 16 years in blood storage research. Came to Rimrock in 2019 and set up its research laboratory. Has led three foundation-funded studies here, all finished on time.

Darnell Richards, PhD, Research Scientist. Hemostasis and flow cytometry. Ran the cold-stored platelet validation in 2025 and the transport pilot in 2026.

Astrid Roberts, MD, Medical Director. Board certified in clinical pathology and transfusion medicine. Medical oversight of donors and products, and transfusion consultant to the hospitals Rimrock serves.

Elizabeth Pena, MLS(ASCP), Laboratory Technologist. Nine years in hemostasis testing. Performed most of the pilot testing.

Bernice Rivera, Distribution Manager. Runs the six courier routes and is the day-to-day contact for hospital blood banks.

Mary Welch, MS, consulting biostatistician. Twenty years in clinical and laboratory studies, including non-inferiority designs. Works with Rimrock by contract.

##### Data sharing

Rimrock shares de-identified study data on request after publication and reports results to participating hospitals.

## hospital\_platelet\_activity\_FY2025.csv

[Open the file](inputs/hospital_platelet_activity_FY2025.csv) · CSV table, 1 KB

| site\_code | town | state | type | beds | courier\_route | route\_miles | unpaved\_miles | drive\_hr\_oneway | plt\_on\_shelf | plt\_units\_shipped | plt\_transfused | plt\_returned\_ok | plt\_outdated | stat\_plt\_requests | stat\_cancelled\_or\_pt\_transferred |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RCR | Rapid City | SD | Regional/trauma | 310 | Local | 4 | 0 | 0.2 | Y | 1184 | 1069 | 21 | 94 | 22 | 0 |
| RCS | Rapid City | SD | Surgical specialty | 48 | Local | 7 | 0 | 0.2 | Y | 96 | 61 | 8 | 27 | 6 | 0 |
| SPF | Spearfish | SD | Community | 35 | W | 49 | 0 | 1.0 | Y | 74 | 41 | 6 | 27 | 9 | 1 |
| STU | Sturgis | SD | CAH | 25 | W | 29 | 0 | 0.7 | N | 14 | 10 | 3 | 1 | 11 | 3 |
| DWD | Deadwood | SD | CAH | 18 | W | 43 | 0 | 1.1 | N | 8 | 6 | 1 | 1 | 7 | 2 |
| BEL | Belle Fourche | SD | CAH | 12 | W | 62 | 0 | 1.6 | N | 6 | 4 | 1 | 1 | 5 | 2 |
| CUS | Custer | SD | CAH | 11 | B | 42 | 0 | 1.1 | N | 5 | 3 | 2 | 0 | 5 | 2 |
| NEW | Newcastle | WY | CAH | 21 | B | 84 | 0 | 2.0 | N | 7 | 4 | 1 | 2 | 6 | 3 |
| HSP | Hot Springs | SD | CAH | 25 | S | 58 | 0 | 1.5 | N | 13 | 8 | 2 | 3 | 11 | 4 |
| CHD | Chadron | NE | CAH | 25 | S | 112 | 0 | 2.6 | N | 12 | 7 | 1 | 4 | 10 | 4 |
| PRG | Pine Ridge | SD | Community | 45 | P | 118 | 14 | 2.9 | N | 24 | 14 | 2 | 8 | 21 | 8 |
| MRT | Martin | SD | CAH | 14 | P | 158 | 22 | 4.1 | N | 11 | 5 | 1 | 5 | 10 | 5 |
| PHI | Philip | SD | CAH | 18 | E | 88 | 0 | 1.7 | N | 7 | 4 | 1 | 2 | 6 | 3 |
| MSN | Mission | SD | Community | 35 | E | 204 | 0 | 3.8 | N | 19 | 10 | 1 | 8 | 17 | 8 |
| WNR | Winner | SD | CAH | 25 | E | 251 | 0 | 4.7 | N | 16 | 8 | 0 | 8 | 14 | 7 |
| FTH | Faith | SD | CAH | 10 | N | 126 | 12 | 2.7 | N | 5 | 2 | 1 | 2 | 5 | 3 |
| LEM | Lemmon | SD | CAH | 25 | N | 214 | 31 | 4.9 | N | 10 | 4 | 0 | 6 | 9 | 5 |
| HET | Hettinger | ND | CAH | 25 | N | 239 | 31 | 5.4 | N | 12 | 6 | 1 | 5 | 11 | 5 |

… (more columns in the original file)
